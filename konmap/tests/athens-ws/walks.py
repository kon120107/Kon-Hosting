#!/usr/bin/env python3
"""Group stops.json into area walks (every stop on exactly one walk). Writes walks.json.
Method: per zone, link stops closer than LINK km, take components, order each by a nearest-neighbour path from its
westmost-northmost end, improve with 2-opt, then cut into walks of <= MAXKM line / MAXN stops, cutting at long legs."""
import json, math, os

H = os.path.dirname(os.path.abspath(__file__))
os.chdir(H)
D = json.load(open('stops.json'))
S = D['sights']
COLORS = ['#e6194b', '#3cb44b', '#4363d8', '#f58231', '#911eb4', '#42d4f4', '#f032e6', '#9a6324', '#800000',
          '#469990', '#000075', '#808000', '#e6beff', '#aaffc3', '#ffd8b1', '#a9a9a9', '#fabebe', '#bfef45']
AREAS = [  # (name, lat, lon) — neighbourhood label points for naming walks
    ('Plaka', 37.9725, 23.7300), ('Acropolis slopes', 37.9700, 23.7255), ('Monastiraki', 37.9762, 23.7255),
    ('Psyrri', 37.9785, 23.7240), ('Thiseio', 37.9765, 23.7185), ('Kerameikos', 37.9785, 23.7125),
    ('Gazi', 37.9785, 23.7075), ('Metaxourgeio', 37.9845, 23.7195), ('Omonia', 37.9842, 23.7280),
    ('Syntagma', 37.9755, 23.7350), ('Kolonaki', 37.9775, 23.7430), ('Lycabettus', 37.9820, 23.7440),
    ('Koukaki', 37.9640, 23.7240), ('Makrygianni', 37.9670, 23.7290), ('Mets', 37.9665, 23.7395),
    ('Pangrati', 37.9680, 23.7470), ('Philopappou', 37.9675, 23.7180), ('Exarchia', 37.9870, 23.7350),
    ('Neapoli', 37.9850, 23.7440), ('Kypseli', 37.9990, 23.7400), ('Patisia', 38.0130, 23.7360),
    ('Ampelokipoi', 37.9880, 23.7580), ('Gyzi', 37.9940, 23.7480), ('Kolonos', 37.9940, 23.7100),
    ('Sepolia', 38.0020, 23.7150), ('Akadimia Platonos', 37.9920, 23.7090), ('Petralona', 37.9690, 23.7090),
    ('Rouf', 37.9730, 23.7030), ('Votanikos', 37.9830, 23.6960), ('Neos Kosmos', 37.9570, 23.7300),
    ('Kallithea', 37.9550, 23.7030), ('Nea Smyrni', 37.9440, 23.7140), ('Palaio Faliro', 37.9300, 23.7000),
    ('Alimos', 37.9100, 23.7200), ('Elliniko', 37.8930, 23.7400), ('Glyfada', 37.8650, 23.7550),
    ('Voula', 37.8450, 23.7700), ('Vouliagmeni', 37.8150, 23.7800), ('Agios Dimitrios', 37.9350, 23.7300),
    ('Piraeus centre', 37.9420, 23.6470), ('Kastella', 37.9380, 23.6620), ('Peiraiki', 37.9330, 23.6320),
    ('Pasalimani', 37.9370, 23.6520), ('Drapetsona', 37.9470, 23.6250), ('Keratsini', 37.9600, 23.6200),
    ('Nikaia', 37.9650, 23.6450), ('Tavros', 37.9620, 23.7000), ('Moschato', 37.9520, 23.6800),
    ('Egaleo', 37.9920, 23.6800), ('Peristeri', 38.0130, 23.6900), ('Chaidari', 38.0150, 23.6550),
    ('Daphni', 38.0130, 23.6360), ('Zografou', 37.9750, 23.7700), ('Kaisariani', 37.9650, 23.7650),
    ('Vyronas', 37.9600, 23.7550), ('Ilioupoli', 37.9300, 23.7600), ('Papagou', 37.9900, 23.7950),
    ('Cholargos', 38.0000, 23.8000), ('Agia Paraskevi', 38.0100, 23.8200), ('Goudi', 37.9850, 23.7750),
    ('Chalandri', 38.0210, 23.7980), ('Psychiko', 38.0050, 23.7750), ('Filothei', 38.0200, 23.7800),
    ('Marousi', 38.0500, 23.8050), ('Kifisia', 38.0740, 23.8110), ('Nea Ionia', 38.0350, 23.7550),
    ('Galatsi', 38.0170, 23.7550), ('Nea Filadelfeia', 38.0350, 23.7350), ('Irakleio', 38.0550, 23.7700),
    ('Vrilissia', 38.0350, 23.8300), ('Ekali', 38.1000, 23.8300), ('Penteli', 38.0500, 23.8700),
    ('Tatoi', 38.1550, 23.8200), ('Parnitha', 38.1700, 23.7200), ('Hymettus', 37.9600, 23.7900),
]


def km(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (a['lat'], a['lon'], b['lat'], b['lon']))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 12742 * math.asin(math.sqrt(h))


def plen(p):
    return sum(km(a, b) for a, b in zip(p, p[1:]))


