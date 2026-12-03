#!/usr/bin/env python3
"""Combine register/<zone>.md into register.json + register.md summary, flag cross-zone duplicates.
Run from konmap/tests/athens-ws. Prints suspected duplicate core pairs (same id, or < 80 m with shared name token)."""
import json, math, os, re, unicodedata

H = os.path.dirname(os.path.abspath(__file__))
ZONES = ['centre', 'inner', 'piraeus', 'west', 'south', 'east', 'north', 'mountains', 'attica']


def sa(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn').lower()


def parse(zone):
    fn = os.path.join(H, 'register', zone + '.md')
    if not os.path.exists(fn):
        return []
    rows, hdr = [], None
    for line in open(fn, encoding='utf-8'):
        if not line.startswith('|'):
            continue
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        if hdr is None:
            if cells and cells[0].lower() == 'id':
                hdr = [sa(c) for c in cells]
            continue
        if set(''.join(cells)) <= set('-: '):
            continue
        r = dict(zip(hdr, cells))
        keep = r.get('keep', '').lower().strip('* ')
        if keep not in ('core', 'extra', 'daytrip', 'drop'):
            continue
        def g(pfx):
            return next((v for k, v in r.items() if k.startswith(pfx)), '')
        ll = re.findall(r'-?\d{1,2}\.\d+', g('lat'))
        ip = re.findall(r'\d', g('ip'))
        rows.append(dict(zone=zone, id=r['id'].strip('` '), keep=keep, name=g('name'), k=g('k').strip('` '),
                         v=g('v').strip('` '), ip=[int(x) for x in ip[:2]] or [3, 3],
                         f=int((re.findall(r'\d', g('f')) or ['2'])[0]),
                         lat=float(ll[0]) if ll else None, lon=float(ll[1]) if len(ll) > 1 else None,
                         q=g('q'), find=g('find'), facts=g('facts'), status=g('status'),
                         o='K' if g('origin').upper().startswith('K') else 'S', label=g('label'),
                         src=g('source'), frm=g('from')))
    return rows


def dist(a, b):
    if None in (a['lat'], b['lat']):
        return 1e9
    return math.hypot((a['lat'] - b['lat']) * 111000, (a['lon'] - b['lon']) * 111000 * math.cos(math.radians(a['lat'])))


def toks(n):
    return {t for t in re.findall(r'\w+', sa(n)) if len(t) > 3}


rows = [r for z in ZONES for r in parse(z)]
# cross-zone duplicate decisions (main chat): (zone, id) -> 'drop' or new id
RESOLVE = json.load(open(os.path.join(H, 'register', 'resolve.json'))) if os.path.exists(os.path.join(H, 'register', 'resolve.json')) else {}
for r in rows:
    act = RESOLVE.get(f"{r['zone']}:{r['id']}")
    if act == 'drop':
        r['keep'] = 'drop'; r['dup'] = True
    elif act:
        r['id'] = act
core = [r for r in rows if r['keep'] == 'core']
dups = []
for i, a in enumerate(core):
    for b in core[i + 1:]:
        if a['id'] == b['id'] or (dist(a, b) < 80 and toks(a['name']) & toks(b['name'])) or dist(a, b) < 15:
            dups.append((a, b))
json.dump(rows, open(os.path.join(H, 'register.json'), 'w'), ensure_ascii=False, indent=0)
summ = {}
for r in rows:
    summ.setdefault(r['zone'], {}).setdefault(r['keep'], 0)
    summ[r['zone']][r['keep']] += 1
kept = [r for r in rows if r['keep'] != 'drop']
print('per zone', json.dumps(summ))
print(f"kept {len(kept)} (S {sum(r['o']=='S' for r in kept)} / K {sum(r['o']=='K' for r in kept)}); core {len(core)}; "
      f"daytrip {sum(r['keep']=='daytrip' for r in rows)}")
print(f'{len(dups)} suspected duplicate core pairs:')
for a, b in dups:
    print(f"  {a['zone']}:{a['id']} ~ {b['zone']}:{b['id']}  ({a['name'][:40]} | {b['name'][:40]}) {dist(a, b):.0f} m")
