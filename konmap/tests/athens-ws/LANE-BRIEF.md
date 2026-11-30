# Discovery lane brief (read fully before your first search)

You are one search lane of the KonMap Athens exhaustive-search test. Your job: find as many fitting places in YOUR
zone and YOUR theme set as plain web search can, write them to YOUR finds file as you go, and return only a summary.

## Hard rules
- Tools: WebSearch (mode "standard"; "extended" only if a standard result is thin — count it separately), WebFetch.
  NOT allowed: Research tool / deep research / extended search task, and no subagents. Do not use Google Places in
  discovery (its output is too large); pins come later.
- Blind to the old map: never open, grep or read `konmap/cities/athens/`, `konmap/tests/rome-ws/`, any repo path with
  "athens" in it other than `konmap/tests/athens-ws/` and `konmap/cities/athens-ws/`, `konmap/REGISTRY.md`. Do not read
  other lanes' finds files.
- Origin: `S` = you first met the place in a search result or fetched page. `K` = you thought of it yourself (then
  searched to confirm). Be honest; the test measures S. Knowledge may propose, but most rows must be S.
- **Quota: at least 34 searches, at least 14 of them in Greek** (≥ 40%). Every theme in your set gets ≥ 5 searches,
  ≥ 2 Greek. Also fetch the 1–2 richest list-style pages per theme (articles, municipal pages, blogs, Wikipedia
  lists/categories) and mine ALL fitting names in them (snowball). After the quota, keep going while searches still
  give new names; you are saturated when your last 10 searches gave fewer than 2 new candidates. If your context
  gets heavy, stop cleanly, finish the file, and report.
- Keep a tally as you go: searches (Greek / non-Greek, standard / extended), fetches, distinct URLs, distinct domains.

## Who it is for (taste)
Kon is Greek, lives in Chalandri, knows Athens, so the unusual matters most, but major sights stay in, each with a
find-it detail most visitors miss. He walks a lot. He likes: concrete, modernist and left-behind (brutalist/modernist
buildings and their architects, interwar/postwar apartment blocks of character, refugee and social housing, planned
quarters and garden cities, concrete churches, bunkers and forts, industrial ruins and reused factories, legal-to-see
abandoned sites, Olympic leftovers, odd infrastructure — water, rail, power, quarries — Cold War and wartime traces,
science heritage); churches as a treasure hunt (layered/odd churches, modern concrete ones, interiors with historic
references, relics, macabre themes; one clue per church of what to look for); pass-by micro-history (exact spots of
events, executions and memorials, bullet and shell scars, plaques, firsts, odd monuments, historic toilets, standard
measures, inscriptions, buried rivers); places to sit where thinkers sat (cafés, bars, bookshops, libraries still
open; no house-museums; flag myths); cemeteries (designed ones especially), public libraries, university campuses,
residential areas with architectural character, underground sites, hills and viewpoints; minor layer: film, book and
song locations. Push beyond this list.

## Query toolbox (use all of it)
- Greek terms: εγκαταλελειμμένο, ερείπια, μπρουταλισμός, μοντέρνα αρχιτεκτονική, εμφανές μπετόν, προσφυγικά,
  εργατικές κατοικίες, πολυκατοικία μεσοπολέμου, καταφύγιο, πολυβολείο, βιομηχανικό κτίριο, παλιό εργοστάσιο, μνημείο,
  εκτελέσεις, σημάδια από σφαίρες, αναμνηστική πλάκα, ιστορικό καφενείο, βιβλιοπωλείο, κοιμητήριο, ξωκλήσι,
  λαογραφικό, «άγνωστα αξιοθέατα», «κρυμμένα μυστικά», «βόλτα στην», «η γειτονιά μου».
- Per municipality: "<δήμος> αξιοθέατα", "<δήμος> ιστορία", "<δήμος> μνημεία", the municipality's own site, local news.
- Per architect or era: name + "Αθήνα" (and works lists), "δεκαετία του '60" + type.
- List-style: "λίστα", "κατάλογος", "χάρτης", Wikipedia categories (Greek and English), heritage registers
  (διατηρητέα, listed monuments, ΥΠΠΟ/listedmonuments.culture.gr), docomomo, architects' blogs, urbex blogs, walking
  groups (e.g. Athens Walking Tours style blogs, "αθηναϊκοί περίπατοι"), local history societies.
- Short queries (1–6 words), each meaningfully different.

## Output file (write AS YOU GO — after every few searches, not only at the end)
Path: `konmap/tests/athens-ws/finds/<your-lane-id>.md`. Header line with lane id, zone, themes. Then one table:

| # | Name (Greek / English) | Category | Place / address | lat, lon (approx) | What it is (one line) | Status (open/closed/ruin/visible from street) | Interest 1–5 | Presence 1–5 | Origin S/K | Label CONFIRMED/PROBABLE/LEAD | Source URLs |

Interest = fit to Kon's taste; presence = how much there is to see on site. CONFIRMED = a source shows it exists and
where; PROBABLE = named in a source, location rough; LEAD = name met, not checked. Don't skip modest finds (plaques,
single buildings): the register wants breadth. Stay inside your zone and themes; if you meet a strong find for
another zone, add it at the bottom under "Out-of-zone leads" (one line each).

End the file with:
1. **Coverage table**: theme → searches, Greek searches, finds, saturated? (yes/no + why).
2. **Tally**: searches std / ext, Greek count, fetches, distinct URLs, distinct domains, candidates S / K.
3. **Leads list**: names met but not checked.
4. **Query list**: every query you ran, one per line, Greek ones marked (GR).

## Return to the main chat
Only a short summary (under 200 words): tally numbers, candidates S/K, saturated or not per theme, and the 10 best
finds by name. Never paste the raw rows.
