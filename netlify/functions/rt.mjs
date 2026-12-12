// Echtzeitprognosen (GTFS-RT TripUpdates) von opentransportdata.swiss, gefiltert auf die Linien der Karte.
// Der API-Schlüssel steht nur in der Netlify-Umgebungsvariable OTD_API_KEY, nie im Code.
// Limite der Quelle: 2 Abfragen pro Minute. Darum wird die Antwort 30 Sekunden zwischengespeichert.
import { LINES, STOPS } from '../lib/routes.mjs';

const SRC = 'https://api.opentransportdata.swiss/la/gtfs-rt';
// Die route_id trägt Variante und Fahrplanjahr (92-11-F-j27-1). Verglichen wird nur der Anfang (92-11),
// weil sich der Rest zwischen den Fahrplanständen ändert. Dazu muss die Fahrt eine Haltestelle der Karte bedienen.
const WANT = new Set(LINES), STOP = new Set(STOPS);
const line = id => id.split('-').slice(0, 2).join('-');
const TTL = 30000;
let cache = null; // { at, body }
let pending = null;

const dec = new TextDecoder();
// Varint: liefert den Wert als Zahl und die unteren 32 Bit (für negative int32)
function varint(b, s) {
  let val = 0, mul = 1, lo = 0, i = 0, c;
  do {
    c = b[s.p++];
    val += (c & 127) * mul; mul *= 128;
    if (i < 4) lo |= (c & 127) << (7 * i); else if (i === 4) lo |= (c & 15) << 28;
    i++;
  } while (c & 128);
  s.lo = lo | 0;
  return val;
}
// Geht die Felder einer Protobuf-Nachricht durch
function fields(b, a, e, cb) {
  const s = { p: a, lo: 0 };
  while (s.p < e) {
    const tag = varint(b, s), f = Math.floor(tag / 8), w = tag & 7;
    if (w === 0) { const v = varint(b, s); cb(f, v, s.lo, 0, 0); }
    else if (w === 2) { const n = varint(b, s), st = s.p; s.p += n; cb(f, 0, 0, st, s.p); }
    else if (w === 1) s.p += 8;
    else if (w === 5) s.p += 4;
    else throw new Error('Protobuf: unbekannter Typ ' + w);
  }
}
const str = (b, a, e) => dec.decode(b.subarray(a, e));
const stopNum = id => { const m = /sloid:(\d+)/.exec(id) || /^\D*(\d+)/.exec(id); return m ? +m[1] : 0; };
const toMin = t => { const p = t.split(':'); return p.length < 2 ? -1 : (+p[0]) * 60 + (+p[1]); };

