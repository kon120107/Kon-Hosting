# Rome web-search test — status (handoff between chats)

Updated: 2026-11-29, end of session 1.
New chat: "Continue the Rome web-search test: read konmap/tests/rome-ws/STATUS.md". Use `import` of b1 helpers as b2 does. Branch `rome-ws-test`.

## Done
- Batch 1 (centro storico): 55 stops, 7 walks (c1–c7), 3 tours (bones, scars, floods).
- Batch 2 (Aventine–Testaccio–Ostiense–Garbatella–San Paolo): 21 stops, 3 walks (t1–t3), 1 tour (fascist-modern).
- Plan `d1` (1 day) in `src/b9_plans.py`, provisional, with tastes Uncommon / To see / Story. Walk ids d1a, d1b, u1a, u1b, s1a, s1b, st1a, st1b are taken.
- Total 76 stops, checker clean, published to the KonMap Lab (`cities/rome-ws/city.json`, patch; last version 1795986351-0e4b).
- Build system: edit sources in `konmap/tests/rome-ws/src/b*.py` (one file per batch: SIGHTS, GUIDE, ROUTES, TOURS,
  OFFMAP, PLANS), then `python3 konmap/tests/rome-ws/build.py` rewrites `cities/rome-ws/city.json`; then
  `python3 konmap/tools/check_city.py rome-ws`. Do not hand-edit city.json.
- `register.md` has the coverage grid and leads for every other zone.

## Next
1. Batch 3: Trastevere–Janiculum–Monteverde (leads in register.md).
2. Then–Janiculum, Vatican–Prati, Esquilino–San Lorenzo–Pigneto, Nomentano–Salario–Parioli–Flaminio,
   EUR & south (Appia, Fosse Ardeatine), east (postwar estates), Ostia, day trips.
3. After ~150 stops: plans (3–5 days, 1 day; tastes Classic / Uncommon / To see / Story) and fame review.

## Open leads / to check
- Albergo Rosso clock: stopped at 11:25 (7 Mar 1944) or restarted in 2020?
- Gandhi 1931 plaque near 'Vota Garibaldi' (Via Basilio Brollo): still there?
- Piazza Brin founding plaque date (18 Feb 1920) from own knowledge.
- Pius IX's train at Centrale Montemartini: confirm it is on show.
- Caffè Greco: has the new tenant reopened? (closed since 8 Oct 2025)
- Mausoleum of Augustus: open in late 2026?
- Stadio di Domiziano: closed for restoration from April 2026 (one source).
- Pincio water clock: running or not (sources conflict, 2026).
- Plaque for Targhini and Montanari in Piazza del Popolo: exact position.
- Minerva flood plaques: exact years present (Turismo Roma lists 1495, 1530, 1598, 1870).

## Session log
See LOG.md (counts per session).
