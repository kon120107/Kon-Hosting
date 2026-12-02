# Rome: merging `rome` (research v1) and `rome-ws` (web-search test) — findings, 2 Dec 2026

Nothing was changed. This is the comparison only, for the discussion of how to merge.
Sources: `cities/rome/city.json` (main) and `cities/rome-ws/city.json` (KonMap Lab artifact, built 29 Nov).

## Size

| | rome | rome-ws |
|---|---|---|
| places | 483 | 76 |
| main stops | 236 | 33 |
| guides | 498 | 76 (avg 2.5 paragraphs, ~580 chars; rome ~650) |
| walks / tours / day trips | 62 / 20 / 15 | 10 / 4 / 0 |
| kinds | 11 | 12 (adds `shop`) |

## Overlap (matched by position within 250 m and similar name)

- **47** of the 76 rome-ws places are clearly the same place as one in rome.
- **13** more sit within 60 m of a rome place but are named differently. Most are the same site with a different angle (e.g. Santa Sabina "the oldest Crucifixion" vs "the devil's stone", San Bartolomeo all'Isola, Sant'Agostino, Vittoriano, Campidoglio/Capitoline Museums). A few are neighbours, not the same thing (Babington's vs the Spanish Steps, Sant'Eustachio Il Caffè vs Sant'Ivo). Each needs a human decision. So shared places are about 47–60 of 76 (≈62–80 %).
- **16** rome-ws places have nothing near them in rome: Cannonball fountain of Villa Medici, Antico Caffè Greco, Temple of Hadrian in Piazza di Pietra, Bar della Pace, Palazzo dell'Anagrafe, Temples of the Forum Boarium, Palazzo Venezia balcony plaque, Tarpeian Rock, Post office of Via Marmorata, 'Hunting Pollution' mural, Centrale Montemartini, Ponte Settimia Spizzichino, Albergo Rosso, 'Vota Garibaldi' slogan, Piazza Brin, San Paolo fuori le Mura.
- **About 428** rome places are not in rome-ws at all.

## Traps for the merge

1. **22 ids are used by both** (pantheon, trevi, navona, …) and every one of them is a shared place, so ids must not be merged blindly. Marks, notes and pins on the phone are stored per id and per city slug (`rome-…`); rome ids must stay as they are.
2. **Piazza Brin**: same id in both, 580 m apart. One of the two coordinates is wrong. Check before merging.
3. Several shared places differ by 40–99 m (Via Rasella 99 m, Casanatense 70 m, Vallicelliana 59 m): coordinates need reconciling.
4. rome-ws places carry a Google `pid`; rome places do not.
5. rome has `plans` (visit lengths 3–5 days, 1 day) and 15 day trips; rome-ws has neither.

## Result of the merge (tools/merge_rome.py, 2 Dec 2026)

Hand-checked decisions: 8 same-site pairs listed in `MANUAL`; 4 look-alikes kept apart (`NEVER`: Galleria Sciarra vs Galleria Doria Pamphilj, Piazza del Popolo vs Santa Maria del Popolo, the altar of Caesar's pyre vs the Roman Forum, the Pincio water clock vs the Pincio terrace).
Shared 50 (18 with pins more than 12 m apart, joined by a line) · only map 1: 433 · only map 2: 26 · total 509. Piazza Brin is deliberately left as two places (580 m apart) to find out on site which coordinate is right.
Biggest pin gaps among merged pairs: Ripetta 116 m, Via Rasella 99 m, Casanatense 70 m, Moby Dick/Palladium 67 m.
