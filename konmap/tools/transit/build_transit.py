import json,pickle,numpy as np,math
from shapely.geometry import Point,LineString,box,Polygon
from shapely.ops import linemerge,unary_union
Z=pickle.load(open('zones.pkl','rb')); O=json.load(open('osm_transit.json')); D=json.load(open('pdf.json'))
keep=json.load(open('keep.json'))
BB=box(12.10,55.45,12.80,55.98)
# zones
zones={}
for z,g in Z.items():
    g=g.buffer(0.0006).buffer(-0.0006).intersection(BB).simplify(0.00025)
    if g.is_empty: continue
    zones[z]=g
adj={}
for a in zones:
    adj[a]=[]
    for b in zones:
        if a==b: continue
        inter=zones[a].buffer(0.0012).intersection(zones[b].buffer(0.0012))
        if inter.is_empty: continue
        L=inter.area/0.0024
        if L>0.004: adj[a].append(b)
def rings(g):
    out=[]
    for p in (g.geoms if g.geom_type=='MultiPolygon' else [g]):
        if p.area<3e-6: continue
        out.append([[round(y,5),round(x,5)] for x,y in p.exterior.coords])
    return out
ZOUT=[{'z':z,'polys':rings(g),'c':[round(g.representative_point().y,5),round(g.representative_point().x,5)]} for z,g in sorted(zones.items())]
# lines
LINES=[('M1','Metro M1','#008d41','m'),('M2','Metro M2','#ffc600','m'),('M3','Metro M3 City Ring','#e2001a','m'),('M4','Metro M4','#009cd3','m'),
 ('A','S-train A','#00a4eb','s'),('B','S-train B','#50ae30','s'),('Bx','S-train Bx','#adce6d','s'),('C','S-train C','#f68b1f','s'),('E','S-train E','#7670b3','s'),('F','S-train F','#fcc019','s'),('H','S-train H','#e63511','s'),
 ('910','Nærum line','#00214D','l'),('L','Light rail (Ring 3)','#32ac5c','l'),('RE','Regional & Coast line','#6b6f76','r')]
geo=O['geo']; LOUT=[]
for ref,name,col,kind in LINES:
    ws=set()
    for r in O['rels']:
        rr=(r['ref'] or '')
        if (ref=='RE' and r['route']=='train' and rr in ('RE40','RE50')) or rr==ref or (ref=='910' and rr=='910'):
            ws.update(r['ways'])
    segs=[LineString([(p[1],p[0]) for p in geo[str(w)]]) for w in ws if str(w) in geo and len(geo[str(w)])>1]
    if not segs: print('no geom',ref); continue
    m=linemerge(unary_union(segs)).intersection(BB).simplify(0.00006)
    parts=[m] if m.geom_type=='LineString' else [g for g in getattr(m,'geoms',[]) if g.geom_type=='LineString']
    LOUT.append({'id':ref,'n':name,'c':col,'k':kind,'p':[[[round(y,5),round(x,5)] for x,y in g.coords] for g in parts if g.length>0.0005]})
    print(ref,len(ws),len(parts),round(m.length,2))
# stations
Z1=set(x.replace('_',' ') for x in "Carlsberg Dybbølsbro Nordhavn Nørreport Vesterport Østerport Amagerbro Christianshavn Forum Gammel_Strand Islands_Brygge Kongens_Nytorv Lergravsparken Marmorkirken Orientkaj Rådhuspladsen Trianglen Enghave_Plads Frederiksberg_Allé Københavns_Hovedbanegård København_H".split())
Z2=set(x.replace('_',' ') for x in "Bispebjerg Danshøj Emdrup Flintholm Fuglebakken Grøndal Husum Islev Jyllingevej KB_Hallen Langgade København_Syd Nørrebro Peter_Bangs_Vej Ryparken Sjælør Svanemøllen Sydhavn Valby Vanløse Vigerslev_Allé Ålholm Aksel_Møllers_Have Fasanvej Frederiksberg Lindevang Poul_Henningsens_Plads Nuuks_Plads Nørrebros_Runddel Skjolds_Plads Vibenshus_Runddel".split())
BORD={'Dyssegård':[2,31],'Hellerup':[2,30],'Hvidovre':[2,32],'Åmarken':[2,33],'DR Byen':[1,3]}
RENAME={'Vibenhus Runddel':'Vibenshus Runddel','Københavns Hovedbanegård':'København H','Københavns Lufthavn Kastrup':'CPH Lufthavn','Nørgaardsvej':'Nørgårdsvej'}
dotOf={k[0]:k[2] for k in keep}
from shapely.geometry import Polygon as SP
pdfz=[]
import re
nums=[t for t in D['texts'] if re.fullmatch(r'\d{1,3}',t['t']) and t['h']>15]
for p in D['polys']:
    if p['kind']!='dark': continue
    gs=[SP(r).buffer(0) for r in p['rings'] if len(r)>=3]
    if not gs: continue
    g=unary_union(gs); zs=[int(t['t']) for t in nums if g.contains(Point(t['x'],t['y']))]
    if not zs:
        dd=sorted((g.distance(Point(t['x'],t['y'])),int(t['t'])) for t in nums)
        if dd[0][0]<60: zs=[dd[0][1]]
    if zs: pdfz.append((zs[0],g))
S={}
for s in O['st']:
    n=s['n']
    if not n: continue
    ll=s['ll']
    if not BB.contains(Point(ll[1],ll[0])): continue
    n2=RENAME.get(n,n)
    key=None
    for k,v in S.items():
        if k==n2 and abs(v['ll'][0]-ll[0])<0.006 and abs(v['ll'][1]-ll[1])<0.01: key=k
    if key: continue
    S[n2]={'n':n2,'ll':[round(ll[0],5),round(ll[1],5)],'osm':n}
import pickle as pk
from scipy.interpolate import RBFInterpolator
Pc,Gc=pk.load(open('ctrl.pkl','rb'))
ci=np.array(json.load(open('fit.json'))['ci'])
def f2(g): a,b=g[:,0],g[:,1]; return np.c_[np.ones_like(a),a,b,a*a,a*b,b*b]
inv=RBFInterpolator(Gc,Pc-f2(Gc)@ci,kernel='thin_plate_spline',smoothing=2)
def g2p(ll): g=np.array([ll]); return (f2(g)@ci+inv(g))[0]
out=[]
for n,s in S.items():
    pt=Point(s['ll'][1],s['ll'][0]); src='map'
    if n in BORD: z=BORD[n]; src='legend'
    elif n in Z1: z=[1]; src='legend'
    elif n in Z2: z=[2]; src='legend'
    elif s['osm'] in dotOf:
        d=Point(dotOf[s['osm']]); z=sorted({zz for zz,g in pdfz if g.distance(d)<3.2}); src='pdf'
        if not z: z=[min(pdfz,key=lambda t:t[1].distance(d))[0]]
    else:
        d=Point(*g2p(s['ll'])); z=sorted({zz for zz,g in pdfz if g.distance(d)<2.5})
        if not z: z=[min(pdfz,key=lambda t:t[1].distance(d))[0]]
        src='map~'
    out.append({'n':n,'ll':s['ll'],'z':z,'a':1 if src=='map~' else 0})
print(len(out),'stations', sum(o['a'] for o in out),'approx')
json.dump({'zones':ZOUT,'adj':adj,'lines':LOUT,'stations':out},open('transit-raw.json','w'),ensure_ascii=False)
for o in sorted(out,key=lambda o:o['n']):
    if len(o['z'])>1 or o['a']: print(o['n'],o['z'],'~' if o['a'] else '')
