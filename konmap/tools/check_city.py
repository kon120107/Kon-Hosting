"""Check a city file against the "Done means done" rules in the project doc 00-build.md.
usage: check_city.py <id>      (reads konmap/cities/<id>/city.json and base.json; prints problems and a summary)
Checks: required fields and kinds, unique ids, guide paragraphs, every stop on exactly one walk, walk and leg
lengths, tour/plan/day-trip ids, distance from each stop to the nearest mapped street, pin flags.
Exit code 1 if any hard problem is found."""
import json, math, os, sys
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cid = sys.argv[1]
d = json.load(open(f'{B}/cities/{cid}/city.json'))
KINDS = 'arch under land museum relic scar exec plaque cafe library church shop'.split()
hard, soft = [], []
def km(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (a[0], a[1], b[0], b[1]))
    h = math.sin((la2-la1)/2)**2 + math.cos(la1)*math.cos(la2)*math.sin((lo2-lo1)/2)**2
    return 12742 * math.asin(math.sqrt(h))

S = {}
for s in d['data']['sights']:
    if s['id'] in S: hard.append(f"duplicate stop id {s['id']}")
    S[s['id']] = s
    for f in ('name', 'lat', 'lon', 'blurb', 'q', 'k'):
        if not s.get(f): hard.append(f"{s['id']}: missing {f}")
    if s.get('k') not in KINDS: hard.append(f"{s['id']}: kind {s.get('k')!r} not one of {KINDS}")
    if not s.get('ip'): soft.append(f"{s['id']}: no ip [interest, presence]")
G = d.get('guide', {})
short = []
for i, s in S.items():
    g = G.get(i)
    if not g: hard.append(f"{i}: no guide entry"); continue
    if g.get('draft'): hard.append(f"{i}: guide is a draft")
    n = len([p for p in g.get('p', []) if p.strip()])
    if n < 2: short.append(i)
    if not g.get('s'): soft.append(f"{i}: guide has no sources line")
if short: hard.append(f"{len(short)} guides under 2 paragraphs: {', '.join(short[:15])}{' …' if len(short) > 15 else ''}")

def walk_check(r, label):
    ids = [x.rstrip('+') for x in r.get('stops', [])]
    for x in ids:
        if x not in S: hard.append(f"{label} {r.get('id')}: unknown stop {x}")
    pts = [(S[x]['lat'], S[x]['lon']) for x in ids if x in S]
    legs = [km(a, b) for a, b in zip(pts, pts[1:])]
    return ids, sum(legs), max(legs or [0])
seen = {}
for r in d.get('routes', []):
    ids, L, mx = walk_check(r, 'walk')
    for x in ids: seen.setdefault(x, []).append(r['id'])
    if L > 8: soft.append(f"walk {r['id']} ({r.get('name')}): {L:.1f} km of line (over ~8)")
    if mx > 3: soft.append(f"walk {r['id']}: a leg of {mx:.1f} km (over ~3)")
    for f in ('name', 'color', 'days', 'dset', 'when', 'summary'):
        if r.get(f) in (None, ''): hard.append(f"walk {r['id']}: missing {f}")
off = set(d.get('offids', []))
none = [i for i in S if i not in seen and i not in off]
twice = [f"{i} ({', '.join(v)})" for i, v in seen.items() if len(v) > 1]
if none: hard.append(f"{len(none)} stops on no walk: {', '.join(none[:15])}{' …' if len(none) > 15 else ''}")
if twice: hard.append(f"{len(twice)} stops on more than one walk: {', '.join(twice[:10])}")
for t in d.get('tours', []):
    st = [x['id'] for x in t.get('stops', [])]
    if len(st) < 3: soft.append(f"tour {t['id']}: under 3 stops")
    for x in st:
        if x not in S: hard.append(f"tour {t['id']}: unknown stop {x}")
for p in d.get('plans', []):
    for fl in [{'id': 'main', 'routes': p.get('routes', [])}] + p.get('flavours', []):
        used = []
        for r in fl['routes']:
            ids, L, mx = walk_check(r, f"plan {p['id']}/{fl['id']}")
            used += ids
            if L > 6: soft.append(f"plan {p['id']}/{fl['id']} walk {r['id']}: {L:.1f} km of line (over ~6)")
            if mx > 2.5: soft.append(f"plan {p['id']}/{fl['id']} walk {r['id']}: a leg of {mx:.1f} km (over ~2.5)")
        dup = {x for x in used if used.count(x) > 1}
        if dup: hard.append(f"plan {p['id']}/{fl['id']}: stops used twice {sorted(dup)[:8]}")
if len(d['data'].get('offmap', [])) != len(d.get('offids', [])): hard.append('offmap and offids differ in length')
for i in d.get('offids', []):
    if i not in G: soft.append(f"day trip {i}: no guide entry")

# distance to the nearest mapped street (base.json streets, coordinates delta-coded ×1e5, lon first)
far = []
try:
    base = json.load(open(f"{B}/cities/{cid}/{d['cfg'].get('baseFile', 'base.json')}"))
    grid = {}
    for f in base['layers'].get('streets', {}).get('f', []):
        for part in f[-1]:
            x = y = 0
            for k in range(0, len(part), 2):
                x += part[k]; y += part[k+1]
                grid.setdefault((round(y/1e5*200), round(x/1e5*200)), []).append((y/1e5, x/1e5))
    for i, s in S.items():
        c = (round(s['lat']*200), round(s['lon']*200)); best = 99
        for a in (-1, 0, 1):
            for b in (-1, 0, 1):
                for p in grid.get((c[0]+a, c[1]+b), []): best = min(best, km((s['lat'], s['lon']), p))
        if best > 0.3: far.append(f"{i} ({best:.2f} km)")
except (OSError, KeyError) as e:
    soft.append(f"street check skipped: {e}")
if far: soft.append(f"{len(far)} stops over 300 m from a mapped street (fine for parks/countryside, else check pin or extend base): {', '.join(far[:12])}")

sv = list(S.values())
print(f"{cid}: {len(sv)} stops ({sum(1 for s in sv if s.get('main'))} main), {len(d.get('routes', []))} walks, "
      f"{len(d.get('tours', []))} tours, {len(off)} day trips, {len(d.get('plans', []))} plans; "
      f"{sum(1 for s in sv if s.get('pid'))} with Google place id, {sum(1 for s in sv if s.get('pin') == 'a')} approximate pins, "
      f"{sum(1 for s in sv if s.get('f'))} with fame f")
for x in hard: print('PROBLEM ', x)
for x in soft: print('check   ', x)
print('OK' if not hard else f"{len(hard)} problems")
sys.exit(1 if hard else 0)