def order(pts):
    if len(pts) <= 2:
        return pts
    start = min(pts, key=lambda s: s['lon'] - s['lat'])
    path, rest = [start], [p for p in pts if p is not start]
    while rest:
        n = min(rest, key=lambda s: km(path[-1], s))
        path.append(n); rest.remove(n)
    improved = True
    while improved:
        improved = False
        for i in range(1, len(path) - 1):
            for j in range(i + 1, len(path)):
                new = path[:i] + path[i:j + 1][::-1] + path[j + 1:]
                if plen(new) < plen(path) - 1e-6:
                    path, improved = new, True
    return path


def components(pts, link):
    comps, seen = [], set()
    for p in pts:
        if p['id'] in seen:
            continue
        stack, comp = [p], []
        seen.add(p['id'])
        while stack:
            x = stack.pop(); comp.append(x)
            for y in pts:
                if y['id'] not in seen and km(x, y) < link:
                    seen.add(y['id']); stack.append(y)
        comps.append(comp)
    return comps


def cut(path, maxkm, maxn, maxleg=2.5):
    out, cur = [], [path[0]]
    for a, b in zip(path, path[1:]):
        if plen(cur + [b]) > maxkm or len(cur) >= maxn or km(a, b) > maxleg:
            out.append(cur); cur = [b]
        else:
            cur.append(b)
    out.append(cur)
    # merge tiny tails into neighbours when it stays within limits
    res = []
    for w in out:
        if res and len(w) <= 2 and plen(res[-1] + w) <= maxkm + 1 and km(res[-1][-1], w[0]) < 2.5:
            res[-1] += w
        else:
            res.append(w)
    return res


def area(w):
    la = sum(s['lat'] for s in w) / len(w); lo = sum(s['lon'] for s in w) / len(w)
    near = sorted(AREAS, key=lambda a: (a[1] - la) ** 2 + ((a[2] - lo) * 0.79) ** 2)
    first = min(AREAS, key=lambda a: (a[1] - w[0]['lat']) ** 2 + ((a[2] - w[0]['lon']) * 0.79) ** 2)[0]
    last = min(AREAS, key=lambda a: (a[1] - w[-1]['lat']) ** 2 + ((a[2] - w[-1]['lon']) * 0.79) ** 2)[0]
    return first, last, near[0][0]


walks = []
ZORDER = ['city', 'mountains']
for s_ in S:
    s_['_g'] = 'mountains' if s_['_zone'] == 'mountains' else 'city'
for z in ZORDER:
    pts = [s for s in S if s['_g'] == z]
    link = 1.2 if z == 'city' else 12
    maxkm = 6.5
    maxn = 12
    comps = components(pts, link)
    comps.sort(key=lambda c: (-c[0]['lat']))
    for c in comps:
        path = order(c)
        for w in cut(path, maxkm if z != 'mountains' else 60, maxn, 2.5 if z != 'mountains' else 25):
            walks.append((z, w))

# glue single-stop walks onto the nearest walk end in the same zone if within 2.5 km
changed = True
while changed:
    changed = False
    for i, (z, w) in enumerate(walks):
        if len(w) > 2 or z == 'mountains':
            continue
        best = None
        for j, (z2, w2) in enumerate(walks):
            if j == i or len(w2) < len(w) or (len(w2) == len(w) and j < i):
                continue
            for end in (0, -1):
                d = km(w[-1] if end == 0 else w[0], w2[end])
                lim = 25 if z2 == 'mountains' else 3.2
                if d < lim and (z2 == 'mountains' or plen(w2) + plen(w) + d < 8.5) and (best is None or d < best[0]):
                    best = (d, j, end)
        if best:
            d, j, end = best
            walks[j] = (walks[j][0], w + walks[j][1] if end == 0 else walks[j][1] + w)
            walks.pop(i); changed = True
            break

HUBS = [('Parnitha and Tatoi', 38.14, 23.78), ('Penteli', 38.06, 23.87), ('Hymettus', 37.95, 23.80),
        ('Daphni and Poikilo', 38.01, 23.64)]
mst = [x for z, w in walks if z == 'mountains' for x in w]
walks = [(z, w) for z, w in walks if z != 'mountains']
for hn, hla, hlo in HUBS:
    grp = [x for x in mst if min(HUBS, key=lambda h: (h[1] - x['lat']) ** 2 + ((h[2] - x['lon']) * 0.79) ** 2)[0] == hn]
    if grp:
        for x in grp:
            x['_hub'] = hn
        walks.append(('mountains', order(grp)))
routes = []
names = {}
for n, (z, w) in enumerate(walks):
    first, last, mid = area(w)
    nm = first if first == last else f'{first} to {last}'
    if z == 'mountains':
        nm = f"{w[0]['_hub']} (car day)"
    if nm in names:
        names[nm] += 1; nm = f'{nm} {names[nm]}'
    else:
        names[nm] = 1
    L = plen(w)
    routes.append({'id': f'w{n + 1:02d}', 'name': nm, 'color': COLORS[n % len(COLORS)], 'zone': z,
                   'km': round(L, 1), 'stops': [s['id'] for s in w]})
json.dump(routes, open('walks.json', 'w'), ensure_ascii=False, indent=1)
print(len(routes), 'walks')
for r in routes:
    print(f"{r['id']} {r['zone']:9} {r['km']:5} km {len(r['stops']):2} stops  {r['name']}")
