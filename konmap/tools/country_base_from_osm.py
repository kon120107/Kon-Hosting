# Country base from OSM extracts (used for Iraq, 21 Dec 2026). Paths at the top are from that session: W = work folder with osm/*.osm.pbf and new/city.json, P = the city's current base.json.
# The .pbf files come from .github/workflows/osm-extract.yml (branch iraq-osm-extract). Needs osmium and shapely.
import osmium,json,collections,sys
from math import cos,radians,hypot
from shapely.geometry import LineString,Polygon,MultiPolygon,Point,shape,box
from shapely.ops import linemerge,unary_union
from shapely.strtree import STRtree
W='/home/claude/w/'; P='/home/claude/kon-hosting/konmap/cities/iraq/base.json'; Q=1e5
base=json.load(open(P))
S=json.load(open(W+'new/city.json'))['data']['sights']
def dist(lat,lon):
    return min(111.2*hypot(s['lat']-lat,(s['lon']-lon)*0.85) for s in S)
def near(R): return unary_union([Point(s['lon'],s['lat']).buffer(R/111.2/0.92,8) for s in S])
def qring(c):
    o=[];px=py=0;f=True;last=None
    for x,y in c:
        a=(round(x*Q),round(y*Q))
        if a==last: continue
        last=a
        if f:o+=[a[0],a[1]];f=False
        else:o+=[a[0]-px,a[1]-py]
        px,py=a
    return o
def eline(g):
    gs=[g] if g.geom_type=='LineString' else [p for p in getattr(g,'geoms',[]) if p.geom_type=='LineString']
    r=[x for x in (qring(l.coords) for l in gs) if len(x)>=4]; return r or None
def epoly(g):
    gs=[g] if g.geom_type=='Polygon' else [p for p in getattr(g,'geoms',[]) if p.geom_type=='Polygon']
    r=[]
    for p in gs:
        rr=[qring(p.exterior.coords)]+[qring(i.coords) for i in p.interiors]
        rr=[x for x in rr if len(x)>=8]
        if rr:r.append(rr)
    return r or None
CLS={'motorway':'mw','trunk':'mw','motorway_link':'mw','trunk_link':'mw','primary':'pri','primary_link':'pri','secondary':'sec','secondary_link':'sec','tertiary':'ter','tertiary_link':'ter','residential':'res','unclassified':'res','living_street':'res','road':'res','pedestrian':'ped','footway':'ped','steps':'ped','path':'ped','track':'svc','service':'svc'}
def lat(n):
    import re
    n=(n or '').strip()
    return n if n and not re.search('[\u0590-\u08ff]',n) and len(n)<48 else ''
class H(osmium.SimpleHandler):
    def __init__(s): super().__init__(); s.hw=[];s.rail=[];s.ww=[];
    def way(s,w):
        t=w.tags
        hw=t.get('highway');rw=t.get('railway');ww=t.get('waterway')
        if not(hw or rw=='rail' or ww in('river','canal','stream','drain')): return
        try:c=[(n.lon,n.lat) for n in w.nodes]
        except osmium.InvalidLocationError:return
        if len(c)<2:return
        n=t.get('name') or ''
        if hw: s.hw.append((w.id,hw,lat(t.get('name:en') or n),t.get('service') or '',c))
        elif rw=='rail': s.rail.append((w.id,t.get('service') or '',c))
        elif not(t.get('tunnel') or t.get('intermittent')=='yes' or n.startswith(('وادي','وادى','Wadi','شعيب'))): s.ww.append((w.id,ww,n,c))
class A(osmium.SimpleHandler):
    def __init__(s): super().__init__(); s.a=[]; s.f=osmium.geom.WKBFactory()
    def area(s,a):
        t=a.tags
        k='water' if (t.get('natural')=='water' or t.get('waterway')=='riverbank' or t.get('landuse')=='reservoir') else 'green' if t.get('leisure') in('park','garden') or t.get('landuse')=='cemetery' or t.get('natural')=='wetland' else None
        if not k: return
        try: 
            import shapely.wkb as wkb
            g=wkb.loads(s.f.create_multipolygon(a),hex=True)
        except Exception: return
        s.a.append((a.id,k,t.get('natural')=='wetland',t.get('landuse')=='cemetery',t.get('intermittent')=='yes',g,t.get('name') or ''))
