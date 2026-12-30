import html
E=html.escape
def L(u,t=None): return f'<a href="{E(u)}">{E(t or u)}</a>'
D=[
 dict(id='gtfs',grp='ÖV',st='verwendet',t='Fahrplan 2027 (GTFS)',pub='Geschäftsstelle SKI, opentransportdata.swiss',
  rows=[('Datensatz-Seite',L('https://data.opentransportdata.swiss/dataset/timetable-2027-gtfs2020')),
   ('Immer aktuellste Datei',L('https://data.opentransportdata.swiss/dataset/timetable-2027-gtfs2020/permalink')),
   ('Verwendete Datei',L('https://data.opentransportdata.swiss/dataset/10155d9d-5625-43a4-988c-88a69b3874ac/resource/5e9c3651-d3c5-47de-bdb9-541160b81f0c/download/gtfs_fp2027_20261210.zip','GTFS_FP2027_20261210.zip')+', 123.9 MB, erstellt 11.12.2026'),
   ('Format','GTFS Static, CSV-Dateien in ZIP, Koordinaten WGS84'),
   ('Gültigkeit','13.12.2026 bis 11.12.2027'),
   ('Aktualisierung','Neue Datei mehrmals pro Woche, an Feiertagen keine'),
   ('Nutzung','Non-commercial Allowed / Commercial Allowed / Reference Required, '+L('https://opentransportdata.swiss/de/terms-of-use','Nutzungsbedingungen')),
   ('Auszug für die Karte','Alle Fahrten von LIECHTENSTEINmobil (agency_id 805, 28 Linien inkl. Nachtbusse) und alle Züge mit Halt in Liechtenstein. Ergebnis: 406 Haltestellen, 1\'511 Fahrtvarianten mit Kalender für jeden Tag.'),
   ('Kennzahlen','Werktag Di 12.1.2027: 1\'093 Busfahrten, 30 Busse gleichzeitig um 07:30, 34 um 17:30. Samstag 16.1.2027: 764 Busfahrten. Sonntag 17.1.2027: 664 Busfahrten.')],
  q='Fahrplan 2027, Geschäftsstelle SKI, opentransportdata.swiss'),
 dict(id='gtfsrt',grp='ÖV',st='teilweise verwendet',t='Echtzeit GTFS-RT (Trip Updates)',pub='Geschäftsstelle SKI, opentransportdata.swiss',
  rows=[('Endpunkt','<code>https://api.opentransportdata.swiss/la/gtfs-rt</code>'),('Dokumentation',L('https://opentransportdata.swiss/de/cookbook/gtfs-rt/')),
   ('API-Schlüssel',L('https://api-manager.opentransportdata.swiss/','API-Manager')+', Header <code>Authorization: Bearer &lt;Schlüssel&gt;</code>'),
   ('Format','GTFS Realtime, Protobuf'),('Aktualisierung','Cache 30 Sekunden, maximal 2 Abfragen pro Minute und Schlüssel'),
   ('Inhalt','Verspätungen und Ausfälle pro Fahrt. Fahrzeugpositionen (Vehicle Positions) werden nicht publiziert.'),
   ('Nutzung',L('https://opentransportdata.swiss/de/terms-of-use','Nutzungsbedingungen opentransportdata.swiss')),('Stand in der Karte','Eingebunden über die Netlify Function <code>/api/rt</code> (Code: <code>netlify/functions/rt.mjs</code>). Sie filtert die Meldungen auf die Linien der Karte. Zuordnung zur Fahrt über route_id, Startzeit, Betriebstag und Haltestellen. Die Position wird aus Fahrplan und Verspätung berechnet. Aktiv, sobald der API-Schlüssel in Netlify als <code>OTD_API_KEY</code> hinterlegt ist.')],
  q='Echtzeitdaten, Geschäftsstelle SKI, opentransportdata.swiss'),
 dict(id='oevli',grp='ÖV',st='nicht verwendet',t='Öffentlicher Verkehr Liechtenstein (Geodaten)',pub='Amt für Tiefbau und Geoinformation, Kontakt info@liemobil.li',
  rows=[('Datensatz-Seite',L('https://opendata.swiss/de/dataset/offentlicher-verkehr-liechtenstein')),
   ('Download GPKG',L('https://service.geo.llv.li/download/getfileByUUID.php?id=8d92d381-d3f4-4742-a848-46b82d9106d2')),
   ('WMS',L('https://service.geo.llv.li/wmsli/service?service=WMS&language=ger&request=GetCapabilities','GetCapabilities')+', Layer <code>li.atg.oev_buslinien</code>, <code>li.atg.oev_bahnlinien</code>'),
   ('Inhalt','Buslinien, Haltestellen und Veloverleih-Stationen von LIEmobil, Bahnlinie der ÖBB-Infrastruktur AG'),('Aktualisierung','unregelmässig'),
   ('Nutzung','Freie Nutzung, Quellenangabe ist Pflicht, '+L('https://opendata.swiss/de/terms-of-use#terms_by','Bedingungen')),('Stand in der Karte','Nicht verwendet, Linien kommen aus dem Fahrplan.')],
  q='Amt für Tiefbau und Geoinformation, Liechtenstein'),
 dict(id='vt',grp='Karte',st='verwendet',t='Vektor-Basiskarte swisstopo (Light Base Map)',pub='Bundesamt für Landestopografie swisstopo',
  rows=[('Dokumentation',L('https://docs.geo.admin.ch/visualize-data/vector-tiles.html')),('Style',L('https://vectortiles.geo.admin.ch/styles/ch.swisstopo.lightbasemap.vt/style.json')),
   ('TileJSON',L('https://vectortiles.geo.admin.ch/tiles/ch.swisstopo.base.vt/v1.0.0/tiles.json')),('Datensatz-Seite',L('https://opendata.swiss/en/dataset/vektorielle-kartenbasis-vector-tileset')),
   ('Format','Vector Tiles, Zoom 0 bis 14'),
   ('Verwendete Layer','<code>transportation</code> Strassen und Bahn, <code>administrative_unit</code> Landesgrenze (iso_a2 = LI), <code>waterway</code> Rhein (name = Rhein)'),
   ('Nutzung',L('https://www.geo.admin.ch/en/general-terms-of-use-fsdi','Nutzungsbedingungen geo.admin.ch')),
   ('Verwendung','Basiskarte, Strassennetz für Busrouten und Autosimulation, Landesgrenze und Rhein im Voxel-Gelände')],
  q='© swisstopo'),
 dict(id='dem',grp='Karte',st='verwendet',t='Terrain Tiles (Höhe)',pub='Mapzen, Registry of Open Data on AWS',
  rows=[('Datensatz-Seite',L('https://registry.opendata.aws/terrain-tiles')),('Tile-URL','<code>https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png</code>'),
   ('Format','PNG Terrarium, Höhe in Meter = R × 256 + G + B / 256 − 32768'),('Auflösung','Voxel: Zoom 11, etwa 50 m. Karte: bis Zoom 15'),
   ('Quellenangabe',L('https://github.com/tilezen/joerd/blob/master/docs/attribution.md','Attribution-Dokument')),('Verwendung','3D-Gelände in beiden Varianten')],
  q='Terrain Tiles, Mapzen, AWS Open Data'),
 dict(id='alti',grp='Karte',st='nicht verwendet',t='swissALTI3D (Höhenmodell)',pub='Bundesamt für Landestopografie swisstopo',
  rows=[('Datensatz-Seite',L('https://opendata.swiss/en/dataset/swissalti3d')),('Abdeckung','Schweiz und Liechtenstein'),('Nutzung',L('https://www.swisstopo.admin.ch/ogd-conditions','OGD-Bedingungen swisstopo')),('Stand in der Karte','Alternative mit höherer Auflösung')],
  q='© swisstopo'),
 dict(id='grenze',grp='Karte',st='nicht verwendet',t='Hoheitsgrenzen Liechtenstein',pub='Amt für Tiefbau und Geoinformation',
  rows=[('Datensatz-Seite',L('https://opendata.swiss/de/dataset/hoheitsgrenzen-liechtenstein')),('Download ZIP',L('https://service.geo.llv.li/download/getfileByUUID.php?id=7dd0cb7f-43f9-4db4-b83f-66b43a47f943')),
   ('WMS',L('https://service.geo.llv.li/wmsli/service?service=WMS&language=ger&request=GetCapabilities','GetCapabilities')+', Layer <code>llv.abi.av.gdegrenze</code>'),
   ('Inhalt','Landesgrenze und Gemeindegrenzen'),('Nutzung','Freie Nutzung, Quellenangabe ist Pflicht, '+L('https://opendata.swiss/de/terms-of-use#terms_by','Bedingungen')),('Stand in der Karte','Nicht verwendet, Landesgrenze kommt aus swisstopo. Für Gemeindegrenzen diese Quelle verwenden.')],
  q='Amt für Tiefbau und Geoinformation, Liechtenstein'),
 dict(id='zs',grp='Auto und Velo',st='verwendet',t='Verkehrsdaten Fahrrad und MIV (Zählstellen)',pub='Amt für Tiefbau und Geoinformation',
  rows=[('Datensatz-Seite',L('https://opendata.swiss/de/dataset/verkehrsdaten-fahrrad-und-miv')),('Download ZIP',L('https://service.geo.llv.li/download/verkehrszaehlstellen_li/verkehrszaehlstellen_li.zip')),
   ('Inhalt','Feste Zählstellen Velo und motorisierter Individualverkehr, Monats- und Quartalssummen'),('Aktualisierung','laufend'),
   ('Nutzung','Freie Nutzung, Quellenangabe ist Pflicht, '+L('https://opendata.swiss/de/terms-of-use#terms_by','Bedingungen')),('Abgeleitete Datei',L('daten/zaehlstellen.json','daten/zaehlstellen.json')+', 34 Zählstellen MIV und 30 Zählstellen Velo, Koordinaten von LV95 nach WGS84 umgerechnet, DTV und DWV als Mittel der Monatswerte 2024'),('Datenstand','Monatswerte Januar 2023 bis Juni 2025, Abruf 12.12.2026'),('Stand in der Karte','Lage und Jahresmittel aller Zählstellen. Die Rheinbrücken zeigen den Wert der nächsten Zählstelle. Die Simulation der Autos und Velos ist noch nicht auf diese Werte abgestimmt.')],
  q='Amt für Tiefbau und Geoinformation, Liechtenstein'),
 dict(id='jaw',grp='Auto und Velo',st='verwendet',t='Jahresauswertungen MIV und Radverkehr',pub='Amt für Hochbau und Raumplanung',
  rows=[('Übersichtsseite',L('https://www.llv.li/de/landesverwaltung/amt-fuer-hochbau-und-raumplanung/verkehrsplanung/grundlagen-und-daten','LLV, Verkehrsplanung, Grundlagen und Daten')),
   ('MIV 2025 Detail',L('https://www.llv.li/serviceportal2/amtsstellen/amt-fuer-hochbau-und-raumplanung/miv-jahresauswertung-2025-detail-.pdf','miv-jahresauswertung-2025-detail-.pdf')),
   ('MIV 2024',L('https://www.llv.li/serviceportal2/amtsstellen/amt-fuer-hochbau-und-raumplanung/miv-jahresauswertung-2024.pdf','miv-jahresauswertung-2024.pdf')),
   ('MIV 2023',L('https://www.llv.li/serviceportal2/amtsstellen/amt-fuer-hochbau-und-raumplanung/jahresauswertung-2023---miv.pdf','jahresauswertung-2023---miv.pdf')),
   ('Radverkehr 2025',L('https://www.llv.li/serviceportal2/amtsstellen/amt-fuer-hochbau-und-raumplanung/radverkehr-jahresauswertung-2025.pdf','radverkehr-jahresauswertung-2025.pdf')),
   ('Radverkehr 2024',L('https://www.llv.li/serviceportal2/amtsstellen/amt-fuer-hochbau-und-raumplanung/radverkehr-jahresauswertung-2024.pdf','radverkehr-jahresauswertung-2024.pdf')),
   ('Ältere Jahre','DTV 2016 bis 2021 und Detailauswertungen ab 2020 auf der Übersichtsseite'),('Format','PDF'),('Nutzung','Keine Lizenz angegeben'),
   ('Abgeleitete Datei',L('daten/zaehlstellen.json','daten/zaehlstellen.json')+', je Zählstelle DTV, DWV, Schwerverkehrsanteil, Tagesganglinie und Jahreswerte 2021 bis 2025, aus dem Text der PDF gelesen'),('Stand in der Karte','MIV 2025 Detail und Radverkehr 2025: Werte und Diagramme in der Kachel jeder Zählstelle, Tagesverlauf und Anzahl der simulierten Autos. Die Diagramme sind aus den Zahlen neu gezeichnet. Die Seiten der PDF sind verlinkt, nicht eingebettet, weil keine Lizenz angegeben ist.')],
  q='Amt für Hochbau und Raumplanung, Liechtenstein'),
 dict(id='fzb',grp='Auto und Velo',st='vorgesehen',t='Fahrzeugbestand 30. Juni 2025',pub='Amt für Statistik Liechtenstein',
  rows=[('Publikation',L('https://www.statistikportal.li/de/publikation/fahrzeugbestand-30-juni-2025/2025/01/v-1/p32592')),
   ('Tabellen XLSX',L('https://www.statistikportal.li/statistikportal/publications/562-fahrzeugbestand/2025/01/1/562.2025.01_02_fahrzeugbestand-2025-tabellen-.xlsx','562.2025.01_02_fahrzeugbestand-2025-tabellen-.xlsx')),
   ('Erscheinungsdatum','15.10.2025'),('Kennzahlen','43\'041 Motorfahrzeuge, davon 31\'683 Personenwagen'),('Nutzung','CC BY 4.0'),('Stand in der Karte','Noch nicht eingebunden')],
  q='Amt für Statistik Liechtenstein, Fahrzeugbestand 30. Juni 2025, CC BY 4.0'),
 dict(id='besch',grp='Pendler',st='verwendet',t='Beschäftigung 2024 (Zupendelnde)',pub='Amt für Statistik Liechtenstein',
  rows=[('Publikation',L('https://www.statistikportal.li/de/publikation/beschaeftigung-2024/2024/01/v-1/p32544')),
   ('Tabellen XLSX',L('https://www.statistikportal.li/statistikportal/publications/281-beschaeftigung/2024/01/1/281.2024.02.1_01_beschaeftigung-2024-tab.xlsx','281.2024.02.1_01_beschaeftigung-2024-tab.xlsx')),
   ('Relevante Tabellen','281.006 Beschäftigte aus dem Ausland nach Wohnregion und Arbeitsgemeinde, seit 2008. 281.005 Beschäftigte nach Wohnland und Staatsbürgerschaft, seit 2008'),
   ('Verwendete Tabellen im XLSX','Tabelle 1.14 Beschäftigte nach Wohnsitz und Arbeitsgemeinde. Tabelle 3.1 Zupendelnde nach Wohnsitz (Kanton, Region, Bezirk) und Arbeitsgemeinde'),('Abgeleitete Datei',L('daten/beschaeftigung_2024.json','daten/beschaeftigung_2024.json')+', beide Tabellen als JSON, Lage der Gemeinden als Näherung ergänzt'),
   ('Erscheinungsdatum','29.09.2025, Stichtag 31.12.2024'),('Kennzahlen','24\'943 Zupendelnde, 57.4 % der Beschäftigten. Aus der Schweiz 61.2 %, aus Österreich 34.6 %'),
   ('Nutzung','CC BY 4.0'),('Stand in der Karte','Arbeitsplätze: Ring je Arbeitsgemeinde nach Wohnsitz. Bereich Arbeit: Diagramm Wohnsitz und Arbeitsgemeinde. Arbeitswege: alle Zahlen der Tabellen 1.14 und 3.1, auf das Strassennetz gelegt.')],
  q='Amt für Statistik Liechtenstein, Beschäftigung 2024, CC BY 4.0'),
 dict(id='umfrage',grp='Pendler',st='teilweise verwendet',t='Mobilität und Verkehr, Umfrage 2020',pub='Amt für Hochbau und Raumplanung',
  rows=[('Download PDF',L('https://www.llv.li/serviceportal2/amtsstellen/amt-fuer-hochbau-und-raumplanung/mobilitat-und-verkehr-das-ergebnis-einer-mehrstufigen-umfrage-2020.pdf','mobilitat-und-verkehr-das-ergebnis-einer-mehrstufigen-umfrage-2020.pdf')),
   ('Inhalt','Ergebnis einer mehrstufigen Umfrage zu Mobilität und Verkehr, Befragung 2019'),('Stand in der Karte','Verkehrsmittel auf dem Arbeitsweg, in der Kachel beim Klick auf ein Auto'),('Nutzung','Keine Lizenz angegeben')],
  q='Amt für Hochbau und Raumplanung, Liechtenstein'),
]
SIM=[('Autos, Anzahl','Die Punkte sind simuliert, ihre Anzahl ist berechnet. Grundlage ist die Grundgleichung des Verkehrsflusses: Verkehrsstärke q = Verkehrsdichte k mal Geschwindigkeit v (Greenshields 1935, Lighthill und Whitham 1955). Daraus folgt für jeden Strassenabschnitt: Fahrzeuge gleichzeitig auf dem Abschnitt = Fahrzeuge pro Stunde mal Länge durch Geschwindigkeit. Die Karte summiert das über alle Abschnitte im Ausschnitt.'),
 ('Autos, Verkehrsstärke','Fahrzeuge pro Stunde = Werktagsverkehr (DWV 2025) mal Anteil der Stunde am Tag. Strassen im Umkreis von 700 m um eine Zählstelle erhalten den gezählten Wert, Quartierstrassen im Umkreis von 250 m. Haupt-, Verbindungs- und Sammelstrassen ohne Zählstelle erhalten den Median der Zählstellen desselben Strassentyps, bei weniger als drei Zählstellen eine Annahme (Hauptstrasse 9\'000, Verbindungsstrasse 5\'000, Sammelstrasse 2\'500). Immer angenommen sind: Autobahn A13 25\'000 Fahrzeuge pro Werktag (12\'500 je Fahrbahn, keine Zählstelle im Datensatz), Autostrasse 12\'000, Quartierstrasse 300. Der Kartenausschnitt reicht über Liechtenstein hinaus bis Sargans, Gams und Feldkirch.'),
 ('Autos, Tagesverlauf','Mittel der Tagesganglinien 2025 aller 34 Zählstellen für Motorfahrzeuge, gewichtet nach Verkehrsmenge. Spitze zwischen 17 und 18 Uhr mit 8.9 % des Werktagsverkehrs, Morgenspitze zwischen 7 und 8 Uhr mit 8.3 %. Samstag und Sonntag: 58 % eines Werktags, berechnet aus dem Verhältnis von DTV zu DWV über alle Zählstellen. Die Aufteilung auf Samstag und Sonntag ist nicht erfasst. Der Zeitregler zeigt diesen Verlauf als Balken je Stunde: rot ab 85 % der Spitzenstunde eines Werktags (Stosszeit), orange ab 65 % (dicht), sonst grau.'),
 ('Autos, Annahmen und Grenzen','Geschwindigkeit je Strassentyp angenommen: Autobahn 108, Autostrasse 79, Hauptstrasse 50, Verbindungsstrasse 47, Sammelstrasse 40, Quartierstrasse 29 km/h. Jeder Punkt startet zufällig, gewichtet nach der Zahl der Fahrzeuge je Abschnitt, fährt an Kreuzungen zufällig weiter und wird nach 50 bis 160 Sekunden neu gesetzt. Einzelne Fahrten, Ampeln und Stau sind nicht abgebildet. Die Position eines Punkts ist keine Messung.'),
 ('Stau','Keine Live-Messung. Die Karte schätzt die Auslastung: Fahrzeuge pro Stunde geteilt durch die Leistungsfähigkeit der Strasse. An Zählstellen stammt der Stundenwert aus der Tagesganglinie 2025 dieser Zählstelle, sonst aus dem geschätzten Werktagsverkehr. Angenommene Leistungsfähigkeit in Fahrzeugen pro Stunde über beide Richtungen: Hauptstrasse 1\'800, Verbindungsstrasse 1\'700, Sammelstrasse 1\'200, Autostrasse 2\'400, Autobahn 3\'600 je Fahrbahn. Strassen mit Zählstelle und mehr als 4\'000 Fahrzeugen pro Werktag gelten als Hauptstrasse. Ab 70 % gilt ein Abschnitt als dicht, ab 90 % als Stau. Ab 70 % fahren die simulierten Autos langsamer, bei 100 % mit einem Viertel der Geschwindigkeit. Unfälle, Baustellen und Rückstau an Knoten sind nicht erfasst.'),
 ('Autos, Besetzung','Im Mittel 1.5 Personen pro Auto (Schweiz, Mikrozensus Mobilität und Verkehr 2021, BFS und ARE). Für Liechtenstein liegt kein eigener Wert vor. Arbeitsweg laut Umfrage 2019: Erwerbstätige mit Wohnsitz in Liechtenstein 66 % allein im Auto, 3 % Fahrgemeinschaft, 11 % Bus und Bahn, 9 % Velo, 8 % zu Fuss. Zupendelnde 70 % allein im Auto, 6 % Fahrgemeinschaft, 14 % Bus und Bahn, 7 % Velo. Es sind Mittelwerte selbst geschätzter Anteile, keine gezählten Fahrten.'),
 ('Velos','Simulation wie Autos, Spitzenstunde 220 Velos, nachts 30 %. Nicht aus den Zählwerten berechnet.'),
 ('Arbeitswege','Zahl der Beschäftigten je Wohnort und Arbeitsgemeinde aus Beschäftigung 2024, Tabellen 1.14 und 3.1. Der Weg ist geschätzt: schnellste Strecke auf dem Strassennetz bei üblicher Geschwindigkeit je Strassentyp, alle Verkehrsmittel zusammen. Das Verfahren ist eine Bestweg-Umlegung (alles oder nichts, Ortúzar und Willumsen 2011) mit dem Kürzeste-Wege-Algorithmus von Dijkstra (1959). Wohnorte im Ausland sind an Punkten am Kartenrand gebündelt (Buchs, Sevelen, Trübbach, Haag, Gams, Sargans, Sennwald). Aufteilung innerhalb Werdenberg nach Einwohnerzahl angenommen. Wege aus Österreich beginnen an den Grenzübergängen Schaanwald, Mauren und Schellenberg, aufgeteilt nach dem gezählten Tagesverkehr 2024, weil die Kartendaten in Österreich keine Strassen enthalten. Wege innerhalb derselben Gemeinde sind nicht dargestellt.'),
 ('Busverlauf','Weg zwischen zwei Haltestellen im Browser über das Strassennetz von swisstopo berechnet. Wenn kein plausibler Weg gefunden wird, gerade Linie.'),
 ('Bahnverlauf','Gleise aus den Kartendaten von swisstopo in voller Auflösung, Schweiz und Liechtenstein. In Österreich enthalten diese Daten kein Gleis, dort gerade Linie ab der Grenze.')]
