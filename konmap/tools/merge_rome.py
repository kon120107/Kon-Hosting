#!/usr/bin/env python3
"""Merge two Rome maps into one test city.

  python3 merge_rome.py <rome-ws city.json> [out dir, default ../cities/rome-merged]

Map 1 = cities/rome (research v1, the base). Map 2 = the web-search map (rome-ws).
A place both maps have becomes ONE place: map 1's record, plus `src:12`, `alt` (map 2's name, pin, blurb, when)
and `guide[id].g2` (map 2's guide). A place only in map 2 is added with `src:2` and id `w-<id>`; places only in
map 1 get `src:1`. Map 2's walks become one extra plan ("Map 2 walks"); its tours are added with a `w-` id.
Matching: same id, or same position (<250 m) with similar name, or a pair listed in MANUAL (checked by hand,
2 Dec 2026). The first match wins; a second map-2 place landing on the same map-1 place stays separate.
"""
import json, math, os, re, sys, unicodedata
HERE=os.path.dirname(os.path.abspath(__file__)); KM=os.path.join(HERE,'..')
A=json.load(open(os.path.join(KM,'cities/rome/city.json'),encoding='utf-8'))
B=json.load(open(sys.argv[1],encoding='utf-8'))
OUT=sys.argv[2] if len(sys.argv)>2 else os.path.join(KM,'cities/rome-merged')

# map-2 name starts -> map-1 name starts: same site seen from a different angle (hand-checked)
MANUAL=[("Palazzo Zuccari","Bibliotheca Hertziana"),("Sant'Agostino: dirty","Sant'Agostino: Death"),
 ("San Bartolomeo all’Isola","San Bartolomeo all'Isola"),("Vittoriano (Altare","Vittoriano: Terrazza"),
 ("Campidoglio and the marble","Capitoline Museums"),("Santa Sabina: the oldest","Santa Sabina: the devil"),
 ("Knights of Malta keyhole","Aventine keyhole"),("Piazza Augusto Imperatore","Mausoleum of Augustus")]

def norm(s):
    s=unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower()
    s=re.sub(r'\b(santa|san|santo|sant|st|saint|di|del|della|dei|delle|degli|dello|of|the|and|e|il|la|le|lo|basilica|chiesa|church|piazza|via|museo|museum|palazzo|villa|ponte|ex|rome|roma|dell|al|alla|a|in|nel)\b',' ',s)
    return set(w for w in re.findall(r'[a-z0-9]+',s) if len(w)>1)
def dist(a,b):
    la=math.radians((a['lat']+b['lat'])/2); return math.hypot((a['lat']-b['lat'])*111.2,(a['lon']-b['lon'])*111.32*math.cos(la))*1000
def sim(a,b):
    x,y=norm(a['name']),norm(b['name']); return len(x&y)/max(1,min(len(x),len(y))) if x and y else 0

SA=A['data']['sights']; SB=B['data']['sights']; byA={s['id']:s for s in SA}
manual={}
for wn,rn in MANUAL:
    w=[s for s in SB if s['name'].startswith(wn)]; r=[s for s in SA if s['name'].startswith(rn)]
    assert len(w)==1 and len(r)==1,(wn,rn,len(w),len(r)); manual[w[0]['id']]=r[0]['id']
# map-2 places that look like a match but are a different thing (hand-checked), or Kon wants both pins kept apart (piazza-brin, 580 m: to see which is right): they stay separate
NEVER={'galleria-sciarra','popolo','divus-julius','pincio-clock','piazza-brin'}
pair={}; taken=set(); how={}
def take(b,a,why):
    if a['id'] in taken or b['id'] in pair: return
    pair[b['id']]=a['id']; taken.add(a['id']); how[b['id']]=why
for b in SB:                                    # pass 1: hand-checked pairs, then identical ids
    if b['id'] in NEVER: continue
    if b['id'] in manual: take(b,byA[manual[b['id']]],'manual')
    elif b['id'] in byA: take(b,byA[b['id']],'same id')
