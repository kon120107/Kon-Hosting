# Rome web-search test — register

Pin quality: G = Google Places (pid stored) · R = from a source's coordinates · ~ = approximate (`pin:'a'`).
Status: CONFIRMED (fact + state checked in a 2025–26 source) · PROBABLE (own knowledge, not re-checked: `nv:true`) · LEAD (not yet built).

## Coverage grid (theme × zone) — ✓ built · ○ leads only · – nothing yet

| Theme | Centro | Vatican–Prati | Trastevere–Monteverde | Testaccio–Ostiense–Garbatella | Esquilino–S.Lorenzo–Pigneto | Nomentano–Salario–Parioli | North | East | South & EUR | West | Coast | Day trips |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Classics + find-it | ✓ | ○ | ○ | ○ | ○ | – | – | – | ○ | – | ○ | ○ |
| Concrete / modernist / postwar | ✓ (3) | ○ | ○ | ○ | ○ | ○ | ○ | ○ | ○ | ○ | ○ | – |
| Churches (macabre / modern) | ✓ | ○ | ○ | ○ | ○ | ○ | – | ○ | ○ | – | – | – |
| Micro-history (scars, plaques, exec, floods) | ✓ | ○ | ○ | ○ | ○ | – | – | – | ○ | – | – | – |
| Thinkers' seats (cafés, libraries) | ✓ | – | ○ | – | ○ | – | – | – | – | – | – | – |
| Cemeteries / campuses / underground | ✓ (U 3) | – | – | ○ | ○ | ○ | – | ○ | ○ | – | – | ○ |
| Film / books / games | ✓ (minor) | – | ○ | – | ○ | – | – | – | ○ | – | ○ | – |

## Batch 1 — centro storico (built, session 1): 55 stops

All 55 are in `src/b1_centro.py` with pins (53 G, 2 ~: `ripetta-flood` (pinned to San Rocco), `galleria-sciarra`).
CONFIRMED with 2025–26 sources: trevi (€2 since 2 Feb 2026), caffe-greco (sealed Oct 2025), bar-pace (reopened 2024),
pincio-clock (status disputed 2026), orazione-morte (PNRR restoration 2026), augusto-imperatore (renovated square, Jan 2026),
galleria-colonna (cannonball; Fri/Sat hours), papal-hearts, vicus-caprarius, casanatense/angelica/vallicelliana (hours),
anagrafe (architects), campidoglio (marble measures, Capitoline catalogue), san-bartolomeo (1937 plaque), colosseum (hours).
Everything else PROBABLE (own knowledge, `nv:true`) with hours taken from Google Places.

## Leads (not built) — from own knowledge unless marked; each needs search + pin

### Vatican–Prati
St Peter's (find-it: the Charlemagne porphyry disc, the meridian of the square), Vatican Museums, Castel Sant'Angelo
(1598 flood plaque at the entrance — ICCD 11475873; Passetto), Ponte Sant'Angelo (Beatrice Cenci executed 1599), Borgo:
Mastro Titta's house (Vicolo del Campanile), Palazzo di Giustizia ('Palazzaccio'), Casa Madre dei Mutilati (1928–36),
Via della Conciliazione (1936–50 demolition axis), Museo delle Anime del Purgatorio (Lungotevere Prati, scorched handprints),
Santo Spirito in Sassia + foundling wheel + 1598 plaque (Lungotevere in Sassia), Palazzo delle Poste Prati?, Piazza Mazzini
garden-city blocks, Città Giudiziaria/Foro Italico (north).

### Trastevere–Monteverde–Janiculum
Santa Maria in Trastevere, San Francesco a Ripa (Bernini's Ludovica), Santa Cecilia (crypt; Maderno's statue), Villa
Farnesina, Janiculum noon cannon (daily 12:00), Garibaldi monument + 1849 busts, Ossario Garibaldino (1941), Porta San
Pancrazio (1849 shell scars, Museo della Repubblica Romana), Fontanone (La grande bellezza), Tempietto di Bramante,
Biblioteca/Accademia dei Lincei (Corsiniana), Orto Botanico, Monteverde Vecchio villini, Villa Pamphilj, Trastevere
station, Ponte Sisto.

### Testaccio–Ostiense–Garbatella (planned batch 2)
Non-Catholic Cemetery (Keats, Shelley, Gramsci), Pyramid of Cestius, Monte Testaccio (amphora hill), ex-Mattatoio,
Palazzo delle Poste Aventino (Libera, 1933–35), Porta San Paolo (10 Sept 1943 battle), Centrale Montemartini,
Gazometro, ex-Mercati Generali, Ponte di Ferro (Ponte dell'Industria), Garbatella lotti + Albergo Rosso (Sabbatini),
Teatro Palladium, San Paolo fuori le Mura, ex-Mira Lanza / Teatro India, Ponte Settimia Spizzichino, Aventine
keyhole, Santa Sabina, Giardino degli Aranci, Checchino (amphora cellar), Ostiense street art.

### Esquilino–San Lorenzo–Pigneto
Santa Maria Maggiore, Porta Magica (Piazza Vittorio), Termini (Montuori 1950 'dinosaur'), Santa Maria degli Angeli
(Bianchini meridian 1702), Museo Nazionale Romano Palazzo Massimo, Città Universitaria La Sapienza (Piacentini et al.),
Verano cemetery (designed; bombing of 19 July 1943), San Lorenzo bomb scars, Biblioteca Nazionale Centrale (1975),
Via Tasso museum (SS prison), San Clemente (three layers), Pigneto (Pasolini's Accattone), Porta Maggiore + underground
basilica, Domus Aurea, Scala Santa, San Giovanni in Laterano, Museo Storico della Liberazione.

### Nomentano–Salario–Parioli
Quartiere Coppedè, Villa Torlonia (Mussolini's bunker), Casina delle Civette, La Rinascente Piazza Fiume (Albini),
Palazzo delle Poste Piazza Bologna (Ridolfi), Catacombs of Priscilla, Villa Ada bunker, Parioli 1950s palazzine
(Moretti 'Girasole'), Flaminio: Palazzetto dello Sport (Nervi), Stadio Flaminio, MAXXI (Hadid), Auditorium (Piano),
Villaggio Olimpico 1960.

### North / East / South & EUR / West / Coast
Foro Italico (Stadio dei Marmi, mosaics), Monte Mario Fascist-era observatory?; Corviale; Tor Pignattara; Quarticciolo;
Tiburtino INA-Casa (Quaroni, Ridolfi); Torre Spaccata; Centocelle; Cinecittà; Quadraro (17 April 1944 raid); EUR
(Palazzo della Civiltà, Palazzo dei Congressi, Santi Pietro e Paolo, Nuvola, Museo delle Civiltà); Fosse Ardeatine;
Catacombs of San Callisto; Via Appia; Tor Marancia murals; Laurentino 38; Ostia: Pontile, Colonia Vittorio Emanuele III,
Palazzo delle Poste Ostia (Mazzoni), Idroscalo (Pasolini's death site), Ostia Antica (latrines).

### Day trips (offmap)
Ostia Antica, Tivoli (Villa d'Este, Villa Adriana), Cerveteri necropolis, Bomarzo Sacro Bosco, Civita di Bagnoregio,
Frascati / Castelli, Sabaudia (1934 new town), Latina / Littoria, Subiaco, Calcata, Orvieto (Pozzo di San Patrizio),
Viterbo, Nemi (ship museum), Anzio–Nettuno (war cemeteries).