FILES=[('daten/haltestellen.geojson','Haltestellen','GeoJSON, 406 Punkte, WGS84, Name pro Haltestelle'),
 ('daten/linien.geojson','Linienverläufe','GeoJSON, 164 Verläufe, WGS84, Attribute linie, art, von, nach, haltestellen. Gerade von Haltestelle zu Haltestelle'),
 ('daten/linien_fahrten.csv','Fahrten pro Linie','CSV, 38 Linien, Anzahl Fahrten Werktag, Samstag, Sonntag'),
 ('oev.json','Fahrplan kompakt','JSON, alle Fahrten mit Haltestellenfolge, Abfahrtsminuten und Kalender als Bitmaske ab 13.12.2026'),
 ('daten/gtfs_li2.py','Auswertungs-Script','Python, liest die GTFS-ZIP und erzeugt oev.json')]
stc={'verwendet':'s-ok','teilweise verwendet':'s-part','vorgesehen':'s-plan','nicht verwendet':'s-no'}
cards=''
for grp in ['ÖV','Karte','Auto und Velo','Pendler']:
    cards+=f'<h2 id="g-{E(grp)}">{E(grp)}</h2>\n'
    for d in [x for x in D if x['grp']==grp]:
        rows=''.join(f'<tr><th>{E(k)}</th><td>{v}</td></tr>' for k,v in d['rows'])
        cards+=f'''<article class="card" id="{d['id']}"><div class="ch"><h3>{E(d['t'])}</h3><span class="st {stc[d['st']]}">{E(d['st'])}</span></div><p class="pub">{E(d['pub'])}</p><div class="tw"><table>{rows}<tr><th>Quellenangabe</th><td><code>{E(d['q'])}</code></td></tr></table></div></article>\n'''
