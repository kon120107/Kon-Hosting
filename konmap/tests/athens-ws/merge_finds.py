#!/usr/bin/env python3
"""Merge finds/*.md tables into raw.json with duplicate clusters.

Usage: python3 merge_finds.py  (run from konmap/tests/athens-ws)
Output: raw.json — list of rows {cid, file, n, name, cat, place, lat, lon, what, status, i, p, o, label, src, zone}
Clusters: same normalised name token-set overlap ≥ 0.6, or within 120 m with name overlap ≥ 0.3.
"""
import json, math, os, re, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
FD = os.path.join(HERE, 'finds')
ZONES = ['centre', 'inner', 'piraeus', 'west', 'south', 'east', 'north', 'mountains', 'attica']
STOP = set('the of and in at on st ag agios agia ayios church old former site ναός ιερός του της των και στο στη ο η το οι'.split())


def strip_acc(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn').lower()


def tokens(name):
    return {t for t in re.findall(r'[\w]+', strip_acc(name)) if len(t) > 2 and t not in STOP}


def colkey(h):
    h = strip_acc(h)
    for k, pats in [('n', ['#']), ('name', ['name']), ('cat', ['category']), ('place', ['place', 'address']),
                    ('ll', ['lat']), ('what', ['what']), ('status', ['status']), ('i', ['interest']),
                    ('p', ['presence']), ('o', ['origin']), ('label', ['label']), ('src', ['source']),
                    ('lead', ['lead from']), ('zone', ['zone'])]:
        if any(x in h for x in pats):
            return k
    return None


def parse(fn):
    rows, hdr, lane = [], None, fn[:-3]
    for line in open(os.path.join(FD, fn), encoding='utf-8'):
        if not line.startswith('|'):
            hdr = None if not line.strip() else hdr
            continue
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        if hdr is None:
            keys = [colkey(c) for c in cells]
            if 'name' in keys and ('ll' in keys or 'place' in keys):
                hdr = keys
            continue
        if set(''.join(cells)) <= set('-: '):
            continue
        r = {k: cells[i] for i, k in enumerate(hdr) if k and i < len(cells)}
        if not r.get('name') or not re.match(r'^\d+', r.get('n', '') or ''):
            continue
        m = re.findall(r'-?\d{1,2}\.\d+', r.get('ll', ''))
        lat, lon = (float(m[0]), float(m[1])) if len(m) >= 2 else (None, None)
        z = None
        blob = strip_acc((r.get('zone', '') + ' ' + r.get('place', '')).strip()[:30]).replace('south-east', 'attica')
        for zz in ZONES:
            if blob.startswith(zz) or blob.startswith('zone ' + zz) or zz in blob.split(' ')[0]:
                z = zz
        if z is None:
            z = next((zz for zz in ZONES if lane.startswith(zz)), None)
        o = (r.get('o', '') or '').upper()
        rows.append(dict(file=lane, n=r.get('n'), name=r['name'], cat=r.get('cat', ''), place=r.get('place', ''),
                         lat=lat, lon=lon, what=r.get('what', ''), status=r.get('status', ''), i=r.get('i', ''),
                         p=r.get('p', ''), o='K' if o.startswith('K') else 'S', label=r.get('label', ''),
                         src=r.get('src', ''), zone=z, lead=r.get('lead', '')))
    return rows


def dist(a, b):
    if a['lat'] is None or b['lat'] is None:
        return 1e9
    dy = (a['lat'] - b['lat']) * 111000
    dx = (a['lon'] - b['lon']) * 111000 * math.cos(math.radians(a['lat']))
    return math.hypot(dx, dy)


def main():
    rows = []
    for fn in sorted(os.listdir(FD)):
        if fn.endswith('.md'):
            rows += parse(fn)
    df = {}
    for r in rows:
        for t in tokens(r['name']):
            df[t] = df.get(t, 0) + 1
    tk = [{t for t in tokens(r['name']) if df[t] <= 6} for r in rows]
    # zone fallback: nearest zoned rows by distance
    zoned = [r for r in rows if r['zone'] and r['lat'] is not None]
    for r in rows:
        if r['zone'] is None and r['lat'] is not None:
            near = sorted(zoned, key=lambda z: dist(r, z))[:5]
            vote = {}
            for z in near:
                vote[z['zone']] = vote.get(z['zone'], 0) + 1
            r['zone'] = max(vote, key=vote.get)
    parent = list(range(len(rows)))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    for i in range(len(rows)):
        for j in range(i + 1, len(rows)):
            a, b = tk[i], tk[j]
            if not a or not b:
                continue
            ov = len(a & b) / min(len(a), len(b))
            d = dist(rows[i], rows[j])
            if (ov >= 0.6 and d < 1500) or (ov >= 0.34 and d < 150) or (ov >= 0.8 and d == 1e9 and len(a) > 1):
                parent[find(i)] = find(j)
    roots = {}
    for i, r in enumerate(rows):
        r['cid'] = roots.setdefault(find(i), len(roots) + 1)
    json.dump(rows, open(os.path.join(HERE, 'raw.json'), 'w'), ensure_ascii=False, indent=0)
    ks = sum(1 for r in rows if r['o'] == 'K')
    cl = {}
    for r in rows:
        cl.setdefault(r['cid'], []).append(r)
    kcl = sum(1 for c in cl.values() if all(r['o'] == 'K' for r in c))
    byz = {}
    for c in cl.values():
        z = c[0]['zone'] or '?'
        byz[z] = byz.get(z, 0) + 1
    print(f'rows {len(rows)} (K {ks}); clusters {len(cl)} (all-K {kcl}); by zone {byz}')


if __name__ == '__main__':
    main()
