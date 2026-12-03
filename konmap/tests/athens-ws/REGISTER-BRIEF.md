# Register lane brief (merge step, BRIEF §6.1)

You turn the raw discovery rows of ONE zone into that zone's register. No web searches; WebFetch only if a row's
facts are unclear and a cited URL settles it (keep it rare). Do not commit or push.

## Input
`konmap/tests/athens-ws/raw.json` — all discovery rows (fields: cid = duplicate-cluster hint, file, n, name, cat,
place, lat, lon, what, status, i, p, o (S/K), label, src, zone, lead). Load it with python and filter `zone == <yours>`.
Also scan rows of other zones whose name or place clearly belongs to your zone (zone tagging is automatic and can be
wrong near borders) and rows with zone None. `cid` is only a hint: it both over-merges (same municipality word) and
misses duplicates (Greek vs English names) — decide yourself. Rows from different lanes often describe the same place
with different details: merge them, keeping every useful detail and every source.

Also read the "Extra details for wave-1 rows" sections of finds files mentioning your zone (grep for them) and fold
those details in.

## Decide for each distinct place
- `keep`: **core** (goes on the map as a stop), **extra** (fine but not needed; kept in the register only),
  **daytrip** (outside the walkable basin, worth its own trip — only in the attica and mountains zones), **drop**
  (unfit for Kon's taste, gone without trace, duplicate, myth with nothing to see, illegal-only access, private
  interior with nothing visible). Taste: read §3 of `konmap/tests/athens-ws/BRIEF.md`.
- Core stops must be places you can stand at and see something (a building, ruin, plaque, scar, view, interior open
  to the public). A lost building with nothing left is core only if a plaque/trace marks it — else extra.
- Major sights stay core, each with a find-it detail.
- Core quota for your zone (aim, ±20%): centre 85, inner 50, piraeus 35, west 30, south 30, east 30, north 35,
  mountains 20 core + up to 6 daytrip, attica 0 core + 12–16 daytrip (group several finds into one day trip: e.g.
  "Lavrio mines and the French company town" carries all Lavrio finds as its contents).

## Output: `konmap/tests/athens-ws/register/<zone>.md`
Header line with zone and counts (core / extra / daytrip / drop; S vs K among kept). Then ONE table, core rows first:

| id | keep | Name (English — Greek) | k | v | ip | f | lat, lon | q (postal address or best place text) | Find-it detail / what to look for (1 line) | Facts (2–4 short lines, with years, names) | Status 2026 | Origin S/K | Label | Sources (URLs) | From (file#n, …) |

- `id`: stable short slug, lowercase ascii, unique (prefix nothing; e.g. `koile`, `zenetosamalias34`).
- `k`: one of arch, under, land, museum, relic, scar, exec, plaque, cafe, library, church, shop
  (arch = buildings/architecture/industry; under = underground; land = landscape, hills, viewpoints, parks,
  cemeteries-as-landscape; relic = ancient/medieval remains, odd objects; scar = bullet/shell marks, war damage;
  exec = execution sites and their memorials; plaque = plaques, small memorials, spots of events; cafe = cafés, bars;
  library = libraries, bookshops, campuses; church = all religious buildings; museum; shop).
- `v`: list key — A = brutalist, concrete, industrial, abandoned; B = quick historical sights (default);
  C = where thinkers sat (cafés, bookshops, libraries).
- `ip`: [interest, presence] 1–5. `f`: fame 1–5 (5 = everyone knows it, 1 = locals barely do).
- Origin: S if any merged row is S. Label: best label among merged rows.
- Daytrip rows: one row per trip, `q` = start point, facts list the trip's contents; list the merged finds in From.
Then a short "Drop log" (name — reason, one line each) and a "Notes" section (uncertain merges, conflicting facts,
myths to flag).

## Return to the main chat
Under 120 words: counts (core / extra / daytrip / drop, S vs K), and anything the main chat must know.
