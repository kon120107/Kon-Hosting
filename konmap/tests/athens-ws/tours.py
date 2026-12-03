#!/usr/bin/env python3
"""Make tours.json (themed tours + plans) from stops.json and walks.json. Texts are hand-written here;
stop selection is by kind/keyword, ordered as a nearest-neighbour path."""
import json, math, os, re

H = os.path.dirname(os.path.abspath(__file__))
os.chdir(H)
D = json.load(open('stops.json'))
W = json.load(open('walks.json'))
S = {s['id']: s for s in D['sights']}


def km(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (a['lat'], a['lon'], b['lat'], b['lon']))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 12742 * math.asin(math.sqrt(h))


def order(ids):
    pts = [S[i] for i in ids]
    if not pts:
        return []
    cur = min(pts, key=lambda s: s['lon'] - s['lat'])
    out, rest = [cur], [p for p in pts if p is not cur]
    while rest:
        n = min(rest, key=lambda s: km(out[-1], s)); out.append(n); rest.remove(n)
    return [p['id'] for p in out]


def text(s):
    return (s['name'] + ' ' + s.get('blurb', '')).lower()


def pick(rx=None, kinds=(), v=None, maxn=14, minf=0, extra=(), exclude=(), nameonly=False):
    c = []
    for s in S.values():
        if s['id'] in exclude:
            continue
        ok = (rx and re.search(rx, s['name'].lower() if nameonly else text(s))) or (s['k'] in kinds) or (v and s.get('v') == v) or s['id'] in extra
        if ok and (s.get('f') or 2) >= minf:
            c.append(s)
    c.sort(key=lambda s: (-(s['ip'][0] * 2 + s['ip'][1]), -(s.get('f') or 2)))
    return order([s['id'] for s in c[:maxn]])


