import json, sys, numpy as np
sys.path.insert(0,'.')
from scipy import ndimage
from matplotlib.path import Path
from shapely.geometry import Polygon, MultiPolygon, box, LineString
from shapely.ops import unary_union, nearest_points
import new_areas as N
MAXD=float(sys.argv[1]) if len(sys.argv)>1 else 1200; THR=float(sys.argv[2]) if len(sys.argv)>2 else 40
old=json.load(open('areas_2dec.json'))
FIXED=['tridente','navona','campo','ghetto','trevi','veneto','monti','termini','esquilino','archeo','celio','aventino','caracalla','testaccio','trastevere','trastevere_e','borgo','prati']
areas=old['areas']+[dict(a) for a in N.A]+[dict(a) for a in N.FILL]
ids=[a['id'] for a in areas]; assert len(ids)==len(set(ids))
LA0,LA1,LO0,LO1=41.69,42.03,12.20,12.74; DLA,DLO=0.0008,0.0010
ny=int((LA1-LA0)/DLA); nx=int((LO1-LO0)/DLO)
yc=LA0+(np.arange(ny)+.5)*DLA; xc=LO0+(np.arange(nx)+.5)*DLO
XX,YY=np.meshgrid(xc,yc); pts=np.c_[XX.ravel(),YY.ravel()]
def ras(poly): return Path([(lo,la) for la,lo in poly]).contains_points(pts).reshape(ny,nx)
# street density
idx=json.load(open('idx.json')); cnt=np.zeros((ny,nx))
for p in idx.values():
    a=np.array(p); iy=((a[:,0]-LA0)/DLA).astype(int); ix=((a[:,1]-LO0)/DLO).astype(int)
    ok=(iy>=0)&(iy<ny)&(ix>=0)&(ix<nx); np.add.at(cnt,(iy[ok],ix[ok]),1)
dens=ndimage.uniform_filter(cnt,5)*25
urban=dens>=THR
urban=ndimage.binary_closing(urban,iterations=2)
# water
b=json.load(open('/home/claude/kon-hosting/konmap/cities/rome/base.json'))
def dec(r):
    x=r[0];y=r[1];o=[(x/1e5,y/1e5)]
    for i in range(2,len(r),2): x+=r[i];y+=r[i+1];o.append((x/1e5,y/1e5))
    return o
water=np.zeros((ny,nx),bool)
for f in b['layers']['water']['f']:
    for poly in f:
        r=poly[0] if isinstance(poly[0],list) else poly
        if len(r)>=8: water|=Path(dec(r)).contains_points(pts).reshape(ny,nx)
L=np.zeros((ny,nx),int); fixedm=np.zeros((ny,nx),bool)
for k,a in enumerate(areas,1):
    m=ras(a['poly'])
    if a['id'] in FIXED: fixedm|=m; continue
    L[(L==0)&m&~fixedm]=k
L[fixedm]=0
from skimage.graph import MCP_Geometric
from skimage.draw import line as dline
def barrier(layer, classes=None):
    m=np.zeros((ny,nx),bool)
    for f in b['layers'][layer]['f']:
        if layer=='streets':
            if f[1] not in classes: continue
            rings=f[2]
        elif layer=='rivers': rings=f[2]
        else: rings=[r for poly in f for r in (poly if isinstance(poly[0],list) else [poly])]
        for r in rings:
            p=dec(r)
            for (x0,y0),(x1,y1) in zip(p,p[1:]):
                r0=int((y0-LA0)/DLA);c0=int((x0-LO0)/DLO);r1=int((y1-LA0)/DLA);c1=int((x1-LO0)/DLO)
                rr,cc=dline(r0,c0,r1,c1); ok=(rr>=0)&(rr<ny)&(cc>=0)&(cc<nx); m[rr[ok],cc[ok]]=True
    return ndimage.binary_dilation(m,iterations=1)
COST=np.full((ny,nx),86.0)
for m,f in [(barrier('streets',{'pri'}),2.0),(barrier('rails_far'),2.9),(barrier('streets',{'mw'}),3.3),(barrier('rivers')|water,4.1)]:
    COST[m]=np.maximum(COST[m],86.0*f)
best=np.full((ny,nx),np.inf); lab=np.zeros((ny,nx),int)
for k in range(1,len(areas)+1):
    st=np.argwhere(L==k)
    if not len(st): continue
    mcp=MCP_Geometric(COST,fully_connected=True)
    cum,_=mcp.find_costs([tuple(x) for x in st],max_cumulative_cost=MAXD)
    upd=cum<best; best[upd]=cum[upd]; lab[upd]=k
grow=(L==0)&urban&~water&~fixedm&(best<=MAXD)
L2=L.copy(); L2[grow]=lab[grow]
np.save('L2.npy',L2); np.save('urban.npy',urban)
# vectorise
def cellsPoly(mask):
    rows=[]
    for y in range(ny):
        r=mask[y]; 
        if not r.any(): continue
        xs=np.flatnonzero(np.diff(np.r_[0,r.astype(int),0]))
        for s,e in zip(xs[::2],xs[1::2]): rows.append(box(LO0+s*DLO,LA0+y*DLA,LO0+e*DLO,LA0+(y+1)*DLA))
    return unary_union(rows)
fixedU=unary_union([Polygon([(lo,la) for la,lo in a['poly']]).buffer(0) for a in areas if a['id'] in FIXED])
taken=fixedU; outA=[]
for k,a in enumerate(areas,1):
    if a['id'] in FIXED: outA.append(a); continue
    g=cellsPoly(L2==k)
    sk=Polygon([(lo,la) for la,lo in a['poly']]).buffer(0)
    g=unary_union([g,sk]) if not g.is_empty else sk
    if a['id'] in ('idroscalo','ostia_ponente','ostia_centro','ostia_levante','fiumicino'): g=g.buffer(0.0016,join_style=1)
    g=g.buffer(0.0011,join_style=1).buffer(-0.0011,join_style=1).buffer(-0.0003,join_style=1).buffer(0.0003,join_style=1)
    def big(g):
        return max(g.geoms,key=lambda x:x.area) if isinstance(g,MultiPolygon) else g
    g=big(g.difference(taken).buffer(0))
    g=big(g.simplify(0.0003,preserve_topology=True).difference(taken).buffer(0))
    for _ in range(5):
        if not g.interiors: break
        hole=g.interiors[0]; p1,p2=nearest_points(hole,g.exterior)
        g=big(g.difference(LineString([p1,p2]).buffer(0.00005)).buffer(0))
    taken=unary_union([taken,g])
    a=dict(a); a['poly']=[[round(la,5),round(lo,5)] for lo,la in list(g.exterior.coords)[:-1]]
    a['_grow']=round(g.area/sk.area,2); outA.append(a)
    if g.interiors: print('HOLES LEFT',a['id'])
json.dump(outA,open('tess_out.json','w'))
print(len(outA),'areas; max pts',max(len(a['poly']) for a in outA))
for a in outA:
    if a.get('_grow',1)>2.5 or a.get('_grow',1)<0.5: print(a['id'],a['_grow'])