for b in SB:                                    # pass 2: same position and similar name
    if b['id'] in NEVER or b['id'] in pair: continue
    best=None
    for a in SA:
        d=dist(a,b); sm=sim(a,b)
        if sm>=0.5 and d<250 and (best is None or (sm,-d)>(best[1],-best[2])): best=(a,sm,d)
    if best: take(b,best[0],'position+name')
idmap={}   # map-2 id -> id in the merged city
for b in SB: idmap[b['id']]=pair.get(b['id'],'w-'+b['id'])

sights=[]; guide=dict(A['guide'])
for a in SA:
    s=dict(a); s['src']=1; sights.append(s)
by={s['id']:s for s in sights}
gB=B['guide']
for b in SB:
    nid=idmap[b['id']]
    if b['id'] in pair:
        s=by[nid]; s['src']=12
        s['alt']={k:b[k] for k in ('id','name','lat','lon','blurb','when','q','pid','nv') if k in b}
        if b['id'] in gB: guide.setdefault(nid,{'t':s['name'],'l':'','p':[],'s':''})['g2']=gB[b['id']]
    else:
        s=dict(b); s['id']=nid; s['src']=2; sights.append(s)
        if b['id'] in gB: guide[nid]=gB[b['id']]

def mapstops(stops): 
    out=[]
    for x in stops:
        if isinstance(x,str):
            plus=x.endswith('+'); i=x.rstrip('+'); out.append(idmap.get(i,i)+('+' if plus else ''))
        elif isinstance(x,dict): y=dict(x); y['id']=idmap.get(x['id'],x['id']); out.append(y)
        else: out.append(x)
    return out
routes2=[]
for r in B['routes']:
    r=dict(r); r['id']='w'+r['id']; r['stops']=mapstops(r['stops']); routes2.append(r)
tours2=[]
for t in B['tours']:
    t=dict(t); t['id']='w-'+t['id']; t['set']='2'; t['stops']=mapstops(t.get('stops',[])); 
    if t.get('off'): t['off']=mapstops(t['off'])
    tours2.append(t)

C=json.loads(json.dumps(A))
C['meta']={'id':'rome-merged','name':'Rome (merged test)','engine':A['meta']['engine'],'source':'kon','updated':'2026-12-02'}
C['cfg']=dict(A['cfg']); C['cfg']['baseFile']='../rome/'+A['cfg']['baseFile']; C['cfg']['reportsFile']='../rome/'+A['cfg']['reportsFile']
C['cc']['slug']='rome-merged'; C['cc']['name']='Rome'; C['cc']['srcMark']='M'   # letter on pins: M = in research 2, M! = only in research 2
C['data']['sights']=sights; C['guide']=guide
C['routes']=A['routes']                        # the area walks stay map 1's; map 2's walks are a plan below
C['tours']=A['tours']+tours2
C['plans']=A['plans']+[{'id':'w2','set':'2','name':'Research 2 walks','short':'Research 2','note':'The ten walks from the web-search research, with every place they pass.','routes':routes2}]
os.makedirs(OUT,exist_ok=True)
json.dump(C,open(os.path.join(OUT,'city.json'),'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))

# report
both=[s for s in sights if s['src']==12]; far=[s for s in both if dist(s,s['alt'])>12]
print('map 1 places',len(SA),'| map 2 places',len(SB),'| shared',len(both),'| only 1',sum(1 for s in sights if s['src']==1),'| only 2',sum(1 for s in sights if s['src']==2),'| total',len(sights))
print('shared with pins >12 m apart (joined by a line):',len(far),'; <=12 m (single pin):',len(both)-len(far))
print('matched by:',{k:list(how.values()).count(k) for k in set(how.values())})
print('map-2 places left separate that sit <60 m from a map-1 place:',[b['name'] for b in SB if b['id'] not in pair and any(dist(a,b)<60 for a in SA)])
print('largest gaps (m):',sorted([(round(dist(s,s['alt'])),s['name'][:30]) for s in both],reverse=True)[:6])
