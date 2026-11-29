# Rome web-search test — status (handoff between chats)

Updated: 2026-11-29, end of session 1. Branch `rome-ws-test`.

## Done
- Batch 1 (centro storico): 55 stops with guides, 7 area walks (c1–c7), 3 tours (bones, scars, floods). Checker clean.
  Published to the KonMap Lab (`cities/rome-ws/city.json`, patch).
- Build system: edit sources in `konmap/tests/rome-ws/src/b*.py` (one file per batch: SIGHTS, GUIDE, ROUTES, TOURS,
  OFFMAP, PLANS), then `python3 konmap/tests/rome-ws/build.py` rewrites `cities/rome-ws/city.json`; then
  `python3 konmap/tools/check_city.py rome-ws`. Do not hand-edit city.json.
- `register.md` has the coverage grid and leads for every other zone.

## Next
1. Batch 2: Testaccio–Ostiense–Garbatella–Aventine (leads in register.md).
2. Then Trastevere–Janiculum, Vatican–Prati, Esquilino–San Lorenzo–Pigneto, Nomentano–Salario–Parioli–Flaminio,
   EUR & south (Appia, Fosse Ardeatine), east (postwar estates), Ostia, day trips.
3. After ~150 stops: plans (3–5 days, 1 day; tastes Classic / Uncommon / To see / Story) and fame review.

## Open leads / to check
- Caffè Greco: has the new tenant reopened? (closed since 8 Oct 2025)
- Mausoleum of Augustus: open in late 2026?
- Stadio di Domiziano: closed for restoration from April 2026 (one source).
- Pincio water clock: running or not (sources conflict, 2026).
- Plaque for Targhini and Montanari in Piazza del Popolo: exact position.
- Minerva flood plaques: exact years present (Turismo Roma lists 1495, 1530, 1598, 1870).

## Session log
See LOG.md (counts per session).
