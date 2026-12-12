import zipfile, io, csv, json, sys, time, datetime, base64, re, os
Z=sys.argv[1]; OUT=sys.argv[2]
z=zipfile.ZipFile(Z)
def rows(name):
    with z.open(name) as f:
        r=csv.reader(io.TextIOWrapper(f,encoding='utf-8-sig')); yield from r
it=rows('stops.txt');h=next(it);I={k:i for i,k in enumerate(h)}
stops={r[I['stop_id']]:(r[I['stop_name']],float(r[I['stop_lat']] or 0),float(r[I['stop_lon']] or 0)) for r in it}
def inLI(s):
    n,la,lo=stops.get(s,('',0,0)); return 47.045<=la<=47.275 and 9.485<=lo<=9.64
it=rows('routes.txt');h=next(it);I={k:i for i,k in enumerate(h)}
route={}
for r in it:
    rt=r[I['route_type']]; ag=r[I['agency_id']]; kind=None
    if ag=='805': kind='night' if rt=='705' else 'bus'
    elif (rt.startswith('1') and len(rt)==3) or rt=='2': kind='rail'
    if kind: route[r[I['route_id']]]=(r[I['route_short_name']],kind,ag)
it=rows('trips.txt');h=next(it);I={k:i for i,k in enumerate(h)}
trips={r[I['trip_id']]:(r[I['route_id']],r[I['service_id']],r[I['trip_headsign']]) for r in it if r[I['route_id']] in route}
def tosec(t):
    a=t.split(':');return int(a[0])*3600+int(a[1])*60+int(a[2])
kept={};meta={};gaps=[]
with z.open('stop_times.txt') as f:
    f.readline();cur=None;buf=[]
    def flush(tid,buf):
        if tid is None or not buf: return
        info=trips[tid]
        if route[info[0]][2]=='805' or any(inLI(b[2]) for b in buf):
            buf.sort(key=lambda x:x[0]); seq=[(b[2],b[1]) for b in buf]; st0=buf[0][1]//60; off=buf[0][0]-1
            if any(buf[i][0]!=buf[0][0]+i for i in range(len(buf))): gaps.append(tid)
            if route[info[0]][1]=='rail':
                idx=[i for i,(s,_) in enumerate(seq) if inLI(s)];a=max(0,idx[0]-1);b=min(len(seq),idx[-1]+2);seq=seq[a:b];off+=a
            kept[tid]=seq;meta[tid]=(st0,off)
    for line in f:
        line=line.decode('utf-8');tid=line[1:line.index('"',1)]
        if tid!=cur: flush(cur,buf);cur=tid;buf=[]
        if tid in trips:
            p=line.rstrip('\n').split('","');buf.append((int(p[4]),tosec(p[2]),p[3]))
    flush(cur,buf)
need={trips[t][1] for t in kept}
it=rows('calendar.txt');next(it);cal={r[0]:r for r in it if r[0] in need}
exc={}
with z.open('calendar_dates.txt') as f:
    f.readline()
    for line in f:
        line=line.decode('utf-8').strip();sid=line[1:line.index('"',1)]
        if sid in need:
            p=line.strip('"').split('","');exc.setdefault(sid,{})[p[1]]=p[2]
start=datetime.date(2026,12,13);end=datetime.date(2027,12,11);N=(end-start).days+1
def active(sid,d):
    ds=d.strftime('%Y%m%d');e=exc.get(sid,{}).get(ds)
    if e=='1':return True
    if e=='2':return False
    c=cal.get(sid)
    if not c or not(c[8]<=ds<=c[9]):return False
    return c[1+d.weekday()]=='1'
dates=[start+datetime.timedelta(days=i) for i in range(N)]
bitcache={}
def bits(sid):
    if sid not in bitcache:
        b=bytearray((N+7)//8)
        for i,d in enumerate(dates):
            if active(sid,d): b[i>>3]|=1<<(i&7)
        bitcache[sid]=b
    return bitcache[sid]
sidx={};S=[];R=[];ridx={};P=[];pidx={};H=[];hidx={}
def snum(s):
    m=re.search(r'sloid:(\d+)',s) or re.match(r'\D*(\d+)',s)
    return int(m.group(1)) if m else 0
def si(s):
    if s not in sidx: n,la,lo=stops[s];sidx[s]=len(S);S.append([n,round(lo,5),round(la,5),snum(s)])
    return sidx[s]
merged={}
for tid,seq in kept.items():
    rid,sid,hs=trips[tid];b=bits(sid)
    if not any(b):continue
    if rid not in ridx: ridx[rid]=len(R);R.append([route[rid][0],route[rid][1],rid])
    pk=(ridx[rid],tuple(si(s) for s,_ in seq))
    if pk not in pidx: pidx[pk]=len(P);P.append([pk[0],list(pk[1])])
    if hs not in hidx: hidx[hs]=len(H);H.append(hs)
    ts=[t//60 for _,t in seq];st0,off=meta[tid];key=(pidx[pk],hidx[hs],tuple(ts),st0,off)
    if key in merged:
        mb=merged[key]
        for i in range(len(mb)): mb[i]|=b[i]
    else: merged[key]=bytearray(b)
T=[[p,h,ts[0],','.join(str(ts[i]-ts[i-1]) for i in range(1,len(ts))),base64.b64encode(bytes(b)).decode()]+([st0,off] if (st0!=ts[0] or off) else []) for (p,h,ts,st0,off),b in merged.items()]
json.dump({'feed':'GTFS_FP2027_20261210','start':'2026-12-13','n':N,'stops':S,'routes':R,'pats':P,'hs':H,'trips':T},open(OUT,'w'),separators=(',',':'),ensure_ascii=False)
os.makedirs(os.path.join(os.path.dirname(OUT) or '.','netlify','lib'),exist_ok=True)
open(os.path.join(os.path.dirname(OUT) or '.','netlify','lib','routes.mjs'),'w').write('// erzeugt von scripts/gtfs_li2.py aus '+'GTFS_FP2027_20261210'+'\nexport const LINES = '+json.dumps(sorted({'-'.join(r[2].split('-')[:2]) for r in R}))+';\nexport const STOPS = '+json.dumps(sorted({x[3] for x in S if x[3]}))+';\n')
print('Fahrten mit Luecken in stop_sequence',len(gaps))
print('trips',len(T),'pats',len(P),'stops',len(S),'routes',len(R))
# Kontrolle: Busse gleichzeitig
for lbl,d in [('Di 12.01.2027',datetime.date(2027,1,12)),('Sa 16.01.2027',datetime.date(2027,1,16)),('Fr 25.12.2026',datetime.date(2026,12,25))]:
    i=(d-start).days;act=[(p,ts) for (p,h,ts,_s,_o),b in merged.items() if b[i>>3]>>(i&7)&1 and R[P[p][0]][1]!='rail']
    print(lbl,'Busfahrten',len(act),'07:30',sum(1 for p,ts in act if ts[0]<=450<=ts[-1]),'17:30',sum(1 for p,ts in act if ts[0]<=1050<=ts[-1]))
