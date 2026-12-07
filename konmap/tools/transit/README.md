# tools/transit (Copenhagen, 7 Dec 2026)

Run in this order in one working folder: osm_transit.py (routes+stations from the OSM pbf) → pdf_zones.py (zone shapes, labels, station dots from the DOT zone PDF) → geo.py/icp.py (match dots to OSM stations, polynomial fit) → warp2.py (thin-plate warp of the zones, writes zones.pkl) → build_transit.py (zones, adjacency, lines, station zones → transit-raw.json; then add prices/note and save as cities/copenhagen/transit.json). water.py adds OSM lakes/harbour to base.json. Paths inside point at the uploads of that day.
