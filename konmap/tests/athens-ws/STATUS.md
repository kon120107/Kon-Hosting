# Athens exhaustive-search test — status (handoff between chats)

**Phase:** 3 — first full build DONE and published (2026-12-03). city.json: 347 stops, 38 walks (4 car days),
14 tours, 22 day trips, 2 plans; check_city.py OK. Lab version 1796305764-ddfe. Totals and coverage: LOG.md.

**Pipeline (re-run in order from konmap/tests/athens-ws):** merge_finds.py → (register lanes) → combine_register.py →
(pin + guide lanes) → assemble.py → walks.py → tours.py → build_city.py → `python3 konmap/tools/check_city.py athens-ws`.

**Known weaknesses / next if Kon wants:**
1. Guides were written without re-fetching sources (fetches refused in subagents): fact-check pass on main stops.
2. 142 approximate pins (pin 'a'), mostly plaques, small memorials, cemetery tombs.
3. Walk names are auto-generated from nearest neighbourhood ("X to Y"); hours-based dset only from 'when' text.
4. Tours are keyword-picked: review stop choice per tour; write per-stop tour notes (now = blurb).
5. Comparison with the old Research-tool map (~280 stops) — Kon to do.