T = [
    dict(id='concrete', kind='theme', theme='Concrete and modernism', era='1930–1980', color='#616161',
         name='Exposed concrete: Athens modernism and its architects',
         tags=['Architecture', 'Modernism'],
         rx=r'zenetos|konstantinidis|pikionis|despotopoulos|doxiadis|brutal|modernis|exposed concrete|karantinos|tombazis|kitsikis|saarinen|valentis|bauhaus|concrete',
         intro='From the 1930s school programme to Zenetos and Konstantinidis, Athens built one of Europe\'s best modern collections, mostly in ordinary streets.',
         story=['The 1930s gave Athens schools by Karantinos and Pikionis and the first modern blocks; after the war, Zenetos, Konstantinidis, Despotopoulos and Doxiadis took exposed concrete to campuses, offices and houses.',
                'Most of these buildings are still in daily use, so look from the street: details sit in entrances, railings, pilotis and facade grids.'],
         how='Spread across the basin: do it in pieces with the area walks, or by metro and bus.'),
    dict(id='refugees', kind='theme', theme='Refugee housing and planned quarters', era='1922–1960',
         color='#8d6e63', name='After 1922: refugee quarters, garden cities and workers\' blocks',
         tags=['History', 'Housing'],
         rx=r'refugee|prosfygik|settlement|garden (city|suburb)|workers\' (block|housing)|asia minor|pontic|germanika|nea smyrni|patima|asyrmatos',
         intro='The 1923 exchange brought over a million refugees; Athens answered with shacks, then planned settlements, then concrete blocks. Many survive.',
         story=['Kokkinia, Kaisariani, Vyronas, Nea Ionia and Nea Smyrni began as refugee settlements; the state blocks on Alexandras Avenue and in Dourgouti followed in the 1930s.',
                'At the other end of the scale, Psychiko, Filothei, Ekali and Papagou were laid out as garden cities. Walk both to see how unequally the city grew.'],
         how='Neighbourhoods far apart: pair each with its area walk.'),
    dict(id='occupation', kind='theme', theme='Occupation and resistance', era='1941–1944', color='#b71c1c',
         name='1941–44: occupation, blockades and executions',
         tags=['War', 'History'],
         kinds=('exec',), rx=r'occupation|resistance|blockade|blocko|gestapo|kommandantur|executed|execution|epon|famine|surrender|1944|1943|1941|mandra',
         intro='Execution grounds, interrogation cells, famine graves and the squares of the 1944 blockades: the occupation is still on the city\'s surface.',
         story=['German occupation began on 27 April 1941. The famine of the first winter killed tens of thousands; resistance grew, and in 1944 the occupiers answered with blockades of whole neighbourhoods and mass executions.',
                'Memorials are often modest and the sites ordinary streets; the guides give the find-it detail for each.'],
         how='Centre stops on foot; Kaisariani, Kokkinia and the Third Cemetery by bus or metro.'),
    dict(id='scars', kind='theme', theme='Bullet holes and burnt shells', era='1944–1980', color='#5d4037',
         name='Scars: December 1944, the junta and burnt buildings', tags=['War', 'Micro-history'], exclude=('parnitha-sanatorium',),
         kinds=('scar',), rx=r'bullet|dekemvriana|december 1944|burnt|shell',
         intro='Bullet holes from December 1944, the gate of 1973 and buildings burnt in riots: look closely at facades.',
         story=['The fighting of December 1944 between ELAS and British and government forces left marks on facades from Makrygianni to Kaisariani.',
                'Later scars belong to the 1973 Polytechnic uprising and to fires such as the Minion department store in 1980.'],
         how='Mostly central; Kaisariani by bus.'),
    dict(id='junta', kind='theme', theme='The junta 1967–74', era='1967–1974', color='#37474f',
         name='The colonels\' Athens: 1967–74', tags=['History', 'Cold War'], exclude=('acropol-palace', 'patision-abandoned', 'moralis-reliefs', 'euonymos-theatre'),
         rx=r'junta|colonel|1967|1973|polytechnic|\besa\b|papadopoulos|anti-dictator|bakoyannis|oropos',
         intro='Tanks at Goudi, the ESA cells on Vasilissis Sofias, the Polytechnic gate: the dictatorship\'s map of Athens.',
         story=['The coup of 21 April 1967 started from Goudi. The military police (ESA) ran its interrogation centre where the Park of Freedom is now.',
                'The regime cracked after the Polytechnic uprising of November 1973 and fell in July 1974.'],
         how='Centre to Goudi: walk plus bus.'),
    dict(id='industry', kind='theme', theme='Industrial Athens', era='1850–1980', color='#ef6c00',
         name='Chimneys and silk mills: industrial Athens and Piraeus', tags=['Industry', 'Abandoned'],
         rx=r'factory|mill|brewery|gasworks|power station|tannery|distillery|silo|works|depot|shipyard|slaughter|substation|chimney|fertiliser',
         intro='Piraeus Street was Greece\'s industrial spine: gasworks, tanneries, silk and cotton mills, power stations, now museums, ruins or venues.',
         story=['Industry grew along the railway and the Kifisos from the 1860s; Piraeus added shipyards, fertiliser works and power stations.',
                'Deindustrialisation from the 1970s left shells: some reused (Technopolis, ASFA, Peiraios 260), some abandoned.'],
         how='Piraeus Street by bus 914 or the metro (Kerameikos to Faliro); Piraeus and Drapetsona by bus.'),
    dict(id='underground', kind='theme', theme='Underground Athens', era='all eras', color='#263238',
         name='Under the street: rivers, aqueducts, shelters and cellars', tags=['Underground'],
         kinds=('under',), rx=r'aqueduct|shelter|eridanos|ilissos|tunnel|cave|crypt|vault|cistern|shaft|reservoir',
         intro='Buried rivers in metro stations, Hadrian\'s aqueduct shafts, WWII shelters and cave chapels.',
         story=['The Eridanos and the Ilissos were covered in the 19th and 20th centuries; you can see them in Kerameikos and in metro stations.',
                'Hadrian\'s aqueduct still runs under the northern suburbs; the shelters date from 1936–40.'],
         how='Metro stations and short walks; Davelis by car.'),
    dict(id='churches', kind='theme', theme='Churches as a treasure hunt', era='all eras', color='#6a1b9a',
         name='Treasure hunt: odd, layered and modern churches', tags=['Churches'],
         kinds=('church',), maxn=16,
         intro='Spolia in walls, a church shipped from Paris, cave chapels, a minaret-less mosque: one clue per church.',
         story=['Athens\' Byzantine churches sit below street level among blocks; others carry ancient stones, Kontoglou frescoes or relics.',
                'Each guide names one thing to look for.'],
         how='Most in the centre on foot.'),
    dict(id='cemeteries', kind='theme', theme='Cemeteries', era='1837–today', color='#455a64',
         name='Cemeteries: sculpture, ossuaries and war graves', tags=['Cemeteries'], nameonly=True,
         rx=r'cemetery|\bgraves?\b|\btomb\b|mausoleum|ossuary', exclude=('unknown-soldier',),
         intro='The First Cemetery\'s sculpture, the Third Cemetery\'s mass graves, war cemeteries and a royal burial ground.',
         story=['The First Cemetery (1837) is an open-air sculpture museum: Chalepas, Ziller, Schliemann.',
                'The Third Cemetery in Nikaia holds the occupation\'s dead; Phaleron and Piraeus hold Commonwealth war graves.'],
         how='Centre, Nikaia, Faliro and Tatoi: separate trips.'),
    dict(id='thinkers', kind='theme', theme='Where thinkers sat', era='1880–today', color='#1565c0',
         name='Cafés, bookshops and libraries where thinkers sat', tags=['Thinkers', 'Food and drink'],
         v='C', kinds=('library',), maxn=16, exclude=('beluga',),
         intro='Chess cafés since 1885, antiquarian bookshops, the old and new National Library and university libraries still open.',
         story=['Athens\' literary life ran through cafés on Panepistimiou and in Exarchia and bookshops around Stoa tou Vivliou.',
                'Myths are flagged in each guide.'],
         how='Centre on foot.'),
    dict(id='olympic', kind='theme', theme='Olympic leftovers', era='1896–2004', color='#00838f',
         name='Olympic leftovers: 1896 to 2004', tags=['Abandoned', 'Sport'], nameonly=True,
         rx=r'olympic|stadium|calatrava|panathenaic|beach volley|softball|hockey|boxing',
         intro='From the 1896 Panathenaic passage to the abandoned 2004 venues at Elliniko and Faliro.',
         story=['Athens hosted the first modern Olympics in 1896 and the 2004 Games; many 2004 venues were left unused.'],
         how='Faliro and Elliniko by tram; OAKA by metro to Irini.'),
    dict(id='science', kind='theme', theme='Science heritage', era='1840–today', color='#2e7d32',
         name='Telescopes, a reactor and a chemistry lab: science in Athens', tags=['Science'],
         rx=r'observatory|reactor|planetarium|demokritos|chemistry|telescope|refractor|informatics|museum of touch|research',
         intro='The 1842 observatory on the Hill of the Nymphs, Greece\'s only research reactor, a planetarium and university labs.',
         story=['Sinas funded the observatory in 1842; Demokritos opened its reactor in 1961.'],
         how='Centre plus Agia Paraskevi and Penteli by car.'),
    dict(id='lore', kind='theme', theme='Film, book and song', era='1930–today', color='#ad1457',
         name='Film, book and song locations', tags=['Lore'],
         rx=r'film|movie|cinema|song|rebetik|tsitsanis|novel|poet|hatzidakis|callas|finos|papatrexas|vougiouklaki|never on sunday|seferis',
         intro='Finos films, rebetiko clubs, Never on Sunday\'s Piraeus, summer cinemas and poets\' houses.',
         story=['Greek cinema of the 1950s–60s used real streets and blocks; rebetiko grew in Piraeus and the refugee quarters.'],
         how='Mixed: centre, Piraeus, Kaisariani.'),
    dict(id='views', kind='theme', theme='Hills and viewpoints', era='all eras', color='#558b2f',
         name='Hills and viewpoints', tags=['Views', 'Walking'], nameonly=True,
         rx=r'hill|lycabettus|filopappou|pnyx|tourkovounia|viewpoint|summit|ridge|veakeio|rematia',
         intro='Athens is built round hills: Lycabettus, Filopappou, the Pnyx, Tourkovounia, Kastella and the Hymettus slopes.',
         story=['Each hill has a path and a story; Pikionis designed the paths on Filopappou in the 1950s.'],
         how='On foot, best at sunset.'),
]

