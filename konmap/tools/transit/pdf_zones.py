import pymupdf, json, re
d=pymupdf.open('/mnt/user-data/uploads/52ba3eb0-COLOURBOX73818650.pdf'); p=d[0]
DARK=(0.4538,0.56,0.7866)
def close(a,b): return a and all(abs(x-y)<0.01 for x,y in zip(a,b))
polys=[]
for dr in p.get_drawings():
    f=dr.get('fill')
    if not f: continue
    kind='dark' if close(f,DARK) else ('mid' if close(f,(0.6824,0.7541,0.8957)) else ('light' if close(f,(0.7929,0.8431,0.9387)) else None))
    if not kind: continue
    # build rings from items
    rings=[];cur=[]
    for it in dr['items']:
        if it[0]=='l': a,b=it[1],it[2]
        elif it[0]=='c': a,b=it[1],it[4]
        elif it[0]=='re':
            r=it[1]; rings.append([(r.x0,r.y0),(r.x1,r.y0),(r.x1,r.y1),(r.x0,r.y1)]); continue
        else: continue
        if cur and (abs(cur[-1][0]-a.x)>0.5 or abs(cur[-1][1]-a.y)>0.5): rings.append(cur); cur=[]
        if not cur: cur=[(a.x,a.y)]
        if it[0]=='c':  # sample bezier
            p0,p1,p2,p3=it[1],it[2],it[3],it[4]
            for k in range(1,6):
                t=k/5; x=(1-t)**3*p0.x+3*(1-t)**2*t*p1.x+3*(1-t)*t*t*p2.x+t**3*p3.x; y=(1-t)**3*p0.y+3*(1-t)**2*t*p1.y+3*(1-t)*t*t*p2.y+t**3*p3.y; cur.append((x,y))
        else: cur.append((b.x,b.y))
    if cur: rings.append(cur)
    polys.append(dict(kind=kind,rings=rings,rect=list(dr['rect'])))
words=p.get_text('words')  # x0,y0,x1,y1,word,...
texts=[dict(t=w[4],x=(w[0]+w[2])/2,y=(w[1]+w[3])/2,h=w[3]-w[1]) for w in words]
# station dots: white fill + dark stroke circles
dots=[]
for dr in p.get_drawings():
    f=dr.get('fill'); c=dr.get('color')
    if f and close(f,(1,1,1)) and c and c[0]<0.2:
        r=dr['rect']
        if r.width<15 and r.height<15: dots.append([(r.x0+r.x1)/2,(r.y0+r.y1)/2])
json.dump(dict(polys=polys,texts=texts,dots=dots),open('pdf.json','w'))
print(len(polys),len(texts),len(dots))
import collections;print(collections.Counter(x['kind'] for x in polys))
nums=[t for t in texts if re.fullmatch(r'\d{1,3}',t['t'])]; print(len(nums), sorted(set(round(t['h']) for t in nums)))
