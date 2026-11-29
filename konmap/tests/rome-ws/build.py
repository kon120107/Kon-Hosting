"""Build konmap/cities/rome-ws/city.json from the batch sources in konmap/tests/rome-ws/src/.
usage: python3 konmap/tests/rome-ws/build.py
Each src/b*.py module may define SIGHTS (list), GUIDE (dict), ROUTES (list), TOURS (list),
OFFMAP (list of (id, offmap-dict, guide-dict)), PLANS (list). Modules are merged in file-name order.
The skeleton's meta/cfg/cc blocks are kept; cc.lists is set from LISTS below."""
import importlib.util, json, os, glob, datetime
HERE = os.path.dirname(os.path.abspath(__file__))
CITY = os.path.join(HERE, '..', '..', 'cities', 'rome-ws', 'city.json')
LISTS = [["A", "Classics"], ["C", "Churches & relics"], ["H", "Micro-history"], ["M", "Modern & concrete"],
         ["T", "Cafés & thinkers"], ["L", "Libraries & science"], ["U", "Underground"], ["F", "Film & books"], ["X", "Cemeteries & campuses"]]
d = json.load(open(CITY))
sights, guide, routes, tours, offmap, offids, plans = [], {}, [], [], [], [], []
for f in sorted(glob.glob(os.path.join(HERE, 'src', 'b*.py'))):
    spec = importlib.util.spec_from_file_location(os.path.basename(f)[:-3], f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    for s in getattr(m, 'SIGHTS', []):
        s.setdefault('opt', False); s.setdefault('days', None); s.setdefault('nv', True)
        sights.append(s)
    guide.update(getattr(m, 'GUIDE', {}))
    routes += getattr(m, 'ROUTES', [])
    tours += getattr(m, 'TOURS', [])
    for i, o, g in getattr(m, 'OFFMAP', []):
        offids.append(i); offmap.append(o); guide[i] = g
    plans += getattr(m, 'PLANS', [])
d['cc']['lists'] = LISTS
d['meta']['updated'] = datetime.date.today().isoformat()
d['data']['sights'] = sights
d['data']['offmap'] = offmap
d['offids'] = offids
d['guide'] = guide
d['routes'] = routes
d['tours'] = tours
d['plans'] = plans
json.dump(d, open(CITY, 'w'), ensure_ascii=False, indent=1)
print(f"wrote {len(sights)} stops, {len(routes)} walks, {len(tours)} tours, {len(offids)} day trips, {len(plans)} plans")
