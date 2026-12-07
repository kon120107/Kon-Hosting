import json,re
from shapely.geometry import Polygon,Point
from shapely.ops import unary_union
D=json.load(open('pdf.json'))
P=[]
for i,p in enumerate(D['polys']):
    gs=[Polygon(r).buffer(0) for r in p['rings'] if len(r)>=3]
    if not gs: continue
    g=unary_union(gs) if len(gs)>1 else gs[0]
    P.append(dict(i=i,kind=p['kind'],g=g,z=[]))
nums=[t for t in D['texts'] if re.fullmatch(r'\d{1,3}',t['t']) and t['h']>15]
for t in nums:
    pt=Point(t['x'],t['y'])
    hit=[p for p in P if p['g'].contains(pt)]
    hit.sort(key=lambda p:p['g'].area)
    if hit: hit[0]['z'].append(int(t['t']))
    else: print('unplaced',t['t'],t['x'],t['y'])
dark=[p for p in P if p['kind']=='dark']
print('dark polys',len(dark),'labelled',sum(1 for p in dark if p['z']))
print(sorted([z for p in dark for z in p['z']]))
print('multi', [p['z'] for p in P if len(p['z'])>1])
print('unl dark areas', sorted(round(p['g'].area) for p in dark if not p['z'])[-15:])
