# Registry

## Live artifacts — the ONLY ones Claude edits

| Artifact | Slug | Holds |
|---|---|---|
| KonMap | `4a7c9607-30c8-4227-9c02-8a2602db3250` | launcher, all engines, all migrated cities |
| KonMap Lab | not created yet | experiments; created on the first one |

Republish from this folder with `publish_files` (patch mode: send only the files that changed).

## Cities

| City | Engine | Status |
|---|---|---|
| Turin | concrete/0.3 | migrated 29 Oct 2026 (from Turin 2.2 + tours from 2.0A) |
| Plovdiv | concrete/0.3 | built from the research register 29 Oct 2026 (72 stops, 10 walks, 7 tours, 5 Study readings); OSM street map 25 Nov 2026; 78 stops and 11 walks since 26 Nov 2026; every pin re-checked 26 Nov 2026 (OSM + Google place ids) |
| Vatra Dornei | concrete/0.3 | built 30 Oct 2026 (34 stops); OSM street map 6 Nov 2026 |
| Cluj-Napoca | concrete/0.3 | short-stay map 5 Nov 2026: 24 stops, 1 half-afternoon walk, Study with 2 readings; OSM street map (2013 named-street extract, madeincluj/street-names), no river |
| Rome | concrete/0.3 | built from claude/rome/rome-sites.md 6 Nov 2026: 134 stops, 14 walks, 14 tours (church day as tours), 6 day trips, Study; OSM street map 7 Nov 2026 (all streets in the centre; main roads, rail, Tevere and Aniene citywide) |
| Athens | concrete/0.3 | built from claude/athens/athens-sites.md 11 Nov 2026: 176 stops, 14 walks, 8 tours, 4 day trips, Study (5 readings + manual pass); OSM street map 12 Nov 2026 |
| Copenhagen, Paris | — | legacy single-page artifacts; migrate one by one |

## Legacy artifacts (read-only, to be deleted when Kon says)

Turin Concrete Map 1.0, 1.0A, 2.0, 2.0A, 2.1, 2.2 · Copenhagen 1.1, 1.2 · Paris 4.1 · Rome 1.0 · Athens 1.0 (replaced by cities/athens) ·
Plovdiv 1.0 (replaced by cities/plovdiv) · Apps (HTML holder prototype). Old GitHub Pages folders `turin-concrete-map/`, `paris-concrete-map/`.

## Change log

- 2026-10-29 — Restructure: engine `concrete/0.3` (from Turin 2.2's engine 0.2, now loads cities from data,
  adds the tours module from Turin 2.0A). Turin moved to `cities/turin/`. KonMap artifact created.
- 2026-10-29 — concrete/0.3 fixed in place: development notes removed from the panel (version line, engine note,
  technical notes under the Show slider, metro and walk maker); tours are no longer a Routes switch (By area / era /
  theme) but a collapsed "Tours by topic" box at the bottom of Routes, era tours grouped as "Periods of history";
  tour sort/filter box dropped; missing tours CSS (chips, notes, story box, day-trip box) restored; deck title for
  tours fixed. tools/: build_city, parse_report, build_base, clip_land, add_streets, migrate_page moved in from the
  old template kit, writing the new city file directly.
- 2026-10-29 — Turin routes restored: the 13 district walks from Turin 2.0A (every city stop on one walk, only
  Casa Martini off-route) had been left behind — 2.1/2.2 were built on 2.0, and the migration copied only tours
  from 2.0A. city.json `routes` now = 2.0A's. Nothing else differed between 2.0A and Turin. Launcher opens the
  default city (`cities/index.json` "default": turin); "Cities" button in the panel goes to `#all`.
