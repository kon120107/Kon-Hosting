import json
from shapely.geometry import Point,Polygon,MultiPolygon
from shapely.ops import unary_union
P='/home/claude/kon-hosting/konmap/cities/copenhagen/transit.json'
d=json.load(open(P))
G={z['z']:unary_union([Polygon([(x,y) for y,x in r]).buffer(0) for r in z['polys']]) for z in d['zones']}
R=0.0022  # ~140 m lat / ~150 m lon-ish
for s in d['stations']:
    if s['a'] or len(s['z'])!=1: continue
    k=s['z'][0]
    if k not in G: continue
    c=Point(s['ll'][1],s['ll'][0]); b=c.buffer(R)
    if G[k].contains(c) and G[k].buffer(-R*0.6).contains(c): continue
    G[k]=G[k].union(b)
    for o in G:
        if o!=k and G[o].intersects(b): G[o]=G[o].difference(b)
moved=0
for z in d['zones']:
    g=G[z['z']].buffer(0.0004).buffer(-0.0004).simplify(0.0002)
    out=[]
    for p in (g.geoms if g.geom_type=='MultiPolygon' else [g]):
        if p.area<3e-6: continue
        out.append([[round(y,5),round(x,5)] for x,y in p.exterior.coords])
    z['polys']=out
# verify
bad=[]
for s in d['stations']:
    if s['a'] or len(s['z'])!=1: continue
    c=Point(s['ll'][1],s['ll'][0])
    hit=[z['z'] for z in d['zones'] if any(Polygon([(x,y) for y,x in r]).buffer(0).contains(c) for r in z['polys'])]
    if s['z'][0] not in hit: bad.append((s['n'],s['z'],hit))
print('still outside',bad)
json.dump(d,open(P,'w'),ensure_ascii=False,separators=(',',':'))