import pickle,os
if not os.path.exists(W+'osm/cache.pkl'):
    m=H();m.apply_file(W+'osm/iraq-main.osm.pbf',locations=True); n=H();n.apply_file(W+'osm/iraq-streets2.osm.pbf',locations=True)
    am=A();am.apply_file(W+'osm/iraq-main.osm.pbf',locations=True); an=A();an.apply_file(W+'osm/iraq-streets2.osm.pbf',locations=True)
    pickle.dump((m.hw,m.rail,m.ww,n.hw,n.ww,am.a,an.a),open(W+'osm/cache.pkl','wb'))
mhw,mrail,mww,nhw,nww,ma,na=pickle.load(open(W+'osm/cache.pkl','rb'))
print(collections.Counter(CLS.get(x[1]) for x in mhw),collections.Counter(CLS.get(x[1]) for x in nhw),len(mrail),collections.Counter(x[1] for x in mww),collections.Counter((x[1],x[2]) for x in ma+na))
import shapely
from shapely.prepared import prep
from shapely.ops import polygonize
from shapely.validation import make_valid
def dec(a):
    x=y=0;o=[]
    for i in range(0,len(a),2): x+=a[i];y+=a[i+1];o.append((x/Q,y/Q))
    return o
L=base['layers']
nat=[LineString(dec(r)) for f in L['borders']['f'] if f[0]==1 for r in f[-1]]
pol=list(polygonize(unary_union(nat+[box(35.5,26,52,40.5).exterior])))
IQ=[p for p in pol if p.contains(Point(44.4,33.3))]; print('iraq poly',len(pol),[p.area for p in IQ])
IQ=IQ[0] if IQ and IQ[0].area<60 else None
if IQ is None:
    pts=[c for w in mhw for c in w[4][::15]]; IQ=shapely.concave_hull(shapely.MultiPoint(pts),0.15); print('hull',IQ.area)
IQb=IQ.buffer(0.01)
N18=near(1.4);N05=near(0.5);N3=near(3);N8=near(8);N15=near(15);p18,p05,p3,p8,p15=[prep(x) for x in(N18,N05,N3,N8,N15)]
ST=collections.defaultdict(list)
seen=set()
for wid,hw,nm,sv,c in mhw+nhw:
    k=CLS.get(hw)
    if not k or wid in seen: continue
    g=LineString(c)
    if k in('res',) and not p18.intersects(g): continue
    if k in('svc','ped') and (not p05.intersects(g) or sv in('parking_aisle','driveway')): continue
    if k=='ter' and not p8.intersects(g): continue
    if k=='sec' and c[0][1]>35.65 and not p15.intersects(g): continue
    seen.add(wid)
    t=0 if p3.intersects(g) else 1 if p15.intersects(g) else 2
    if t==2 and k=='sec': nm=''
    ST[(nm,k,t)].append(g)
TOL=[0.00005,0.0002,0.0006]
sf=[]
for (n,k,t),gs in ST.items():
    g=linemerge(gs) if len(gs)>1 else gs[0]
    e=eline(g.simplify(TOL[t]))
    if e:
        if t==2: e=[r for r in e if len(r)>=4]
        # split long multi features so tiles stay light
        for i in range(0,len(e),40): sf.append([n,k,e[i:i+40]])
L['streets']={'t':'line','p':['n','c'],'f':sf}
# roads far: Natural Earth only outside Iraq
kept=[]
for f in L['roads_far']['f']:
    for r in f[-1]:
        o=LineString(dec(r)).difference(IQb); e=None if o.is_empty else eline(o)
        if e: kept.append([f[0],e])
L['roads_far']['f']=kept
ra=[LineString(c) for i,s,c in mrail if s not in('yard','siding','spur') or p3.intersects(LineString(c))]
kr=[]
for f in L['rails_far']['f']:
    for r in f[-1]:
        o=LineString(dec(r)).difference(IQb); e=None if o.is_empty else eline(o)
        if e: kr.append([e])
