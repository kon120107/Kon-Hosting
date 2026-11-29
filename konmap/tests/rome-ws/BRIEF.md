# Rome web-search test — brief

You are building a fresh Rome map for KonMap, the personal city-map app of Kon (Konstantinos). Rome already has a
map, built from many Research-tool ("deep research") reports plus manual passes. **This test rebuilds it with ordinary
web search only**, to see whether that is enough, and at what usage cost. Work as if no Rome map existed.

## 1. Rules of the test
- **Tools:** WebSearch (standard; extended mode allowed but log it separately), WebFetch, Google Places
  (`places_search`) for pins, your own knowledge. **Not allowed:** the Research tool / deep research / extended search
  task, subagents (they hide the search count).
- **Stay blind to the old Rome map.** Do not open, search or read: `konmap/cities/rome/` (any file), any repo path
  with "rome" in it except `konmap/cities/rome-ws/` and `konmap/tests/rome-ws/`, `konmap/REGISTRY.md`, any KonMap
  project docs, the Research Shelf, past chats about Rome, or the KonMap / KonMap Lab artifacts' Rome pages.
  Your own general knowledge of Rome is fine and expected.
- **Count everything** in `LOG.md` (template there): searches, fetches, Places lookups, distinct sources.
- Be honest in the log: where coverage is thin, say so. A thin result is a valid test result.

## 2. Setup
1. Attach the GitHub repo `kon120107/Kon-Hosting` with push access; clone branch `konmap-lab-areas`; make your
   own branch `rome-ws-test` from it. Push there, never to `main`.
2. Files you own: `konmap/cities/rome-ws/city.json` (skeleton ready: map settings filled, data empty),
   `konmap/tests/rome-ws/` (this brief, `LOG.md`, `STATUS.md`, your `register.md`).
   `konmap/cities/rome-ws/base.json` is the street map (OpenStreetMap, all of Rome to Ostia/Fiumicino): use it, don't edit it.
3. Shape of the city file: `konmap/tests/rome-ws/example-city.json` (three Athens stops, one walk, one tour,
   one day trip, one plan). Field meanings in §6.
4. Check your work any time with `python3 konmap/tools/check_city.py rome-ws`.
5. Publish to the **KonMap Lab** artifact (slug `c466c4e7-a3af-45a2-81e9-59b6ca27285e`), the city "Rome (web search
   test)": `publish_files`, mode patch, only `cities/rome-ws/city.json` (base map, engine and launcher are already
   there). Call `list_files` before the first publish. Don't touch other files of the Lab.

## 3. Who it is for (taste)
Kon is visiting Rome. He walks a lot and treats walking through areas as sightseeing. He wants the **major sights
too** (every first-visit classic, with a find-it detail most people miss), plus a lot of the unusual:
- **Concrete, modernist and left behind:** brutalist and modernist buildings, postwar housing estates and planned
  quarters, concrete churches, bunkers and forts, industrial ruins and reused factories, abandoned sites you can
  legally see, odd infrastructure (water, rail, power), Cold War and wartime traces, science heritage.
- **Churches as a treasure hunt:** modern/brutalist churches; interiors with historic references, odd relics or
  macabre themes (bones, skeletons, death imagery); one clue per church of what to look for.
- **Pass-by micro-history:** exact spots where something happened, executions, scars (bullet and shell marks),
  plaques, flood marks, firsts, odd monuments, historic toilets, standard measures, quirky inscriptions.
- **Places to sit where thinkers sat:** cafés, bars, bookshops, libraries and reading rooms still open, with documented
  links to writers, scientists, revolutionaries. Not house-museums. Flag myths and marketing.
- **Standing interests:** cemeteries (especially designed ones), public libraries, university campuses, residential
  areas whose buildings have special architectural character, underground sites.
- **A minor layer:** film, book and game locations.
Push beyond this list; include some things outside it. Use Italian sources and Italian search terms, not only English.