sim=''.join(f'<tr><th>{E(a)}</th><td>{E(b)}</td></tr>' for a,b in SIM)
files=''.join(f'<tr><th><a href="{f}" download>{E(t)}</a></th><td><code>{E(f)}</code><br>{E(d)}</td></tr>' for f,t,d in FILES)
nav=''.join(f'<a href="#{d["id"]}">{E(d["t"])}</a>' for d in D)
page=f'''<!doctype html>
<html lang="de-CH"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Datenquellen Verkehrskarte Liechtenstein</title>
<meta name="description" content="Alle Datenquellen der Verkehrskarte Liechtenstein mit Herausgeber, direkten Download-Links, Format, Aktualisierung und Nutzungsbedingungen.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;700;800&family=DM+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>
:root{{--ultra:#3530c0;--paper:#f3f1ea;--card:#fff;--ink:#1e2029;--mute:#5c5f6b;--line:#dcd9cf;--li:#d3f26a}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--paper);color:var(--ink);font:16px/1.55 Figtree,system-ui,sans-serif}}
.wrap{{max-width:1080px;margin:0 auto;padding:0 max(5vw,16px)}}
header{{background:var(--ultra);color:#fff;padding:40px 0 32px}}
h1{{font-size:clamp(30px,4.5vw,46px);line-height:1.05;letter-spacing:-.02em;margin:0 0 10px;font-weight:800}}
header p{{margin:0;color:#dcdaf7;max-width:62ch}}
.btns{{display:flex;flex-wrap:wrap;gap:8px;margin-top:18px}}
.btns a{{color:#1e2029;background:var(--li);text-decoration:none;font-weight:700;padding:8px 16px;border-radius:30px}}
.btns a.o{{background:none;color:#fff;border:1.5px solid #fff}}
nav.toc{{display:flex;flex-wrap:wrap;gap:6px;padding:18px 0}}
nav.toc a{{font-size:14px;color:var(--ink);border:1.5px solid var(--ink);border-radius:20px;padding:3px 10px;text-decoration:none}}
h2{{font-size:28px;letter-spacing:-.02em;margin:34px 0 12px;font-weight:800}}
.card{{background:var(--card);border:1px solid var(--line);border-radius:20px;padding:18px 20px;margin-bottom:14px}}
.ch{{display:flex;justify-content:space-between;align-items:baseline;gap:10px;flex-wrap:wrap}}
h3{{font-size:20px;margin:0;font-weight:700;letter-spacing:-.01em}}
.pub{{margin:2px 0 10px;color:var(--mute);font-size:15px}}
.st{{font:500 13px "DM Mono",monospace;border-radius:12px;padding:2px 10px;white-space:nowrap}}
.s-ok{{background:var(--li)}}.s-part{{background:#ffe27a}}.s-plan{{background:#dcd9cf}}.s-no{{background:none;border:1px solid var(--line);color:var(--mute)}}
.tw{{overflow-x:auto}}
table{{border-collapse:collapse;width:100%;font-size:15px}}
th{{text-align:left;font-weight:500;color:var(--mute);width:190px;padding:7px 12px 7px 0;vertical-align:top;border-top:1px solid var(--line)}}
td{{padding:7px 0;vertical-align:top;border-top:1px solid var(--line);overflow-wrap:anywhere}}
a{{color:var(--ultra)}}
code{{font:400 13.5px "DM Mono",monospace;background:#f3f1ea;border-radius:6px;padding:1px 5px;overflow-wrap:anywhere}}
footer{{color:var(--mute);font-size:14px;padding:30px 0 50px}}
@media(max-width:640px){{th{{display:block;width:auto;padding-bottom:0;border-top:1px solid var(--line)}}td{{display:block;border-top:0;padding-top:2px}}}}
</style></head><body>
<header><div class="wrap"><h1>Datenquellen Verkehrskarte Liechtenstein</h1>
<p>Alle Daten der Karte mit Herausgeber, direktem Download, Format, Aktualisierung und Nutzungsbedingungen. Links geprüft am 11.12.2026. Nicht-kommerzielles Studienprojekt.</p>
<div class="btns"><a href="./">Zur Karte</a><a class="o" href="#dateien">Abgeleitete Dateien</a><a class="o" href="#simulation">Simulationen und Annahmen</a></div></div></header>
<main class="wrap"><article class="card" id="hinweis" style="margin-top:24px"><p class="pub">Hinweis: Studienprojekt</p><p style="margin:6px 0 0">Diese Website ist ein nicht-kommerzielles Studienprojekt. Sie verwendet ausschliesslich öffentlich zugängliche Daten. Die Daten werden nicht verkauft und nicht gewerblich genutzt. Die Rechte an den Daten bleiben bei den genannten Herausgebern. Die Website ist keine amtliche Publikation.</p></article>
<nav class="toc" aria-label="Datensätze">{nav}</nav>
{cards}
<h2 id="simulation">Simulationen und Annahmen</h2>
<article class="card"><p class="pub">Diese Teile der Karte sind keine Messdaten.</p><div class="tw"><table>{sim}</table></div></article>
<h2 id="literatur">Literatur zur Berechnung</h2>
<article class="card"><div class="tw"><table>
<tr><th>Verkehrsfluss</th><td>Greenshields, B. D. (1935). A study of traffic capacity. Highway Research Board Proceedings, 14, 448–477.</td></tr>
<tr><th>Verkehrsfluss</th><td>Lighthill, M. J., und Whitham, G. B. (1955). On kinematic waves II: A theory of traffic flow on long crowded roads. Proceedings of the Royal Society A, 229, 317–345.</td></tr>
<tr><th>Umlegung</th><td>Ortúzar, J. de D., und Willumsen, L. G. (2011). Modelling Transport (4. Auflage). Wiley.</td></tr>
<tr><th>Kürzeste Wege</th><td>Dijkstra, E. W. (1959). A note on two problems in connexion with graphs. Numerische Mathematik, 1, 269–271.</td></tr>
<tr><th>Besetzung</th><td>Bundesamt für Statistik und Bundesamt für Raumentwicklung (2023). Mobilitätsverhalten der Bevölkerung. Ergebnisse des Mikrozensus Mobilität und Verkehr 2021. <a href="https://www.are.admin.ch/dam/are/de/dokumente/verkehr/dokumente/mikrozensus/mzmv-infografik2021.pdf.download.pdf/Infografik%20MZMV%202021%20DE.pdf">Infografik</a></td></tr>
</table></div></article>
<h2 id="dateien">Abgeleitete Dateien</h2>
<article class="card"><p class="pub">Aus dem Fahrplan 2027 erzeugt, für die Übernahme in eine andere Karte. Quellenangabe: Fahrplan 2027, Geschäftsstelle SKI, opentransportdata.swiss.</p><div class="tw"><table>{files}</table></div></article>
</main><footer class="wrap">Stand 13.12.2026. Verkehrskarte Liechtenstein, Prototyp.</footer>
</body></html>'''
import os
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','daten.html'),'w').write(page)
print(len(page))
