# Rome web-search test — log

Kon fills in the usage lines; the chats fill in the rest. One row per chat session.

| Session | Date, start–end | Searches (std / extended) | Fetches | Places lookups | New distinct sources | Stops added | Usage used (Kon) |
|---|---|---|---|---|---|---|---|
| 1 | 2026-11-29, 22:50–23:10 (EET) | 21 / 0 | 0 | 9 calls, 76 queries | ~70 URLs, ~45 domains | 76 | |

## Totals
- Searches: 21 standard, 0 extended · Fetches: 0 · Places: 9 calls / 76 queries · Distinct sources (URLs): ~70 · Distinct domains: ~45
- Stops: 76 · Walks: 10 · Tours: 4 · Day trips: 0 · Plans: 1 (1 day, provisional)

## Coverage (theme × zone, filled at the end)
See `register.md` for the grid. Session 1 covered the centro storico (55 stops) and Aventine–Testaccio–Ostiense–Garbatella (21 stops).

## Notes
- **Reading taken (session 1):** no questions asked. Built zone by zone starting with the centro storico, because it holds
  most first-visit classics and the densest micro-history; aimed for quality guides over count, as §4 says. Tours made where
  a theme cuts across walks (macabre churches, political violence, floods). Plans and day trips deferred until more zones exist.
- **Method:** own knowledge supplied the candidate list and most history; searches went to (a) things that change — hours,
  tickets, closures (Trevi ticket, Caffè Greco, Bar della Pace, Mausoleum, Pincio clock, Orazione e Morte), (b) Italian
  'curiosità' and catalogue searches for find-it details (flood plaques, Capitoline standard measures, Colonna cannonball,
  Anagrafe architects). 12 of 16 searches were in Italian.
- **Cost observation:** each WebSearch result is roughly 5–8k tokens of snippets. Each Places query returns five full
  Google reviews per place, so a 10-query Places call is ~40k tokens; 55 pins cost more context than all 16 searches together.
  Pinning is the main context cost of this method. Reviews were useful, though: they reported 2026 closures (Santa Maria
  del Popolo, works at the Minerva, Pincio clock stopped, Vallicelliana access) that no search surfaced.
- **What search did well:** recent status (Caffè Greco eviction timeline, Trevi ticket rules, Bar della Pace reopening), and
  Turismo Roma / ICCD catalogue entries for plaques. **Thin:** a single Italian 'curiosità' search returned listicles of
  the usual 'Roma insolita' items; no catalogue of the centre's plaques was found in one pass. Theme coverage per zone is
  therefore below the brief's ≥4 searches per theme — knowledge filled the gap and is flagged `nv`.
- `nv:true` marks every stop whose history comes from my own knowledge and was not re-checked in a 2026 source; hours on
  those stops come from Google Places listings (2026).
- Batch 2 (Testaccio–Ostiense–Garbatella): 5 searches (3 Italian) and 3 Places calls / 21 queries. Search was strong here
  for modernist and industrial sites (Poste Italiane's own building sheet, Artribune on the Mercati Generali 2026, Eni on
  the Gazometro, Turismo Roma on 1943) — better than for the centre's micro-history.
- Elapsed time is short (about 20 minutes of wall-clock) but context, not time, set the stopping point: session 1 ended
  at 76 stops because Places output and search snippets filled the chat. At this rate ~4–5 chats would be needed for 300.
- The 1-day plan is provisional (centre + Testaccio only); the 3–5 day plan waits for more zones.