- 2026-10-29 — Turin station guides rewritten (all 161): one strong opening paragraph, then up to 2–3 more only
  where there is something to say; sources line now names real sources instead of report file names. Written
  from the Turin reports only. tools/build_city.py now keeps written guide entries and marks generated ones
  `draft` (Kon's guide-text rule is in its docstring).
- 2026-10-29 — Turin guides rewritten again to Paris depth: main stops 3–4 paragraphs (what you see, story,
  context, practical), minor stops 1–3. Adds historical context beyond the reports (general history, flagged
  where uncertain); fixes Teatro Regio façade (Benedetto Alfieri, not Juvarra).
- 2026-10-29 — Plovdiv added (concrete/0.3), built from claude/plovdiv-sites.md rather than migrating legacy 1.0: 72 stops (A concrete/socialist, B pass-by, C thinkers), 7 day trips, 10 area walks, 7 tours, Study (intro, socialist Plovdiv, violence and memory, thinkers, passes), station guides written by hand from the reports. Base drawn from Natural Earth (the old 1.0 base lacked the Maritsa). Register rows with no coordinates are not mapped yet (see project 00-status).
- 2026-10-30 — concrete/0.3 fixed in place: "What to show" has one cutoff. Each kind keeps its top N by score; the Show
  slider sets every kind's N ("score X+"), the per-kind sliders under it ("By kind", with All/None) fine-tune it
  ("Custom mix"); total shown = sum of the kind sliders + starred. Available in Sites and Custom. Replaces Custom's
  kind checkboxes and the Custom-only per-kind toggle (old saved plans are read in). The hidden filter no longer
  applies in Curated. Custom walks drawn like planned routes: the city's route colours, solid, haloed when picked.
- 2026-11-05 — Vatra Dornei files copied into Git from the live artifact (they were only published). Cluj-Napoca added
  (cities/cluj): 15-stop half-afternoon loop + 9 stops off it (Mănăștur, Makovecz church, Gheorgheni, two markets,
  the €50k automatic toilet); guides hand-written from the Oct 2026 research report; base without the river.
- 2026-11-07 — Standalone shareable Rome page: `/rome/index.html` (repo root, `make_standalone.py rome rome/index.html`; Routes first, as KonMap). Rebuild it after Rome changes.
- 2026-11-07 — Rome street map: OSM via Overpass (Kon downloaded on phone from overpass.private.coffee; overpass-api.de returns 406 to phone browsers; raw/rome-osm.json). Centre box 41.86–41.93 N, 12.44–12.53 E has every street; box 41.77–42.03 N, 12.38–12.65 E has tertiary and up, rail, rivers. OSM Tevere and Aniene replace Natural Earth inside that box.
- 2026-11-06 — Vatra Dornei street map: OSM via Overpass (Kon downloaded on phone; raw/vatra-dornei-osm.json), add_streets.py + OSM town rivers (Bistrița, Dorna…) replacing Natural Earth inside the town box.
- 2026-11-05 — Cluj street map: OSM named streets from GitHub `madeincluj/street-names` (2013, ODbL; 830 streets).
  shared/glyphs.json gains a trimmed 256-511 range (ă ș ț ş ţ ő ű ł) for all three fonts, so Romanian and Hungarian
  street names render; Turin checked unchanged.
- 2026-11-05 — Launcher opens the last city opened on this device (localStorage `konmap.last`), else the city list;
  cities/index.json "default" no longer used. concrete/0.3 popup: links (Maps, Transit, Citymapper, Photos) first, then
  Star/Fade, then Read the guide; the 'Walk route X from here' button is gone (walks start from the route card). Guide
  and event panels: links before Star/Fade too.
- 2026-11-06 — concrete/0.3 gains a 'church' kind (cross glyph, indigo, filterable), fixed in place; Turin, Plovdiv
  checked unchanged. Rome added (cities/rome), replacing the legacy single-page Rome: 134 stops (59 religious by era,
  27 concrete, 26 pass-by, 16 lore, 6 thinkers), 14 area walks, 14 tours incl. the modern church day (main), a second
  modern day and the all-eras day; Study with 6 readings + the research reports. Base from Natural Earth + OSM coast.
- 2026-11-06 — Standalone shareable Vatra Dornei page: `/vatra-dornei/index.html` (repo root, built by tools/make_standalone.py from KonMap; artifact "Vatra Dornei · KonMap", slug 46c5987a-8fc2-43a4-b46f-5ce7e1623cdc). Rebuild it after Vatra Dornei changes. Engine concrete/0.3 synced from the live artifact (popup/legend changes were only published).
- 2026-11-06 — Spanish standalone Vatra Dornei: `/vatra-dornei-es/index.html` (artifact "Vatra Dornei · KonMap (español)", slug df995817-ce30-410c-9254-824d9ea28804). Text in cities/vatra-dornei/es/, interface strings in tools/i18n/es.py; `make_standalone.py vatra-dornei <out> es`. Standalone pages now inline Leaflet (shared/vendor). Both Vatra Dornei pages are built with --sites-first (Sites tab left and open on load; Vatra Dornei only, not KonMap).
- 2026-11-06 — Vatra Dornei classics from the research "Basic and classic sights" (16 stops, list D, routes 9–12, 12 Apostoli optional on route 7) in English and Spanish; base map land extended to 25.95 E / 47.92 N for the monasteries and Rarău. Engine concrete/0.3: new home-pin module (`cc.home` = [{lat,lon,name,note}], house icon, not a site); Vatra Dornei uses it for the hostel. Standalone pages rebuilt.
- 2026-11-11 — Athens added (cities/athens), replacing legacy Athens 1.0: built from the research register (master + D1, D2, D3, R1, K1 + manual pass): 176 stops (classics with find-it details, church hunt by era, concrete/Cold War, pass-by, thinkers and science), 14 area walks (2 by car), 8 tours (church hunt, Occupation, junta, water, science, mountains/Cold War, modernists, classics), 4 day trips; guides hand-written for every stop; Study: intro, concrete, marks, churches, tickets + manual pass. Base from Natural Earth + OSM coast (thin: no rivers inside the box). curation.json generated from claude-side scripts (sites carry name/blurb/when overrides, no report blocks).
- 2026-11-12 — Athens street map: OSM from a BBBike PBF extract (Kon downloaded; Overpass busy/406). Every street in 23.60–23.82 E, 37.92–38.035 N (centre + Piraeus); tertiary and up, rail across Attica; non-buried rivers and streams (the covered Ilisos/Kifisos stretches are left out). tools/pbf_to_streets.py added. shared/glyphs.json gains the Greek range 768-1023 (GoNotoKurrent via npm smp-noto-glyphs, same glyphs for all three stacks) so Greek street names render.
- 2026-11-16 — Git synced from the live KonMap artifact (version 1794661655-0d15): Athens city.json, base.json, reports.json — 283 stops, 33 routes, 10 tours (updated 14 Nov 2026).
- 2026-11-22 — Git synced from the live KonMap artifact (version 1795379250-b22e): Rome city.json, base.json (citywide OSM streets), reports.json and engine concrete/0.3 (dashed ring for approximate pins) — Rome rounds 2–3, guides G1–G4, centre walk regroup, pins. Standalone `/rome/index.html` rebuilt.
- 2026-11-24 — concrete/0.3 fixed in place (all cities checked at phone width, no errors): (1) Plovdiv's shared-page changes moved into the engine: "Guides" button replaces Fit (Study readings + tours), and tapping a route line or a place card's route row opens that route in Routes › By area. (2) Visit-length plans: a city may carry top-level `plans` = [{id, name, short, note, routes, flavours:[{id, name, note, routes}]}]; the By area button then shows the plan ("3–5 days ↻") and cycles plans → All walks on repeat taps; a "Taste" row picks one hand-made walk set per plan; places on no walk of the chosen set are hidden in By area. Cities without plans unchanged. (3) Ranking: Show slider counts places (Top 5 … Everything) instead of a score cutoff; "Rank by" = Famous / To see / Story, combinable; decimal scores with tie-breaks (main, tours, nv). Optional per-place `f` (fame 1–5); Famous hidden where a city has none. Rome: `f` for all 483 places; plans 3–5 days (10 walks) and 1 day (2) in Classic, Uncommon, To see, Story. Standalone Rome and both Vatra Dornei pages rebuilt (es strings in tools/i18n/es.py). Plovdiv shared artifact (e424f7ff…) not yet republished.
- 2026-11-25 — Plovdiv street map: OSM from Geofabrik's Bulgaria extract, cut to 24.60–24.86 E, 42.09–42.19 N by the
  `OSM extract` GitHub workflow (the sandbox cannot reach OSM servers; raw/plovdiv.osm.pbf). Every street in
  24.66–24.82 E, 42.11–42.18 N, tertiary and up beyond; rail. Street names in Cyrillic, as on the signs:
  shared/glyphs.json gains 1024-1279 trimmed to the basic Cyrillic alphabet (U+0400–045F, GoNotoKurrent via npm
  smp-noto-glyphs). tools/pbf_to_streets.py takes its inputs as arguments. concrete/0.3: `window.konmapBack()` closes
  the top layer (guides menu, help, guide or reading, place card) for the Android app's back gesture.
- 2026-11-26 — Plovdiv: friends' tip list checked (Alyosha and the rowing canal were already on). Added list D "Main sights and locals' tips" with 6 stops, pins from the OSM extract: Old Town (area, approximate pin), Regional Ethnographic Museum, Bishop's Basilica, City Art Gallery (Saborna 14A hall), Kapana, FREA second-hand (minor); multi-paragraph guides; walk 11 "Kapana and the Old Town: the classic visit". concrete/0.3 fixed in place: new kind 'shop' (bag glyph, brown). Still missing classics: Ancient Theatre, Roman Stadium, Dzhumaya Mosque, Nebet Tepe. Plovdiv shared artifact (e424f7ff…) not republished (republished 26 Nov 2026 with the pin check).
- 2026-11-26 — Plovdiv pin and link check (Kon: links opened random places, e.g. the bus station link opened the food
  university). Cause: Google Maps links were text searches on transliterated names, and several pins were wrong. Every
  stop re-checked against the OSM extract (raw/plovdiv.osm.pbf: names, addresses, building outlines, street corners)
  and Google Places; 22 pins moved 40 m or more (rail strip 4.6 km: it is in Hristo Smirnenski by the aqueduct; library
  760 m; Starinnoto 630 m, Mitropolit Panaret 1; children's railway 530 m, Pioner station; Vazov's gazebo 430 m; Gagarin
  wall 360 m, NE of the Tsar Boris III × Bulgaria roundabout; Orta Mezar 240 m; Big Giant, House of Science, Kino Kosmos,
  Design Organisation 160–200 m). 42 stops and 6 day trips carry a Google place id (`pid`); 16 stay flagged
  approximate (`pin:'a'`). Walks 1, 3, 5, 6, 7, 10 re-ordered for the moved stops (rail strip to walk 1, Vazov's gazebo
  to walk 3, Starinnoto to walk 5; walk 7 renamed). Copy-address strings (`q`) made real addresses.
  concrete/0.3 fixed in place: Google Maps links use `query_place_id` when a place has `pid`; Transit adds
  `destination_place_id`; a city with `cfg.mapsLink:'pin'` (Plovdiv) links places without a pid to the pin's
  coordinates instead of a text search. Other cities unchanged (no pid, no mapsLink). Register:
  project doc claude/plovdiv/plovdiv-pin-check-2026-11-26.md.
- 2026-12-02 — concrete/0.3 fixed in place: the map reopens where you left it (centre + zoom, per city, kept on the device) instead of the whole-city view; the "you are here" dot is brought back on opening if it was on and location is already allowed (no jump: tap Locate to centre); the dot shows a facing cone from the phone's compass that narrows when the compass is steady and widens when it is unsure (iOS gives an accuracy value, Android does not, so jitter stands in). Engine-only: reaches the app from `main` without a new APK.
- 2026-12-02 — concrete/0.3 fixed in place: field notes. Every place's guide has a "My note" box (free text plus four quick flags: Pin is wrong, Nothing to see, Better than expected, Closed / changed). New "＋ Pin" map button drops a pin at your location (or the map centre) with a note and an optional photo; pins show as purple diamonds, tap to read, edit or delete. Help (?) › "My notes and pins" copies or shares everything as text (photos too where the phone's share sheet allows). Kept on the device only (notes in localStorage, photos in IndexedDB); not yet part of the marks transfer code.
- 2026-12-02 — concrete/0.3 fixed in place: guide text supports links and depth. In any guide paragraph `[[place-id|words]]`, `[[route:ID|words]]`, `[[tour:ID|words]]` become taps that open that place's guide (with a Back button), walk or tour; `[words](https://…)` is an outside link. A guide may carry `x` (more paragraphs, behind "Read more") and `u` (outside links shown as buttons). Format in README "Guide text". Dummies only: Plovdiv Bratska Mogila (x, u, link) and Trakiya estate (links, u); the rest of the guides are untouched.
- 2026-12-02 — concrete/0.3: the Areas heat map moved from KonMap Lab into the main engine (no Lab flag). A city with `cfg.areasFile` in `city.json` gets an Areas tab; the lens buttons, legend and colours come from that file's `lenses` list. Athens carries `cities/athens/areas.json` (47 areas, 6 lenses). Cities without the file (Rome etc.) are unchanged and get no tab. Format in README "Areas file".
- 2026-12-02 — Rome (merged test) `cities/rome-merged`: maps 1 (`rome`) and 2 (`rome-ws`) in one city, built by `tools/merge_rome.py`. 51 shared places become one place (map 1's record + `alt` = map 2's name/pin and `guide[id].g2` = map 2's guide); 25 places only in map 2 added (`w-` ids); 432 only in map 1. Engine (concrete/0.3, in place): pins carry a small 1 or 2 where the place is in one map only (none when both; switch in Help); where the two pins are >12 m apart both show, joined by a dashed line, and act as one place; names and guides are stacked 1 then 2. Map 2's walks are the plan "Map 2 walks"; its tours are in Curated as "2 · …". `rome` itself is unchanged. Marks on the test city are stored apart (slug `rome-merged`).
- 2026-12-02 — Rome (merged test) revised: marks are now none = only Research 1, `2` = both, `2!` = only Research 2 (a split pair's ends are `1` and `2`); Piazza Brin kept as two separate places so the two coordinates can be compared on site; "Research 1 | Research 2" switch under the tabs swaps walks (plans) and tours (`set:'2'` on a plan or tour). Counts: shared 50, only 1: 433, only 2: 26, total 509 (18 shared pairs split by a line).
- 2026-12-02 — concrete/0.3 fixed in place (a trial, Kon's call to keep): fewer map buttons. "Hide panel"/"Show panel" removed; the panel can only be minimized (phone: "Minimize" or drag the handle; tap the strip to bring it back; wide screens always show it). "＋ Pin" removed; long-press Locate (about half a second) opens the pin note directly. Top row is now Guides, Locate, Cities, ?.
- 2026-12-02 — concrete/0.3 fixed in place: "?" explanation buttons. `{?term|meaning}` in any guide/area text, and `info` / `levelsInfo` / `prices` / `pricesInfo` in areas.json (lens, category, level, area, area prices). Format in README "Explanations". Dummies only: Plovdiv Bratska Mogila ("Ninth of September") and the Athens "Watch yourself" lens.
- 2026-12-02 — Rome (merged test) pin marks revised: the letter comes from `cc.srcMark` (Rome: `M`; default `2`). No mark = only Research 1; `M` = in both (both ends of a split pair too; the Research 2 end is lighter); `M!` = only Research 2. No `1` any more. Split pairs are now drawn with a halo, a wider dashed line and a ring on each end so they show even when the pins nearly overlap. Names/guides tagged Research 1 / Research 2.
- 2026-12-02 — Rome (merged test): the dashed rings on split pairs removed (they resized late while zooming); the halo and dashed line stay.
- 2026-12-02 — Rome Areas: cities/rome/areas.json (57 areas; lenses walk, buildings, street life, cost, views, watch yourself; method claude/rome/rome-areas.md), on Rome and Rome (merged test). concrete/0.3: pop-up dialogs (bottom sheet on phones) for the area card and every ? note, closed by ×, tap outside, Escape, browser back or the app's back; lenses can carry `spots` (dots + list, e.g. viewpoints, markets). make_standalone carries areasFile.
- 2026-12-02 — Rome (merged test): the Research 1 | Research 2 row is gone. With two researches the Routes tab reads "Routes 1" / "Routes 2"; tapping it again while on Routes cycles between them (from another tab it just opens Routes). Cities with one research are unchanged.
- 2026-12-02 — concrete/0.3: My places. The long-press Locate sheet has a switch: "Note for the map" (purple diamond, for corrections) or "My place" (name, one of five icons, optional note/photo): a larger pink teardrop pin with its name beside it, always shown above every other pin and in every mode, kept on the device. "Delete notes and pins" leaves places alone; Help › My notes and pins lists them (tap to go there). Places are not part of any city file and do not leave the phone.
- 2026-12-02 — My places: the name is no longer shown permanently beside the pin; it shows when you tap the pin (or hover with a mouse).
- 2026-12-02 — concrete/0.3: "Cemeteries, toilets, supermarkets" button at the bottom of What to show (Sites only), for a city with `cfg.basicsFile`. When on, Sites shows only those (map and list): hand-picked places with guides (or `ref` to an existing place, whose own card opens), every other public toilet and supermarket from OSM as small dots (nearest listed when Near a point is set), and info notes (which supermarkets locals use; how Rome's toilets work). Nothing joins the city's places, walks, ranking or marks; off = Sites as before; other cities unchanged. Rome and Rome (merged test) carry cities/rome/basics.json: 25 places (8 cemeteries, 11 toilets incl. the Roman latrines of Caesar's Forum, Via Garibaldi and Ostia, 6 food places), 173 toilet and 758 supermarket/market dots (OSM Lazio extract, Dec 2023). make_standalone carries basicsFile; /rome/index.html rebuilt.
- 2026-12-02 — Basics view revised: supermarket dots only from zoom 15 (or with Near a point), switch "Supermarket dots (when zoomed in)" under the button (on by default, kept per city); dots smaller and sized by zoom; cemeteries listed walk-in first (Non-Catholic, Verano, War, French main; Capuchin Crypt last, not main).
- 2026-12-03 — Rome Areas: +37 outer areas (94 total): whole city to the GRA plus Ostia, Acilia, Casal Palocco and Fiumicino. New Buildings category 'new' (recent new towns & campuses); new dots: Ostia, Capo Passero and Primavalle markets, Pontile di Ostia viewpoint. Outer polygons are clipped to the existing ones, so borders don't overlap. Method in claude/rome/rome-areas.md.
- 2026-12-03 — Rome Areas made continuous (101 areas): 7 gap-fillers (Africano, Villa Ada & Salario, Camilluccia, Casal Bruciato, Collatino, Via dell'Omo industrial, Ostia Nord) and every area outside the 18 centre ones grown into nearby built-up land (street-density mask, max 1.2 km) on a 90 m grid, smoothed, no overlaps; parks, reserves, river and countryside left blank on purpose. Torrevecchia no longer covers Primavalle. Script tools/areas_tessellate.py (one-off; paths inside are from that session).
- 2026-12-03 — Rome Areas refined (103 areas): growth now treats motorways, railways, primary roads and the river as barriers (borders tend to follow them); Porta di Roma, Serpentara and Ostia Antica outlines corrected; Morena split from Romanina and Montespaccato from Casalotti (so 'careful at night' covers only the named spots; Casalotti and Torrevecchia lowered to 1); coastal Ostia areas reach the beach; texts fixed where landmarks fell in a neighbouring area (Hilton, Sette Bassi, Pozzo Pantaleo); Spinaceto, Trullo, Gianicolo texts cover the streets they grew into.
- 2026-12-03 — concrete/0.3 fixed in place: Collections. In Sites, a "Collections" box under "What to show": one button per tour (grouped by topic), per walk (folded under Walks) and per hand-made set (optional city.json top-level `sets` = [{id, name, theme, color, note, ids}]). Pick any number; while one or more are on, Sites shows only the union of their places (no order, no ranking cutoff; search, Near a point and hidden/faded marks still apply), and the map fits to them. Clear = Sites as before. Kept per city on the device. All cities checked, no errors (asked for Rome: bodies, skeletons, executioners etc. come from its tours).
- 2026-12-06 — concrete/0.3 fixed in place: (1) switching modes (Routes/Sites/Areas…) and reopening no longer fly to the whole-city view, which had undone the 2 Dec position memory on every start; the map moves only when something is focused (a route, a walk, events). View also saved when the app is hidden/closed. (2) Sliders: only the knob can be grabbed (bigger knob); a touch on the track scrolls instead of jumping. (3) "Fewer pins when zoomed out" (on by default, kept per city; checkbox in Sites and in Custom): below zoom 16 a pin is drawn only if no more important pin (score; starred and current-walk pins always kept) is within 20–44 px, and only pins in or near the view are drawn; a note says how many are hidden. Tested on Turin at phone width. Standalone Rome and both Vatra Dornei pages rebuilt. Engine-only: no new APK.
