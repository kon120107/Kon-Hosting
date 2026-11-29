# Athens exhaustive-search test — brief

You are building a fresh Athens map for KonMap, the personal city-map app of Kon (Konstantinos). Athens already has a
map built from many Research-tool ("deep research") reports: about **280 stops**. **This test rebuilds it with ordinary
web search only, and the goal is to beat it: more places, found by searching, not by memory.** Work as if no Athens
map existed.

A first test (Rome, same rules but no search quota) leaned on the model's own knowledge: 21 searches for 76 stops.
That is not what we want here. **This test is about how far exhaustive searching goes.** Use the whole budget.

## 1. Rules of the test
- **Tools:** WebSearch (standard; extended mode allowed, logged separately), WebFetch, Google Places
  (`places_search`), your knowledge, and **subagents** (the Agent tool) for search lanes. Not allowed: the Research
  tool / deep research / extended search task.
- **Blind to the old Athens map.** Do not open, search or read: `konmap/cities/athens/` (any file),
  `konmap/tests/rome-ws/` (its example file holds Athens stops), any repo path with "athens" in it except
  `konmap/cities/athens-ws/` and `konmap/tests/athens-ws/`, `konmap/REGISTRY.md`, KonMap project docs, the Research
  Shelf, past chats about Athens, the KonMap and KonMap Lab artifacts' Athens pages. Your general knowledge is fine.
- **Mark the origin of every candidate:** `S` = first met in a search result or fetched page, `K` = from your own
  knowledge (then searched to confirm). The test measures S. Knowledge may propose, but **every cell needs S finds**.
- **Count everything** in `LOG.md`, per lane: searches, fetches, Places queries, distinct URLs and domains, candidates (S/K).

## 2. Setup
1. Attach the GitHub repo `kon120107/Kon-Hosting` with push access; clone branch `konmap-lab-areas`; make your
   own branch `athens-ws-test` from it. Push there, never to `main`.
2. Your files: `konmap/cities/athens-ws/city.json` (skeleton: map settings filled, data empty) and
   `konmap/tests/athens-ws/` (this brief, `LOG.md`, `STATUS.md`, and what you create: `register.md`, `finds/`).
   `konmap/cities/athens-ws/base.json` is the base map (OSM streets for central Athens and Piraeus, main roads and
   rail across Attica): use it, don't edit it.
3. Shape of the city file: `konmap/tests/athens-ws/example-city.json` (Turin stops). Field rules: §7.
4. Check with `python3 konmap/tools/check_city.py athens-ws`.
5. Publish to the **KonMap Lab** artifact (slug `c466c4e7-a3af-45a2-81e9-59b6ca27285e`), city "Athens (exhaustive
   search test)": `list_files` first, then `publish_files`, mode patch, only `cities/athens-ws/city.json`.

## 3. Who it is for (taste)
Kon is Greek and lives in Chalandri, in the northern suburbs; he knows Athens, so the unusual matters most, but the
**major sights stay in**, each with a find-it detail most visitors miss. He walks a lot and treats walking through areas
as sightseeing. He likes:
- **Concrete, modernist and left behind:** brutalist and modernist buildings and their architects, interwar and postwar
  apartment blocks of character, refugee and social housing, planned quarters and garden cities, concrete churches,
  bunkers and forts, industrial ruins and reused factories, legal-to-see abandoned sites, Olympic leftovers, odd
  infrastructure (water, rail, power, quarries), Cold War and wartime traces, science heritage.
- **Churches as a treasure hunt:** layered and odd churches, modern concrete ones, interiors with historic references,
  relics or macabre themes; one clue per church of what to look for.
- **Pass-by micro-history:** exact spots of events, executions and memorials, bullet and shell scars, plaques, firsts,
  odd monuments, historic toilets, standard measures, inscriptions, buried rivers.
- **Places to sit where thinkers sat** (cafés, bars, bookshops, libraries still open; no house-museums; flag myths).
- **Standing interests:** cemeteries (designed ones especially), public libraries, university campuses, residential
  areas with architectural character, underground sites, hills and viewpoints.
- **Minor layer:** film, book and song locations.
Push beyond this list.

## 4. Targets
- **Register ≥ 500 candidates**, most of them `S`.
- **Map ≥ 320 stops** with checked pins and real guides; every stop on exactly one area walk; 10–20 tours;
  10–20 day trips across Attica; plans "3–5 days" and "1 day" with tastes Classic / Uncommon / To see / Story; fame `f`.
- **Search floor: ≥ 600 searches in discovery** (all lanes together), ≥ 40% in Greek. Stop a cell earlier only when it
  is saturated (§5.3) and say so in the coverage table.

## 5. How to be exhaustive
### 5.1 The grid
Zones (one row each): historic centre · inner ring (Exarchia, Kypseli, Pangrati, Petralona, Kolonos…) · Piraeus and the
port · west (Peristeri, Egaleo, Nikaia, Keratsini–Drapetsona, Perama) · south coast (Kallithea, Faliro, Elliniko,
Glyfada, Vouliagmeni, Varkiza) · east and Hymettus (Zografou, Kaisariani, Vyronas, Ilioupoli, Agia Paraskevi, Cholargos,
Papagou) · north (Chalandri, Psychiko, Filothei, Marousi, Kifisia, Nea Ionia, Galatsi, Nea Filadelfeia) · mountains
(Parnitha, Penteli, Hymettus, Aigaleo) · Attica day trips (Elefsina, Megara, Lavrio, Sounion, Marathon, Mesogeia, Rafina,
and further).
Themes (one column each): majors with find-it details · modernist/concrete/architects · housing and planned quarters ·
industry and infrastructure · war, Cold War and the abandoned · pass-by micro-history · churches and religious buildings
of all faiths · cemeteries · thinkers' places, libraries, campuses · film/book/song lore.
That is ~90 cells. **Every cell gets ≥ 5 searches, ≥ 2 in Greek**, plus the extra rounds below.

