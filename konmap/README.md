# KonMap

Master copy of the city maps. This folder is the source of truth and the backup (Git keeps every version).
The claude.ai artifact and the GitHub Pages copy are both just this folder, published.

## Where it lives

| What | Where |
|---|---|
| Source + backup | `kon120107/Kon-Hosting`, folder `konmap/` |
| Live artifact (the one you open) | **KonMap** — slug in `REGISTRY.md` |
| Public copy | GitHub Pages: `/konmap/` in Kon-Hosting |

## Layout

```
konmap/
  index.html                 launcher: lists cities; index.html#turin opens Turin
  cities/index.json          which cities exist and which engine each uses
  cities/<id>/city.json      everything about one city (see "City file")
  cities/<id>/base.json      the city's base map
  cities/<id>/reports.json   research reports for the Study tab (optional)
  cities/<id>/curation.json  hand-written input for tools/build_city.py (new cities; Turin has none)
  engines/<name>/<ver>/      one engine version (the map program)
  shared/glyphs.json         map label fonts, shared by all engines
  tools/                     build a city file from research, base maps, migrate old pages (see tools/README.md)
  REGISTRY.md                live artifacts, rules, change log
```

## Rules (for Claude too)

1. **An engine exists once.** No city holds its own copy of the map program. City files hold only data.
2. **Several engines are allowed** (e.g. a trip engine, a long-stay engine). Each city names one in
   `cities/index.json` and in its `city.json` `meta.engine`, e.g. `concrete/0.3`.
3. **Engine versions:** small fixes edit the current version folder in place (Git keeps the old one).
   A change that could break or change other cities gets a new folder (`concrete/0.4`); cities move to it
   one by one, deliberately.
4. **No variant copies** (no more 2.0A next to 2.0). An experiment is a switch inside the engine, tried in the
   *KonMap Lab* artifact, logged, then kept or removed.
5. **Only the artifacts in `REGISTRY.md` are edited.** Everything else is legacy and read-only.
6. Every change: edit here → commit → republish the artifact from this folder → add a line to the change log.
7. **The map is for using.** No development notes, version strings or build remarks in the page; those go in the
   change log and the project docs.

## City file (`city.json`)

| Key | What |
|---|---|
| `meta` | `id`, `name`, `engine`, `source` (`kon` = curated by Kon), `updated` |
| `cfg` | city settings the engine reads: base map file, reports list, metro lines |
| `cc` | city config: bounds, labels, colours, help note |
| `data` | `sights` (all places) and `offmap` |
| `guide` | the long text per place |
| `routes` | planned area walks |
| `tours` | curated tours by era and by theme |
| `offids`, `evdata`, `paths` | day trips, events, optional route paths |

## Guide text (`guide` in `city.json`)

Each place id maps to `{t, l, p, x, s, u}`:

| Key | What |
|---|---|
| `t` | title |
| `l` | label (e.g. `main stop`) |
| `p` | the guide: first paragraph is the intro, then up to 2–3 more. Keep it short. |
| `x` | optional longer reading: more paragraphs, hidden behind a **Read more ▾** button under the guide |
| `s` | sources line (plain text) |
| `u` | optional outside links `[["Wikipedia", "https://…"], …]`, shown as buttons under the guide (use for the page the text was drawn from) |

Inside any paragraph (`p` or `x`):

- `[[place-id]]` or `[[place-id|words]]` — tap opens that place's guide (with a **← Back** button to return) and flies the map there
- `[[route:ID|words]]` / `[[tour:ID|words]]` — tap opens that walk or tour on the map
- `[words](https://…)` — outside link
- `**bold**`, `*italic*`

A place id that does not exist shows as plain words, so a typo cannot break a guide.

## Areas file (`areas.json`, optional)

A city with `"areasFile": "areas.json"` in its `cfg` gets an **Areas** tab: the city painted by what people write about its streets. The buttons are read from the file, so lenses can be added, removed or renamed without code.

