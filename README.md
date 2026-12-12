# Verkehrskarte Liechtenstein

Prototyp einer interaktiven 3D-Verkehrskarte von Liechtenstein. Nicht-kommerzielles Studienprojekt.

- Karte: `index.html` (Varianten Voxel mit three.js und Karte mit MapLibre und swisstopo)
- Datenquellen mit Links: `daten.html`
- Abgeleitete Dateien: `daten/` und `oev.json`
- Scripts: `scripts/gtfs_li2.py` erzeugt `oev.json` aus der GTFS-Datei von opentransportdata.swiss, `scripts/mk_daten.py` erzeugt `daten.html`
- Echtzeit: `netlify/functions/rt.mjs` liefert unter `/api/rt` die Verspätungen (GTFS-RT) für die Linien der Karte. Der API-Schlüssel steht in der Netlify-Umgebungsvariable `OTD_API_KEY`

Veröffentlicht über Netlify, Projekt `verkehrskarte-li-prototyp`.