g=linemerge(ra); 
for l in (g.geoms if hasattr(g,'geoms') else [g]):
    e=eline(l.simplify(0.00003 if p3.intersects(l) else 0.0002))
    if e: kr.append([e])
L['rails_far']['f']=kr
# rivers
RV=collections.defaultdict(list); sw=set()
BIG=('دجلة','الفرات','شط العرب','Tigris','Euphrates')
for wid,ww,nm,c in mww+nww:
    if wid in sw: continue
    g=LineString(c)
    if ww=='river': pass
    elif ww=='canal':
        if not(p3.intersects(g) or g.length>0.2): continue
    else:
        if not p3.intersects(g): continue
    sw.add(wid); t=0 if p3.intersects(g) else 1 if p15.intersects(g) else 2
    w=2 if any(b in nm for b in BIG) and ww=='river' else 1
    RV[('Tigris' if ('دجلة' in nm or 'Tigris' in nm) and w==2 else 'Euphrates' if ('الفرات' in nm or 'Euphrates' in nm) and w==2 else 'Shatt al-Arab' if w==2 else '',w,t)].append(g)
rf=[]
for f in L['rivers']['f']:
    for r in f[-1]:
        o=LineString(dec(r)).difference(IQb); e=None if o.is_empty else eline(o)
        if e: rf.append([f[0],f[1],e])
for (n,w,t),gs in RV.items():
    e=eline((linemerge(gs) if len(gs)>1 else gs[0]).simplify(TOL[t]))
    if e: rf.append([n,w,e])
L['rivers']['f']=rf
def two(g,fine=0.00006,coarse=0.0006):
    out=[]
    if p3.intersects(g):
        a=g.intersection(N3).simplify(fine); b=g.difference(N3).simplify(coarse)
        for x in(a,b):
            e=epoly(x) if not x.is_empty else None
            if e: out+=e
    else:
        e=epoly(g.simplify(coarse)); out+=e or []
    return out
wa=[];gr=[];sa=set()
for aid,k,wet,cem,inter,g,nm in ma+na:
    if aid in sa: continue
    sa.add(aid)
    if not g.is_valid: g=g.buffer(0)
    ar=g.area*111.2**2*0.85
    n=p3.intersects(g)
    if k=='water':
        if not((n and ar>0.002) or ar>0.25): continue
        for e in two(g): wa.append([[e]])
    else:
        if wet and not(ar>0.5 or n): continue
        if not wet and not(n and ar>0.002): continue
        for e in two(g,0.00004,0.0008): gr.append([[e]])
for f in L['water']['f']:
    for poly in f[-1]:
        g=Polygon(dec(poly[0]),[dec(h) for h in poly[1:]]).buffer(0)
        if not IQ.buffer(0.02).intersects(g.representative_point()): wa.append([[poly]])
L['water']['f']=wa; L['green']['f']=gr
# urban from residential streets
res=[LineString(c) for w,hw,nm,sv,c in nhw if CLS.get(hw)=='res' and hw in('residential','living_street')]
u=unary_union(shapely.buffer(shapely.simplify(res,0.0002),0.0011,quad_segs=1)); u=u.buffer(0.0012,quad_segs=1).buffer(-0.0016,quad_segs=1).simplify(0.0004)
ug=[Polygon(p.exterior) for p in (u.geoms if hasattr(u,'geoms') else [u]) if p.area*111.2**2*0.85>0.25]
U=unary_union(ug); pu=prep(U); uf=[]
for f in L['urban']['f']:
    for poly in f[-1]:
        g=Polygon(dec(poly[0])).buffer(0)
        if not pu.intersects(g): uf.append([[poly]])
for p in ug:
    e=epoly(p)
    if e: uf+=[[[x]] for x in e]
L['urban']['f']=uf
base['attr']='Iraq: © OpenStreetMap contributors (ODbL), December 2026: roads, rail, rivers, canals, lakes, marshes, and all streets close to the places. Coast: OpenStreetMap via geo-maps. Outside Iraq and governorate borders: Natural Earth (public domain).'
s=json.dumps(base,ensure_ascii=False,separators=(',',':')); open(W+'new/base.json','w').write(s)
print('total',len(s.encode())); print({k:(len(l['f']),len(json.dumps(l))) for k,l in L.items()})
