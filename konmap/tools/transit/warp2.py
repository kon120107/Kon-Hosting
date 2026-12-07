import json,numpy as np,re,unicodedata
from scipy.interpolate import RBFInterpolator
from shapely.geometry import Polygon,Point,MultiPolygon
from shapely.ops import unary_union
F=json.load(open('fit.json')); D=json.load(open('pdf.json')); O=json.load(open('osm_transit.json'))
cf=np.array(F['cf'])
def pdf2geo_poly(P): x,y=P[:,0],P[:,1]; return np.c_[np.ones_like(x),x,y,x*x,x*y,y*y]@cf
L_ST=set()
for r in O['rels']:
    pass
texts=D['texts']
def norm(s): return unicodedata.normalize('NFC',s).lower()
keep=[]
CORE=(1700,1080,1830,1240)  # rough pdf box of zones 1-2 area
for n,ll,dot in F['match']:
    if n in ('Lundtofte','Fortunbyen','Anker Engelunds Vej - DTU') or 'Letbane' in n: continue
    x,y=dot
    incore=CORE[0]<x<CORE[2] and CORE[1]<y<CORE[3]
    w=norm({'Københavns Lufthavn Kastrup':'CPH','Nørgaardsvej':'Nørgårdsvej'}.get(n,n).split(' ')[0])
    near=[t for t in texts if norm(t['t']).startswith(w[:5]) and abs(t['x']-x)<70 and abs(t['y']-y)<70]
    LEG={'Islev','Jyllingevej','Husum'}
    if near or incore or n in LEG: keep.append((n,ll,dot))
    else: print('drop',n)
print(len(keep),'of',len(F['match']))
P=np.array([k[2] for k in keep]); G=np.array([k[1] for k in keep])
rbf=RBFInterpolator(P,G-pdf2geo_poly(P),kernel='thin_plate_spline',smoothing=2)
def warp(Q): Q=np.asarray(Q,float); return pdf2geo_poly(Q)+rbf(Q)
json.dump(keep,open('keep.json','w'))
import pickle; pickle.dump((P,G),open('ctrl.pkl','wb'))
# zones
P2=[]
for p in D['polys']:
    gs=[Polygon(r).buffer(0) for r in p['rings'] if len(r)>=3]
    if gs and p['kind']=='dark': P2.append(unary_union(gs))
nums=[t for t in texts if re.fullmatch(r'\d{1,3}',t['t']) and t['h']>15]
zp={}
for g in P2:
    zs=[int(t['t']) for t in nums if g.contains(Point(t['x'],t['y']))]
    if not zs:
        # nearest label within 60
        dd=sorted((g.distance(Point(t['x'],t['y'])),int(t['t'])) for t in nums)
        if dd[0][0]<60: zs=[dd[0][1]]
        else: continue
    zp.setdefault(zs[0],[]).append(g)
print(sorted(zp))
def wpoly(g):
    out=[]
    for pg in (g.geoms if g.geom_type=='MultiPolygon' else [g]):
        ext=np.array(pg.exterior.coords)
        # densify
        dens=[]
        for a,b in zip(ext[:-1],ext[1:]):
            n=max(1,int(np.hypot(*(b-a))/3)); dens+= [a+(b-a)*k/n for k in range(n)]
        W=warp(np.array(dens))
        out.append(Polygon([(q[1],q[0]) for q in W]).buffer(0))   # lon,lat
    return unary_union(out)
Z={z:wpoly(unary_union(gs)) for z,gs in zp.items()}
import pickle; pickle.dump(Z,open('zones.pkl','wb'))
# station check vs pdf-space zone
for n,ll,dot in keep:
    pz=[z for z,gs in zp.items() if any(g.buffer(1.5).contains(Point(dot)) for g in gs)]
    gz=[z for z,g in Z.items() if g.buffer(0.0008).contains(Point(ll[1],ll[0]))]
    if set(pz)!=set(gz): print(n,'pdf',pz,'geo',gz)