function parsePb(b) {
  const out = { ts: 0, ver: '', all: 0, u: [], seen: new Set() };
  fields(b, 0, b.length, (f, v, lo, a, e) => {
    if (f === 1 && e) fields(b, a, e, (f2, v2, lo2, a2, e2) => { if (f2 === 3) out.ts = v2; else if (f2 === 4 && e2) out.ver = str(b, a2, e2); });
    else if (f === 2 && e) {
      out.all++;
      fields(b, a, e, (f2, v2, lo2, a2, e2) => {
        if (f2 !== 3 || !e2) return;
        const trip = { route: '', start: '', date: '', rel: 0 }, stus = [];
        fields(b, a2, e2, (f3, v3, lo3, a3, e3) => {
          if (f3 === 1 && e3) fields(b, a3, e3, (f4, v4, lo4, a4, e4) => {
            if (f4 === 2) trip.start = str(b, a4, e4); else if (f4 === 3) trip.date = str(b, a4, e4);
            else if (f4 === 4) trip.rel = v4; else if (f4 === 5) trip.route = str(b, a4, e4);
          });
          else if (f3 === 2 && e3) stus.push([a3, e3]);
        });
        if (!WANT.has(line(trip.route))) return;
        const L = [];
        let last = null, hit = false;
        for (const [sa, se] of stus) {
          let seq = 0, stop = '', rel = 0, arr = null, dep = null;
          fields(b, sa, se, (f4, v4, lo4, a4, e4) => {
            if (f4 === 1) seq = v4; else if (f4 === 4 && e4) stop = str(b, a4, e4); else if (f4 === 5) rel = v4;
            else if ((f4 === 2 || f4 === 3) && e4) fields(b, a4, e4, (f5, v5, lo5) => { if (f5 === 1) { if (f4 === 2) arr = lo5; else dep = lo5; } });
          });
          const d = dep ?? arr, num = stopNum(stop);
          if (STOP.has(num)) hit = true;
          if (rel === 2 || (d === null && rel !== 1)) continue; // NO_DATA oder ohne Verspätungsangabe
          const key = (d ?? 0) + '/' + rel;
          if (key === last && L.length > 1) continue; // gleiche Verspätung gilt weiter bis zum nächsten Eintrag
          last = key;
          L.push(rel === 1 ? [seq, num, d ?? 0, 1] : [seq, num, d]);
        }
        if (!hit) return;
        out.seen.add(trip.route);
        out.u.push([line(trip.route), toMin(trip.start), trip.date, trip.rel, L]);
      });
    }
  });
  return out;
}
// Zum Testen liefert die Quelle auch JSON. Gleiche Ausgabe wie parsePb.
function parseJson(j) {
  const out = { ts: +(j.header?.timestamp || 0), ver: j.header?.feedVersion || '', all: 0, u: [], seen: new Set() };
  for (const en of j.entity || []) {
    out.all++;
    const tu = en.tripUpdate, t = tu?.trip;
    if (!t || !WANT.has(line(t.routeId || ''))) continue;
    const REL = { SCHEDULED: 0, ADDED: 1, UNSCHEDULED: 2, CANCELED: 3 }, L = [];
    for (const s of tu.stopTimeUpdate || []) {
      const rel = s.scheduleRelationship === 'SKIPPED' ? 1 : s.scheduleRelationship === 'NO_DATA' ? 2 : 0, d = s.departure?.delay ?? s.arrival?.delay ?? null;
      if (rel === 2 || (d === null && rel !== 1)) continue;
      L.push(rel === 1 ? [s.stopSequence || 0, stopNum(s.stopId || ''), d ?? 0, 1] : [s.stopSequence || 0, stopNum(s.stopId || ''), d]);
    }
    if (!L.some(e => STOP.has(e[1]))) continue;
    out.u.push([line(t.routeId), toMin(t.startTime || ''), t.startDate || '', REL[t.scheduleRelationship] ?? 0, L]);
  }
  return out;
}

async function load(key) {
  const r = await fetch(SRC, { headers: { Authorization: 'Bearer ' + key, 'User-Agent': 'verkehrskarte-li (Studienprojekt)', Accept: 'application/octet-stream' }, redirect: 'follow', signal: AbortSignal.timeout(9000) });
  const b = new Uint8Array(await r.arrayBuffer());
  if (b[0] === 123) { // Antwort beginnt mit "{": JSON, meist eine Fehlermeldung
    const j = JSON.parse(dec.decode(b));
    if (j.entity) return parseJson(j);
    const msg = String(j.error || j.message || j.fault?.faultstring || 'Fehler der Quelle');
    const e = new Error(msg); e.reason = /limit/i.test(msg) ? 'limit' : (r.status === 401 || r.status === 403) ? 'auth' : 'quelle'; throw e;
  }
  if (!r.ok) { const e = new Error('HTTP ' + r.status); e.reason = (r.status === 401 || r.status === 403) ? 'auth' : r.status === 429 ? 'limit' : 'quelle'; throw e; }
  return parsePb(b);
}

const send = (body, sec) => new Response(JSON.stringify(body), { headers: {
  'Content-Type': 'application/json; charset=utf-8',
  'Cache-Control': 'public, max-age=' + Math.min(15, sec),
  'Netlify-CDN-Cache-Control': `public, durable, s-maxage=${sec}, stale-while-revalidate=60`,
} });

export default async (req) => {
  const diag = new URL(req.url).searchParams.has('diag');
  const key = process.env.OTD_API_KEY;
  if (!key) return send({ ok: false, reason: 'nokey' }, 30);
  const now = Date.now();
  if (cache && now - cache.at < TTL) return send(diag ? { ...cache.body, u: cache.body.u.slice(0, 3), seen: cache.seen } : cache.body, 30);
  try {
    pending ||= load(key).finally(() => { pending = null; });
    const d = await pending;
    cache = { at: Date.now(), seen: [...(d.seen || [])].sort(), body: { ok: true, at: Math.round(Date.now() / 1000), ts: d.ts, ver: d.ver, all: d.all, n: d.u.length, u: d.u } };
    return send(diag ? { ...cache.body, u: cache.body.u.slice(0, 3), seen: cache.seen } : cache.body, 30);
  } catch (e) {
    if (cache && now - cache.at < 180000) return send(cache.body, 20); // letzte gültige Antwort, höchstens 3 Minuten alt
    return send({ ok: false, reason: e.reason || 'quelle' }, 20);
  }
};

export const config = { path: '/api/rt' };
