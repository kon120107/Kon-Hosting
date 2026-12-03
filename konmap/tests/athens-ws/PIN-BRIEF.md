# Pin lane brief (BRIEF §6.2)

You pin the **core** rows (and `daytrip` start points) of the register file(s) you are given. Do not commit or push.
Blind rule: never open `konmap/cities/athens/`, `konmap/tests/rome-ws/`, `konmap/REGISTRY.md`.

## Method
- For each row: Google Places (`mcp__widgets__places_search`, load it with ToolSearch "select:mcp__widgets__places_search"
  if needed). Batch up to 10 queries per call (one per stop: Greek or English name + area, e.g.
  "Πρόσφυγικά Λεωφόρου Αλεξάνδρας Αθήνα"). Places output is huge (reviews): read only what you need and write
  results to the output file after every call.
- Accept a Places hit only if it is clearly the same thing (name and area match). Take lat, lon, address, place_id,
  business_status (OPERATIONAL / CLOSED_TEMPORARILY / CLOSED_PERMANENTLY).
- No match (plaques, bullet holes, small memorials, ruins, spots in parks): keep the register coordinates, or derive
  them from the address/cross-street (WebSearch allowed only for this, at most 10 searches per lane; WebFetch of an
  OSM/Wikipedia/municipal page with coordinates is fine) and mark `"pin": "a"`.
- If a register coordinate is more than ~300 m from the Places result for the same place, trust Places and note it.
- One line of 2026 news only if a search result you already have shows it (closure, restoration, reopening).

## Output: `konmap/tests/athens-ws/pins/<lane-id>.json`
A JSON list, one object per row: `{"id", "name", "lat", "lon", "q" (postal address), "pid" (or null),
"status" (open / closed / closed-temp / ruin / street), "pin" ("a" if approximate, else omitted), "news" (or null),
"note" (or null)}`. Valid JSON (check with python). Write it progressively (rewrite the file after each batch).

## Return
Under 80 words: rows pinned exact / approximate, any row you think is wrong or gone.