### 5.2 Lanes (subagents)
Search output is large (5–8k tokens per search), so the main chat must not do the searching. **Run discovery in
subagent lanes**: one lane per zone (or zone half), each covering all themes for its zone. Run lanes in parallel where
you can. Each lane:
- writes its finds to `konmap/tests/athens-ws/finds/<zone>.md` **as it goes** (one row per candidate: name (Greek +
  English), category, place/address, approx lat/lon, what it is in one line, status, interest 1–5, presence 1–5,
  origin S/K, label CONFIRMED / PROBABLE / LEAD, source URLs);
- ends its file with a coverage table (cell → searches, Greek searches, finds) and a **leads list** (names met but not
  checked);
- returns to the main chat **only a summary** (counts and the 10 best finds), never the raw rows.
Give each lane the taste (§3), the origin rule, the query toolbox (§5.4) and its quota.

### 5.3 Rounds
1. **Sweep:** every cell to its quota.
2. **Snowball:** every page that lists places (articles, blogs, theses, municipal pages, Wikipedia lists and
   categories) is mined for *all* names in it, each added as a LEAD; then every LEAD gets its own search.
3. **Catalogue sweeps:** find the catalogues for each theme (heritage and listed-building registers, the architects'
   chamber register of modern buildings, municipal history pages, church and cemetery lists, Greek Wikipedia
   categories, walking-group and urbex blogs) and go through them entry by entry.
4. **Repeat** rounds 2–3 until a zone is **saturated**: the last 15 searches in it gave fewer than 2 new candidates.
   Only then is a zone done. Note it in the coverage table.

### 5.4 Query toolbox (use all of it)
- Greek terms: εγκαταλελειμμένο, ερείπια, μπρουταλισμός, μοντέρνα αρχιτεκτονική, εμφανές μπετόν, προσφυγικά,
  εργατικές κατοικίες, πολυκατοικία μεσοπολέμου, καταφύγιο, πολυβολείο, βιομηχανικό κτίριο, παλιό εργοστάσιο,
  μνημείο, εκτελέσεις, σημάδια από σφαίρες, αναμνηστική πλάκα, ιστορικό καφενείο, βιβλιοπωλείο, κοιμητήριο, ξωκλήσι,
  λαογραφικό, «άγνωστα αξιοθέατα», «κρυμμένα μυστικά», «βόλτα στην», «η γειτονιά μου».
- Per municipality: "<municipality> αξιοθέατα", "<municipality> ιστορία", "<municipality> μνημεία", the
  municipality's own site, local news sites.
- Per architect or era: name + "Αθήνα" (and the works list), "δεκαετία του '60" + type.
- Per type, list-style: "λίστα", "κατάλογος", "χάρτης", Wikipedia categories (Greek and English).
- Google Places as a discovery sweep, not only for pins: per zone, queries like "μνημείο", "εκκλησία", "κοιμητήριο",
  "ερείπια", "παλιό εργοστάσιο", "βιβλιοθήκη"; keep only what fits the taste.
- Fetch the 1–2 richest pages of each cell instead of relying on snippets.

## 6. After discovery
1. **Merge** all `finds/*.md` into `register.md`: deduplicate, decide keep (core / extra / day trip / drop), keep origin
   and sources. Report totals (S vs K).
2. **Pins:** in subagent lanes too (Places output is huge: reviews). Each lane returns only id, place name, lat, lon,
   address, pid, open/closed status, one line of 2026 news if any. Not exact → `pin:'a'`.
3. **Build by zone in batches** (stops + guides + walks), `check_city.py`, publish to the Lab, push, update STATUS.
   Guides may also be written in lanes, from the register rows, and returned as JSON files.
4. Tours, day trips, plans, `f`. Final coverage table and totals in `LOG.md`.
5. **Context:** this spans several chats. Keep `STATUS.md` current; a new chat continues with
   "Continue the Athens exhaustive-search test: read konmap/tests/athens-ws/STATUS.md".

## 7. City file rules (engine concrete/0.3)
- `data.sights[]`: `id` (stable slug), `name`, `lat`, `lon`, `main`, `opt` (false), `blurb` (one line), `when`
  (hours/state, one line), `nv` (facts not re-checked in 2026), `q` (postal address), `days` (null or text), `k`,
  `v` (list key; lists in `cc.lists` as [key,label]), `ip` [interest, presence], `f` 1–5, optional `pid`, `pin:'a'`.
- Kinds `k`: arch, under, land, museum, relic, scar, exec, plaque, cafe, library, church, shop.
- `guide{id:{t,l,p[],s}}`: a very good short first paragraph (what you see, why stop), then 2–3 more (story, wider
  history, practical status, disputes). Main stops 3–4 paragraphs, minor ≥ 2 unless a plaque. Plain English; flag the
  unverified; `s` = real sources. No guides made of review snippets.
- `routes[]`: `id, name, color, days, dset` (Sunday = 0), `when`, `summary`, `stops` (walking order; `id+` optional).
  Under ~8 km of line, legs under ~3 km (car days for Attica say so in the name).
- `tours[]`: `id, kind` ("theme"), `theme, era, name, color, tags[], intro, story[], how, stops[{id, note, tag}]`.
- Day trips: `data.offmap[]` (`name, blurb, when, q`) + matching `offids[]` + a guide each.
- `plans[]`: `{id, name, short, note, routes[], flavours:[{id, name, note, routes[]}]}`, by hand, by area and opening
  days; a stop at most once per taste set.
