# One-off, Iraq, 23 Dec 2026: driving time from Baghdad on the OSM road network (paths inside are from that session).
# Writes s.dr = [minutes, km, 1 if the last part is off the mapped roads]; shown when cfg.driveFrom is set.
import osmium,json,pickle,heapq
from math import radians,cos,hypot
import numpy as np
from scipy.spatial import cKDTree
SP={'motorway':95,'trunk':78,'primary':68,'secondary':55,'tertiary':45,'motorway_link':45,'trunk_link':45,'primary_link':40}
idx={};pt=[];adj=[]
def nid(n):
    if n.ref not in idx: idx[n.ref]=len(pt); pt.append((n.lat,n.lon)); adj.append([])
    return idx[n.ref]
def km(a,b): return hypot((a[0]-b[0])*111.2,(a[1]-b[1])*111.2*cos(radians((a[0]+b[0])/2)))
class H(osmium.SimpleHandler):
    def way(s,w):
        h=w.tags.get('highway')
        if h not in SP: return
        try: ns=[nid(n) for n in w.nodes]
        except osmium.InvalidLocationError: return
        ow=w.tags.get('oneway') in('yes','1','true') or h=='motorway' or w.tags.get('junction')=='roundabout'
        for a,b in zip(ns,ns[1:]):
            d=km(pt[a],pt[b]); t=d/SP[h]*60
            adj[a].append((b,t,d))
            # one-way kept only outbound; reverse allowed at a penalty (extract has gaps)
            adj[b].append((a,t*(3 if ow else 1),d))
H().apply_file('iraq-main.osm.pbf',locations=True)
P=np.array(pt); S=np.c_[P[:,0]*111.2,P[:,1]*111.2*0.845]; T=cKDTree(S)
def near(la,lo,k=1): return T.query([la*111.2,lo*111.2*0.845],k=k)
# main component from Baghdad
src=int(near(33.3283,44.4093)[1])
D=[1e9]*len(pt);K=[0]*len(pt);D[src]=0;q=[(0,src)]
while q:
    d,u=heapq.heappop(q)
    if d>D[u]: continue
    for v,t,k in adj[u]:
        if d+t<D[v]: D[v]=d+t;K[v]=K[u]+k;heapq.heappush(q,(D[v],v))
print(len(pt),'nodes; unreachable',sum(x>1e8 for x in D))
D=np.array(D);K=np.array(K); ok=np.where(D<1e8)[0]; T=cKDTree(S[ok])
pop=[('Karbala',32.6164,44.0325),('Najaf',31.996,44.3147),('Hilla',32.48,44.43),('Samarra',34.198,43.874),('Kut',32.5,45.82),('Nasiriyah',31.05,46.26),('Basra',30.51,47.82),('Ramadi',33.42,43.3),('Tikrit',34.6,43.68),('Rutba',33.037,40.288),('Amara',31.84,47.15),('Samawah',31.31,45.28),('Diwaniya',31.99,44.92),('Baqubah',33.75,44.64),('Haditha',34.14,42.38),('Khanaqin',34.35,45.39),('Fallujah',33.35,43.78),('Uruk',31.324,45.637),('Faw',29.975,48.47)]
def t(la,lo,off=22):
    # best of 12 nearest reachable nodes: driving + off-road leg (x1.3) at `off` km/h
    dd,ii=T.query([la*111.2,lo*111.2*0.845],k=40)
    b=min(((D[ok[i]]+x*1.3/off*60),K[ok[i]]+x*1.3,x) for x,i in zip(dd,ii)); return b
for n,a,b in pop: r=t(a,b); print(n,round(r[0]),'min',round(r[1]),'km')
pickle.dump((S[ok],D[ok],K[ok]),open('drive.pkl','wb'))

# --- apply
import pickle,json,re
from scipy.spatial import cKDTree
import statistics as st
S,D,K=pickle.load(open('/home/claude/work/drive.pkl','rb')); T=cKDTree(S)
def raw(la,lo,off=22):
    dd,ii=T.query([la*111.2,lo*111.2*0.845],k=60)
    return min((D[i]+x*1.3/off*60,K[i]+x*1.3,x) for x,i in zip(dd,ii))
def est(la,lo):
    t,k,x=raw(la,lo); m=15+1.12*t
    return m,k,x
def human(m):
    q=max(1,round(m/15)); h,r=divmod(q,4); return (f"{h} h" if h else "")+(" " if h and r else "")+(f"{r*15} min" if r else "")
def apply(d):
    for s in d['data']['sights']:
        m,k,x=est(s['lat'],s['lon']); s['dr']=[int(round(m/15)*15),int(round(k/5)*5)]
        if x>4: s['dr'].append(1)   # last part off the mapped roads
    return d
if __name__=='__main__':
    d=json.load(open('/home/claude/kon-hosting/konmap/cities/iraq/city.json')); apply(d)
    for s in d['data']['sights']:
        if s['main']: print(s['id'],s['name'][:22],human(s['dr'][0]),s['dr'][1],'km','off' if len(s['dr'])>2 else '',end=' | ')
