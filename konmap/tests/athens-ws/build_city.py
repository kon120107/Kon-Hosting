#!/usr/bin/env python3
"""Build konmap/cities/athens-ws/city.json from stops.json + walks.json + tours.json (hand-written texts).
Run from konmap/tests/athens-ws after assemble.py and walks.py."""
import json, math, os, re, datetime

H = os.path.dirname(os.path.abspath(__file__))
os.chdir(H)
CITY = os.path.join(H, '..', '..', 'cities', 'athens-ws', 'city.json')
city = json.load(open(CITY))
D = json.load(open('stops.json'))
W = json.load(open('walks.json'))
T = json.load(open('tours.json'))
S = {s['id']: s for s in D['sights']}
DAYS = ['sunday', 'monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday']
DN = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat']


def km(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (a['lat'], a['lon'], b['lat'], b['lon']))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 12742 * math.asin(math.sqrt(h))


def plen(ids):
    p = [S[i] for i in ids]
    return sum(km(a, b) for a, b in zip(p, p[1:]))


def closed_days(s):
    w = (s.get('when') or '').lower()
    out = set()
    for m in re.finditer(r'closed (?:on )?((?:\w+(?:,| and| &|/)?\s*)+)', w):
        for i, d in enumerate(DAYS):
            if d in m.group(1) or d[:3] + 's' in m.group(1):
                out.add(i)
    return out


def short(n):
    n = re.sub(r'\s*\(.*?\)', '', n)
    n = n.split(' — ')[0].split(', ')[0]
    return n.strip()


def route_obj(rid, name, color, ids, kmv=None):
    # a walk is shown on days when its museum-type stops are open; stops always visible don't restrict it
    closed = set()
    notes = []
    for i in ids:
        c = closed_days(S[i])
        if c and S[i]['k'] in ('museum', 'library', 'cafe', 'under', 'church') and S[i].get('main'):
            closed |= c
            notes.append(f"{short(S[i]['name'])}: {S[i]['when']}")
    dset = [d for d in range(7) if d not in closed] or list(range(7))
    days = 'Every day' if len(dset) == 7 else '–'.join([DN[dset[0]], DN[dset[-1]]]) if dset == list(range(dset[0], dset[-1] + 1)) else ', '.join(DN[d] for d in dset)
    L = plen(ids) if kmv is None else kmv
    when = ' '.join(notes[:3]) if notes else 'Mostly outdoor stops; interiors keep their own hours (see each stop).'
    summ = ', '.join(short(S[i]['name']) for i in ids) + f'. About {L:.1f} km.'
    return {'id': rid, 'name': name, 'color': color, 'days': days, 'dset': dset, 'when': when, 'summary': summ,
            'stops': ids}


# ---- sights
sights = []
for s in D['sights']:
    o = {k: v for k, v in s.items() if not k.startswith('_')}
    o['main'] = bool(o.get('main'))
    o['opt'] = False
    o.setdefault('days', None)
    sights.append(o)
city['data']['sights'] = sights
city['data']['routes'] = []
city['guide'] = dict(D['guide'])
for i, g in city['guide'].items():
    if len([x for x in g.get('p', []) if x.strip()]) < 2 and i in S:
        g['p'].append('Practical: ' + (S[i].get('when') or 'Visible from the street.') + (' Map pin approximate.' if S[i].get('pin') == 'a' else ''))
# ---- day trips
off = []
ids = []
for o in D['offmap']:
    off.append({'name': o['name'], 'blurb': o['blurb'], 'when': o.get('when', ''), 'q': o.get('q', '')})
    ids.append(o['id'])
    if o['id'] in D['offguide']:
        city['guide'][o['id']] = D['offguide'][o['id']]
city['data']['offmap'] = off
city['offids'] = ids
# ---- walks
city['routes'] = [route_obj(w['id'], w['name'], w['color'], w['stops']) for w in W]
for r, w in zip(city['routes'], W):
    if w['zone'] == 'mountains':
        r['when'] = 'By car (or bus to the trailhead): stops are far apart. ' + r['when']
# ---- tours
city['tours'] = T['tours']
# ---- plans
P = T['plans']
plans = []
for p in P:
    def mk(spec, pid):
        out = []
        for k, (name, ids) in enumerate(spec):
            ids = [i for i in ids if i in S]
            out.append(route_obj(f'{pid}{k + 1}', name, W[k % len(W)]['color'], ids))
        return out
    plans.append({'id': p['id'], 'name': p['name'], 'short': p['short'], 'note': p['note'],
                  'routes': mk(p['routes'], p['id'] + 'm'),
                  'flavours': [{'id': f['id'], 'name': f['name'], 'note': f['note'],
                                'routes': mk(f['routes'], p['id'] + f['id'])} for f in p['flavours']]})
city['plans'] = plans
city['cc']['lists'] = [['A', 'Brutalist, concrete, abandoned'], ['B', 'Quick historical sights'],
                       ['C', 'Where thinkers sat']]
city['meta']['updated'] = datetime.date.today().isoformat()
json.dump(city, open(CITY, 'w'), ensure_ascii=False, separators=(',', ':'))
print('wrote', CITY, len(sights), 'stops', len(city['routes']), 'walks', len(city['tours']), 'tours',
      len(ids), 'day trips', len(plans), 'plans')
