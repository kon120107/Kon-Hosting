#!/usr/bin/env python3
"""Assemble guides/*.json + pins/*.json (+ register.json for fallbacks) into stops.json:
{"sights": [...with lat/lon/pid/pin/zone...], "guide": {...}, "offmap": [...], "offguide": {...}}.
Run from konmap/tests/athens-ws."""
import json, glob, os, re

H = os.path.dirname(os.path.abspath(__file__))
os.chdir(H)
R = json.load(open('register/resolve.json'))
reg = {}
for r in json.load(open('register.json')):
    if r['keep'] in ('core', 'daytrip'):
        reg[(r['zone'], r['id'])] = r
LANEZONE = {'centre-n': 'centre', 'centre-s': 'centre', 'mountains-attica': 'mountains'}
KINDS = 'arch under land museum relic scar exec plaque cafe library church shop'.split()

pins = {}
for f in glob.glob('pins/*.json'):
    if 'todo' in f:
        continue
    lane = os.path.basename(f)[:-5]
    z = LANEZONE.get(lane, lane)
    if lane.startswith('centre'):
        z = 'centre'
    for p in json.load(open(f)):
        pins[(z, p['id'])] = p

S, G, OM, OG = {}, {}, [], {}
for f in sorted(glob.glob('guides/*.json')):
    lane = os.path.basename(f)[:-5]
    z = LANEZONE.get(lane, lane)
    d = json.load(open(f))
    for s in d['sights']:
        zz = z
        if lane == 'mountains-attica':
            zz = 'mountains'
        if R.get(f"{zz}:{s['id']}") == 'drop':
            continue
        if s['id'] in S:
            print('DUP id', s['id'], 'in', lane, '(kept first)')
            continue
        p = pins.get((zz, s['id']))
        rr = reg.get((zz, s['id']), {})
        if not p:
            print('no pin', zz, s['id'])
            continue
        s['lat'], s['lon'] = round(p['lat'], 6), round(p['lon'], 6)
        if p.get('pid'):
            s['pid'] = p['pid']
        if p.get('pin') == 'a':
            s['pin'] = 'a'
        if p.get('q') and len(p['q']) > 8:
            s['q'] = p['q']
        if s.get('k') not in KINDS:
            s['k'] = rr.get('k') if rr.get('k') in KINDS else 'arch'
        if s['k'] == 'arch' and not re.search(r'station|factory|plant|power|works|school|hotel|cinema|house', s['name'].lower()) and re.search(r'\b(church|chapel|monastery|cathedral|mosque|synagogue|agios|agia|agioi|st |saint|panagia|metropolis)', s['name'].lower()):
            s['k'] = 'church'
        if s.get('v') not in ('A', 'B', 'C'):
            s['v'] = 'B'
        s['opt'] = False
        s.setdefault('days', None)
        s.setdefault('nv', True)
        if not s.get('ip'):
            s['ip'] = rr.get('ip', [3, 3])
        if not s.get('f'):
            s['f'] = rr.get('f', 2)
        s['_zone'] = zz
        s['_o'] = rr.get('o', 'S')
        if p.get('status'):
            s['_status'] = p['status']
        S[s['id']] = s
        G[s['id']] = d['guide'][s['id']]
    OM += d.get('offmap', [])
    OG.update(d.get('offguide', {}))
json.dump({'sights': list(S.values()), 'guide': G, 'offmap': OM, 'offguide': OG}, open('stops.json', 'w'),
          ensure_ascii=False, indent=0)
from collections import Counter
print(len(S), 'stops;', Counter(s['_zone'] for s in S.values()), '; offmap', len(OM),
      '; approx pins', sum(1 for s in S.values() if s.get('pin') == 'a'), '; K', sum(s['_o'] == 'K' for s in S.values()))