tours = []
used_note = {}
for t in T:
    ids = pick(t.get('rx'), t.get('kinds', ()), t.get('v'), t.get('maxn', 14), exclude=t.get('exclude', ()), nameonly=t.get('nameonly', False))
    if len(ids) < 3:
        print('skip tour', t['id'], ids); continue
    stops = [{'id': i, 'note': S[i].get('blurb', '')} for i in ids]
    tours.append({k: t[k] for k in ('id', 'kind', 'theme', 'era', 'name', 'color', 'tags', 'intro', 'story', 'how')}
                 | {'stops': stops})
    print(t['id'], len(ids), [S[i]['name'][:22] for i in ids][:6])

# ---- plans
wid = {i: w for w in W for i in w['stops']}


def walk_of(sid):
    return wid[sid]['stops']


def trim(ids, maxkm=6):
    out = []
    for i in ids:
        if out and sum(km(S[a], S[b]) for a, b in zip(out + [i], (out + [i])[1:])) > maxkm:
            break
        if out and km(S[out[-1]], S[i]) > 2.5:
            break
        out.append(i)
    return out


DAYSPEC = [('Day 1: Plaka and the Roman Agora', 'kapnikarea'), ('Day 1 afternoon: Monastiraki to Kerameikos', 'technopolis'),
           ('Day 2: Filopappou and Koukaki', 'koile'), ('Day 2 afternoon: Syntagma to Kolonaki', 'unknown-soldier'),
           ('Day 3: Mets, the Stadium and the First Cemetery', 'panathenaic-tunnel'),
           ('Day 3 afternoon: Exarchia and Patision', 'polytechnic'), ('Day 4: Piraeus', 'archmuseum'),
           ('Day 5: Alexandras and Kypseli', 'prosfygika')]
