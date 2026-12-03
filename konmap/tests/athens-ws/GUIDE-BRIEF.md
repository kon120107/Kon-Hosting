# Guide lane brief (BRIEF §6.3, §7)

You write the stop records and guides for the **core** rows of the register file(s) you are given (and the daytrip rows,
if any). Do not commit or push. Blind rule: never open `konmap/cities/athens/`, `konmap/tests/rome-ws/`,
`konmap/REGISTRY.md`. No WebSearch; WebFetch the sources cited in a row when you need facts (≤ 2 per stop, skip
URLs that hang). Facts come from the register row and those sources — never from review snippets. Your own general
knowledge may add context, but anything not in a source is flagged ("unverified", "reportedly").

## Reader
Kon: Greek, lives in Chalandri, knows Athens, walks a lot. Plain English, short sentences, no marketing words, no
"hidden gem". Lead with what you physically see and the find-it detail. Read §3 and §7 of BRIEF.md and the shape in
`konmap/tests/athens-ws/example-city.json` (sights and guide entries).

## Output: `konmap/tests/athens-ws/guides/<lane-id>.json`
JSON object `{"sights": [...], "guide": {...}, "offmap": [...], "offguide": {...}}`:
- `sights[]` (core rows): `{"id", "name" (English, short; Greek name in brackets only if it helps), "main" (true for
  f ≥ 4 or interest 5), "opt": false, "blurb" (one line: what it is + the find-it detail), "when" (hours/state, one
  line; "Always visible from the street." where so), "nv" (true if hours/state not confirmed for 2026), "q" (postal
  address), "days": null, "k", "v", "ip": [i, p], "f"}` — lat/lon are added later from the pins; leave them out.
- `guide[id]`: `{"t": name, "l": "main stop" | "minor stop" | "plaque", "p": [paragraphs], "s": "sources line"}`.
  Main stops 3–4 paragraphs, minor ≥ 2, plaques may be 1. First paragraph: what you see and why stop (very good,
  2–4 sentences). Then story, wider history, practical status, disputes/myths. `s` = short source names
  (site/publication), "Map pin approximate" when the register says so.
- `offmap[]` (daytrip rows): `{"id", "name", "blurb", "when", "q"}`; `offguide[id]` same shape as guide, 3–5
  paragraphs covering the trip's contents in a sensible order (with how to get there by car/bus).
Write progressively (rewrite the file after every ~5 stops); check it parses with python.

## Return
Under 80 words: guides written (main/minor/plaque), stops you dropped or doubted and why.
