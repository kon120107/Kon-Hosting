import json,numpy as np
D=json.load(open('pdf.json')); O=json.load(open('osm_transit.json'))
osm={}
for s in O['st']:
    if s['n']: osm.setdefault(s['n'],s['ll'])
names=['Hellerup','Lyngby','Ballerup','Glostrup','Hundige','Holte','Vedbæk','Kastrup','Tårnby','Ørestad','Vestamager','Valby','Hvidovre','Rødovre','Brøndbyøster','Albertslund','Taastrup','Måløv','Farum','Værløse','Bagsværd','Klampenborg','Skodsborg','Roskilde','Køge','Hillerød','Helsingør','Ishøj','Greve','Avedøre','Friheden','Herlev','Skovlunde','Virum','Sorgenfri','Gentofte','Charlottenlund','Ordrup','Nærum','Jægersborg','Buddinge','Hareskov','Vangede','Kildebakke','Stengården','Malmparken','Vallensbæk','Karlslunde','Solrød','Birkerød','Allerød','Rungsted','Humlebæk','Espergærde','Snekkersten','Nivå','Kokkedal','Hedehusene','Trekroner','Stenløse','Ølstykke','Frederikssund','Kildedal','Veksø']
dots=np.array(D['dots'])
pts=[]
for n in names:
    ts=[t for t in D['texts'] if t['t']==n]
    cand=[k for k in osm if k==n or k.startswith(n+' St') or k==n+' Station' or k.split(' ')[0]==n]
    if len(ts)!=1 or not cand: print('skip',n,len(ts),cand[:3]); continue
    t=ts[0]; dd=np.hypot(dots[:,0]-t['x'],dots[:,1]-t['y']); j=dd.argmin()
    if dd[j]>40: print('far',n,dd[j]); continue
    ll=osm[n] if n in osm else osm[cand[0]]
    pts.append((n,dots[j][0],dots[j][1],ll[0],ll[1]))
print(len(pts))
P=np.array([[p[1],p[2]] for p in pts]); G=np.array([[p[3],p[4]] for p in pts])
def fit(P,G,deg):
    x,y=P[:,0],P[:,1]
    A=np.c_[np.ones_like(x),x,y] if deg==1 else np.c_[np.ones_like(x),x,y,x*x,x*y,y*y]
    c,*_=np.linalg.lstsq(A,G,rcond=None); return c,A
for it in range(3):
    c,A=fit(P,G,2); r=A@c-G; m=np.hypot(r[:,0]*111000,r[:,1]*63000)
    print('rms m',round(float(np.sqrt((m**2).mean()))),'max',round(float(m.max())),pts[int(m.argmax())][0])
    keep=m<max(600,3*np.median(m)); P,G=P[keep],G[keep]; pts=[p for p,k in zip(pts,keep) if k]
json.dump(dict(c=c.tolist()),open('fit.json','w'))
for p,mm in zip(pts,m[keep] if len(m)==len(keep) else m): pass