- `lenses`: list of `{id, name, note, type, ...}`. `type: "level"` has a `color` and 3 `levels` (`["", "low", "mid", "high"]`, index 0 = nothing). `type: "cat"` has `cats: [{id, name, color}]`.
- `areas`: list of `{id, name, poly: [[lat,lon],…], v: {<lensId>: level number | category id | [category ids]}, text, next, src: [[label, url],…]}`. Every area needs a value for every lens; `0` or a missing value means not painted.
- Edges are rough on purpose. Read it as a heat map, not a border.

## Transit file (`transit.json`, optional)

A city with `"transitFile": "transit.json"` in its `cfg` gets a **Transit** tab.

- `zones`: `[{z, polys: [[[lat,lon],…],…], c: [lat,lon]}]`; `adj`: `{zone: [neighbour zones]}` (ring counting).
- `lines`: `[{id, n, c (colour), k (m metro / s S-train / l local / r regional), p: [[[lat,lon],…],…]}]`.
- `stations`: `[{n, ll, z: [zones], a (1 = zone less sure)}]`; `prices`: `{rk: {zones: kr}, single: {…}, year}`; `note`.
- Built for Copenhagen by `tools/transit/` (zone PDF + OSM extract).

## Explanations ("?" buttons)

Small **?** buttons open a note with a term's meaning or approximate prices. No code needed, only data:

- **In any text** (guide paragraphs `p`/`x`, area `text`/`next`): `{?term|what it means}` shows the term with a **?**.
- Optional in `areas.json` (23 Dec 2026, first used by Iraq): `tab` (name of the tab and list), `hint` (line under the tabs), `labelZoom` (zoom at
  which names appear, default 14); an area may have `lb`, a short name for the map.
- Optional in `cfg`: `driveFrom` (start of the driving times; each place then has `dr: [minutes, km, 1 if the last part is off the mapped roads]`,
  made with `tools/drive_times.py`), `findEg` (example in the search box), `evNames`/`evOrder`/`evDays` (names and order of the event kinds,
  days in the date menu). An event with `place` uses that place's pin and links to its guide. `evdata.closedTitle` renames the closed box.
- "Show to a driver" appears by itself for places whose name (` · ` + Arabic) or `q` is in Arabic script.
- **In `areas.json`** a lens, a category (`cats[]`), an area, or the area prices can carry `info`; a level lens can carry `levelsInfo` (a list parallel to `levels`, index 0 unused). `info` is a string, or an object:
  `{"t": "title", "x": "text or [paragraphs]", "prices": [["Espresso at the bar", "€1.20–1.50", "optional note"]], "note": "small print", "u": [["label", "https://…"]]}`.
- **Prices on an area card:** `"prices": [["Espresso at the bar", "€1.20–1.50", "optional ? text"], …]` and optional `"pricesInfo"` (explains how the prices were gathered). They show as an "Approximate prices" table.
- Where each appears: lens `info` after the lens note, category/level `info` next to its legend entry, area `info` after the area name.
- **Dots on a lens:** a lens may carry `"spots": [{"n": name, "ll": [lat, lon], "t": note, "a": true if approximate, "paid": true, "trap": true, "q": Google Maps search}]` plus `"spotsName"` (list heading) and `"spotColor"`. They show only while that lens is on; tap for the note.
- The area card and ? notes open as pop-ups (bottom sheet on phones) that close with ×, a tap outside, or back.

## Two content layers (planned)

- **Curated (Kon):** everything in these files. Implicitly `source: kon`.
- **Community:** places, reviews, comments and photos added by invited people. These will live in the artifact's
  database (not in Git), each row with author id and date, and the engine shows them labelled as such.
  Sign-in covers Kon and people he invites.


## Basics file (cemeteries, toilets, supermarkets)
`cfg.basicsFile` → `{label, info:[{title, md, s}], items:[{c:'cem'|'wc'|'shop', n, ll:[lat,lon], ref (existing place id, instead of n/ll), m (main), a (approximate pin), t (one line), w (hours/price), q (address), p:[paragraphs], s (sources), pid}], dots:{wc:[[lat,lon,note]], shop:[[lat,lon,name,note]]}, dotsNote}`. Shown only in Sites, behind the button at the bottom of What to show.
