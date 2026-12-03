# Athens exhaustive-search test — status (handoff between chats)

**Phase:** 2 — merge. Discovery CLOSED: 603 searches (73% Greek), 45 finds files, 1,795 raw rows (8 K),
~1,540 rough clusters (raw.json via merge_finds.py). Details: LOG.md.

**Now (2026-12-03 ~15:45 Sofia):** registers done for 8 zones (centre still running); combine_register.py → register.json (resolve.json = cross-zone duplicate decisions); pin lanes running for 8 zones (PIN-BRIEF.md → pins/<zone>.json, inputs pins/todo-<zone>.json). Guide lanes next (GUIDE-BRIEF.md → guides/<lane>.json). Earlier: register lanes, one per zone (REGISTER-BRIEF.md) → register/<zone>.md with keep = core/extra/daytrip/drop,
id, k, v (A brutalist/abandoned, B quick history, C thinkers), ip, f, coords, address, facts, sources.

**Next:**
1. Combine register/*.md → register.md (totals S vs K, core count ≥ 320).
2. Pins in lanes (places_search; return id, name, lat, lon, address, pid, status, 2026 news) → pins/<zone>.json.
3. Guides in lanes (from register rows + fetching their sources) → guides/<zone>.json.
4. Build city.json by zone (stops, guides, walks), check_city.py, publish to the KonMap Lab, push.
5. Tours, day trips (offmap), plans, f; final coverage table in LOG.md.