FLAV = [('classic', 'Classic', 'The famous sights, each with its find-it detail.', lambda s: (s.get('f') or 2) >= 3),
        ('uncommon', 'Uncommon', 'Lesser-known stops with high interest.', lambda s: (s.get('f') or 2) <= 2 and s['ip'][0] >= 4),
        ('tosee', 'To see', 'Stops with the most to look at.', lambda s: s['ip'][1] >= 4),
        ('story', 'Story', 'Micro-history: plaques, scars, executions, relics and myths.',
         lambda s: s['k'] in ('plaque', 'exec', 'scar', 'relic', 'under') or s['ip'][0] >= 5)]


def plan(pid, name, short, note, spec):
    seen = set()
    main = []
    for nm, key in spec:
        if key not in S:
            continue
        ids = [i for i in trim(walk_of(key)) if i not in seen]
        seen |= set(ids)
        main.append((nm, ids))
    flav = []
    for fid, fn, fnote, cond in FLAV:
        fseen, rr = set(), []
        for nm, key in spec:
            if key not in S:
                continue
            ids = [i for i in walk_of(key) if cond(S[i]) and i not in fseen]
            ids = trim(ids)
            if len(ids) >= 2:
                fseen |= set(ids); rr.append((nm, ids))
        flav.append({'id': fid, 'name': fn, 'note': fnote, 'routes': rr})
    return {'id': pid, 'name': name, 'short': short, 'note': note, 'routes': main, 'flavours': flav}


plans = [plan('d4', '3–5 days', '3–5 days', 'Two walks a day by area; days 4 and 5 are optional.', DAYSPEC),
         plan('d1', '1 day', '1 day', 'The old centre in one day.', DAYSPEC[:2])]
json.dump({'tours': tours, 'plans': plans}, open('tours.json', 'w'), ensure_ascii=False, indent=1)
print(len(tours), 'tours,', len(plans), 'plans')
