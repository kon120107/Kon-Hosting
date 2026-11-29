# Rome web-search test — log

Kon fills in the usage lines; the chats fill in the rest. One row per chat session.

| Session | Date, start–end | Searches (std / extended) | Fetches | Places lookups | New distinct sources | Stops added | Usage used (Kon) |
|---|---|---|---|---|---|---|---|
| 1 | 2026-11-29, 22:50– (EET) | 16 / 0 | 0 | 6 calls, 55 queries | ~45 URLs, ~32 domains | 55 | |

## Totals
- Searches: 16 standard, 0 extended · Fetches: 0 · Places: 6 calls / 55 queries · Distinct sources (URLs): ~45 · Distinct domains: ~32
- Stops: 55 · Walks: 7 · Tours: 3 · Day trips: 0 · Plans: 0

## Coverage (theme × zone, filled at the end)
See `register.md` for the grid. Session 1 covered only the centro storico.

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
