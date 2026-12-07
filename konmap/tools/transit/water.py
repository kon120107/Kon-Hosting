import osmium, json, shapely.wkb as wkblib
from shapely.geometry import box
from shapely.ops import unary_union
BB=box(12.25,55.55,12.70,55.86)
wkb=osmium.geom.WKBFactory(); gs=[]
class H(osmium.SimpleHandler):
    def area(self,a):
        t=a.tags
        if t.get('natural')=='water' or t.get('waterway') in ('riverbank','dock') or t.get('landuse') in ('reservoir','basin'):
            try: g=wkblib.loads(wkb.create_multipolygon(a),hex=True)
            except Exception: return
            if g.area>1.5e-6: gs.append(g)   # ~>0.01 km2
H().apply_file('/mnt/user-data/uploads/Copenhagen_osm.pbf',locations=True)
u=unary_union(gs).intersection(BB).simplify(0.00004)
Q=1e5
def qring(coords):
    out=[];px=py=0;first=True;last=None
    for x,y in coords:
        ix,iy=round(x*Q),round(y*Q)
        if last==(ix,iy): continue
        last=(ix,iy)
        if first: out+=[ix,iy];first=False
        else: out+=[ix-px,iy-py]
        px,py=ix,iy
    return out
feats=[]
for p in (u.geoms if u.geom_type=='MultiPolygon' else [u]):
    rings=[r for r in [qring(p.exterior.coords)]+[qring(i.coords) for i in p.interiors] if len(r)>=8]
    if rings: feats.append([[rings]])
P='/home/claude/kon-hosting/konmap/cities/copenhagen/base.json'
b=json.load(open(P)); b['layers']['water']={'t':'poly','p':[],'f':feats}
json.dump(b,open(P,'w'),separators=(',',':'),ensure_ascii=False)
print(len(gs),len(feats))