## 4. Size target (this is a stress test)
Aim for the scale of a big map, and report honestly how far you got:
- **~300 stops** (stretch: 450+), across the centre and the outer quarters, each with a checked pin.
- Every stop on exactly one **area walk** (expect 30–60 walks), plus **10–20 tours** by topic, **10–15 day trips**.
- **Plans:** "3–5 days" (~10 walks) and "1 day" (2 walks), each with tastes Classic / Uncommon / To see / Story.
- **Fame `f`** on every stop.
- **Guides:** every stop gets a real guide (rules in §6). Fewer stops with good guides beats many thin ones.

## 5. Suggested method (adapt freely, but log what you did)
1. **Plan coverage** in `register.md`: a grid of themes (§3) × zones (centro storico, Vatican–Prati, Trastevere–
   Monteverde, Testaccio–Ostiense–Garbatella, Esquilino–San Lorenzo–Pigneto, Nomentano–Salario–Parioli, north,
   east, south and EUR, west, coast, day trips). Aim ≥4 searches per theme, ≥3 in Italian; sweep named catalogues
   (heritage registers, diocesan lists, architecture guides) entry by entry where they exist.
2. **Register** every candidate: id, name, category, zone, lat/lon + quality (G Google / R source / ~ approx),
   status (open/closed/hours), interest and presence 1–5, sources. Mark CONFIRMED / PROBABLE / LEAD.
3. **Pins:** `places_search` for each kept stop (store `pid`), cross-check against the base map's streets; anything
   not exact gets `pin:'a'`. `q` = a real postal address.
4. **Build by zone in batches** (~30–50 stops): stops + guides + walks; run `check_city.py`; publish to the Lab; push;
   update `STATUS.md` and `LOG.md`. Then tours, day trips, plans and `f`.
5. **Context:** this will not fit in one chat. Keep `STATUS.md` current after every batch (what is done, what is next,
   open leads). A new chat continues with: "Continue the Rome web-search test: read konmap/tests/rome-ws/STATUS.md".

## 6. City file rules (engine concrete/0.3)
- `data.sights[]`: `id` (stable slug), `name`, `lat`, `lon`, `main` (true for major stops), `opt` (false), `blurb`
  (one line), `when` (hours/state, one line), `nv` (true if facts not re-checked in 2026), `q` (postal address),
  `days` (null or opening-day text), `k` (kind), `v` (list key, e.g. "A"; define lists in `cc.lists` as [key,label]),
  `ip` [interest, presence], `f` 1–5 (5 world-famous … 1 the rest), optional `pid`, `pin:'a'`.
- Kinds `k`: arch, under, land, museum, relic, scar, exec, plaque, cafe, library, church, shop.
- `guide{id:{t,l,p[],s}}`: `t` title, `l` label ("main stop"/"minor stop"), `p` paragraphs, `s` real sources (no file
  names). **First a very good short paragraph** (what you see, why stop), **then 2–3 more**: story, wider history,
  practical status, disputes/legends vs record. Main stops 3–4 paragraphs, minor ≥2 unless truly a plaque.
  Plain English, short translated quotes, flag the unverified. No guide made of review snippets.
- `routes[]` (area walks): `id, name, color, days, dset` (Sunday = 0), `when` (one practical line), `summary` (what you
  see, in order), `stops` (walking order; `id+` = optional add-on). Under ~8 km of line, legs under ~3 km.
- `tours[]`: `id, kind` ("theme"), `theme, era, name, color, tags[], intro, story[], how, stops[{id, note, tag}]`;
  ≥3 stops and a reason an area walk doesn't give; tag claims `legend`/`plausible` where needed.
- Day trips: `data.offmap[]` (`name, blurb, when, q`) with matching `offids[]` and a guide each.
- `plans[]`: `{id, name, short, note, routes[], flavours:[{id, name, note, routes[]}]}`, made by hand for comfortable
  walking by area and opening days; a stop at most once per taste set; walk ids unique across plans.
- Keep `cc`, `cfg`, `meta` as in the skeleton (update `meta.updated`).
