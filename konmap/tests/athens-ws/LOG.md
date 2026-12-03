# Athens exhaustive-search test — log

Kon fills in the usage lines; the chats fill in the rest. One row per chat session.

| Chat / lane | Date, start–end | Searches (std / ext) | of which Greek | Fetches | Places queries | Distinct URLs / domains | Candidates S / K | Stops added | Usage used (Kon) |
|---|---|---|---|---|---|---|---|---|---|
| 1 / wave 1 (18 lanes) | 2026-11-30, 08:30– | 200 / 0 (+~50 refused by the per-turn cap) | 136 (68%) | ~283 ok / ~330 tried | 0 | ~450 URLs / ~250 domains (lane sums, not deduped) | 819 S / 3 K (raw, before dedup) | 0 | |
| 1 / wave 2 (12 lanes, Sonnet) | 2026-11-30, 10:56– | 180 / 0 | 140 (78%) | ~290 ok | 0 | ~300 URLs / ~150 domains (lane sums) | 599 S / 1 K (raw) | 0 | |
| 1 / wave 3 (12 lanes, Sonnet) | 2026-11-30, 11:03– | 179 / 0 | 131 (73%) | ~260 ok | 0 | lane sums | 312 S / 5 K (raw, many are upgrades of leads) | 0 | |
| 2 / wave 4 (3 lanes, Sonnet) | 2026-12-03, 14:12– | 44 / 0 | 34 (77%) | ~59 ok | 0 | lane sums | 56 S / 0 K | 0 | |

## Totals
- Searches (Greek %): **603 (441 Greek, 73%) — discovery closed after wave 4** · Fetches: ~570 ok · Places: 0 · URLs/domains: lane sums only, dedup at merge
- Register: kept 1,125 (S 1,120 / K 5) of which core 352 → 347 stops after dedup; daytrip 22 · raw finds 1,787 S / 8 K / 1,795 rows → ~1,540 clusters by merge_finds.py (before manual dedup) · **Stops: 347** (121 main; 142 approximate pins, 212 with place id) · Walks: 38 (4 car days) · Tours: 14 · Day trips: 22 · Plans: 2 (3–5 days, 1 day; tastes Classic / Uncommon / To see / Story)

## Coverage (theme × zone, filled at the end)
Stops per zone: centre 99, east 34, inner 50, mountains 20, north 41, piraeus 38, south 36, west 29.
- Plenty: centre (all themes), occupation/resistance, industry along Piraeus St and Piraeus, refugee housing, modernist
  buildings by architect (once lanes fetched list articles: lifo, archetype, bonflaneur), churches, cemeteries.
- Thin: Cold War (almost nothing Attica-specific online), suburban cemeteries (Second, Peristeri, Vyronas), public
  libraries outside the centre, novel settings, Sounion/Salamis batteries, Mesogeia (sources are PDFs not reached).
- Why: (1) the search tool often returned titles/links only, so facts came from fetched pages; (2) subagent fetches of
  Wikipedia and some sites failed on permission prompts that timed out, and in the guide phase most fetches were
  refused, so **guides are written from the register rows (search-sourced facts) plus flagged general knowledge**, not
  from re-reading sources; (3) the 200-searches-per-turn cap forced 4 waves.
Where the method found plenty, where it came up thin, and why (blocked sites, language, no catalogue).

## Notes
- 2026-11-30, chat 1: readings taken without asking (per kickoff). (1) Discovery split into 18 lanes = 9 zones × 2 theme
  sets (A: majors, modernist/architects, housing, industry/infra, war/Cold War/abandoned; B: micro-history, churches,
  cemeteries, thinkers/libraries/campuses, lore), each ≥ 34 searches (≥ 14 Greek) so 18 × 34 = 612 ≥ 600 floor; lane
  size kept to ~34+ so a subagent's context survives 5–8k-token searches. (2) Google Places left out of discovery
  (output too large), used later for pins. (3) Shared lane instructions in LANE-BRIEF.md. (4) Snowball/catalogue rounds
  run inside each lane first; a second wave of lanes follows for unsaturated zones and the leads lists.
- Wave 1 hit a hard cap: **200 WebSearch calls per turn, shared by all agents**. Lanes got 3–19 searches each
  (quota 34). The 600 floor therefore needs ≥ 3 turns; wave 2 relaunches lanes in a fresh turn. Some Wikipedia fetches
  failed because subagent permission prompts timed out unanswered.
- Per lane (searches / Greek / ok fetches / candidates S+K): centre-A 15/8/13/67 · centre-B 9/5/13/57 · inner-A 19/11/15/43 ·
  inner-B 3/2/6/36 · piraeus-A 12/8/17/55 · piraeus-B 15/10/20/37 · west-A 6/5/14/36 · west-B 9/7/18/24 ·
  south-A 14/11/16/35 (1 K) · south-B 10/8/13/49 · east-A 15/11/14/36 · east-B 15/12/17/61 · north-A 11/8/20/50 ·
  north-B 13/8/12/45 · mountains-A 6/4/17/42 · mountains-B 3/2/16/29 (1 K) · attica-A 10/7/30/76 (1 K) · attica-B 15/9/12/44.
- Wave 2 (Sonnet lanes, fixed 15 searches each to fit the cap): centre-2 15/10/88 · inner-2 15/14/55 · piraeus-2 15/13/35 ·
  west-2 15/13/28 · south-2 15/10/39 · east-2 15/13/27 · north-2 15/11/49 (1 K) · mountains-2 15/13/50 · attica-2 15/12/54 ·
  architects 15/12/48 · catalogues 15/8/50 · thinkers-lore 15/11/77. Lanes grepped earlier files to avoid duplicates.
- Wave 3 (cross-zone catalogues + leads): remembrance 15/12/27 · cemeteries 15/9/17 · shelters-coldwar 15/11/12 ·
  registers 15/13/50 · urbex 15/10/15 · industry 15/11/43 · churches 15/11/16 (5 K) · campuses-science 15/11/15 ·
  film-song 15/11/43 · micro-history 15/10/38 · leads-inner 14/9/22 · leads-outer 15/13/19. New-find yield fell sharply
  (lanes report most big names already present) — first sign of saturation for the broad themes. Dead ends recorded in
  each file. Search tool often returned titles only, so most facts come from fetched pages.
- Wave 4 (gaps): water-byzantine 14/9/44 · gaps-west-inner 15/13/6 · gaps-coast-mountains 15/12/6. Two of three lanes
  found ~75 of their source names already present → discovery declared saturated for what the web shows, except
  the gaps each file lists (Second Cemetery, Kypseli shelters, Sounion/Salamis batteries, Mesogeia church PDFs).
- Merge: merge_finds.py parses all finds tables into raw.json with rough duplicate clusters; register lanes per zone
  (REGISTER-BRIEF.md) make the real decisions.
- Build (2026-12-03): register lanes ×9 → combine_register.py (+ register/resolve.json cross-zone dedup) → pin lanes
  ×9 (Google Places; 205 exact, 142 approximate) → guide lanes ×9 → assemble.py → walks.py (proximity clustering,
  every stop on one walk) → tours.py (keyword-selected themed tours, hand-written texts; plans from walks) →
  build_city.py → check_city.py OK (soft warnings: car-day lengths, 12 stops >300 m from mapped streets on Penteli /
  Elliniko / Vouliagmeni). Published to the KonMap Lab (version 1796305764-ddfe).
- Used a usage window: register lanes hit the 5-hour limit once (resumed after reset).
