import json,numpy as np
D=json.load(open('pdf.json')); O=json.load(open('osm_transit.json'))
dots=np.array(D['dots'])
seen={};S=[]
for s in O['st']:
    k=(s['n'],round(s['ll'][0],3),round(s['ll'][1],3))
    if s['n'] and k not in seen: seen[k]=1; S.append(s)
G_all=np.array([s['ll'] for s in S])
exec(open('geo.py').read().split("print(len(pts))")[0])
P0=np.array([[p[1],p[2]] for p in pts]); G0=np.array([[p[3],p[4]] for p in pts])
# inverse fit: geo -> pdf
def feats(g,deg): a,b=g[:,0],g[:,1]; return np.c_[np.ones_like(a),a,b] if deg==1 else np.c_[np.ones_like(a),a,b,a*a,a*b,b*b]
c,*_=np.linalg.lstsq(feats(G0,1),P0,rcond=None)
pdeg=1
for it,(deg,thr) in enumerate([(1,40),(1,25),(2,18),(2,12),(2,10)]):
    pred=feats(G_all,pdeg)@c
    dd=np.hypot(pred[:,None,0]-dots[None,:,0],pred[:,None,1]-dots[None,:,1])
    j=dd.argmin(1); m=dd[np.arange(len(S)),j]
    ok=m<thr
    # unique dots
    used={}
    for i in np.argsort(m):
        if ok[i]:
            if j[i] in used: ok[i]=False
            else: used[j[i]]=i
    c,*_=np.linalg.lstsq(feats(G_all[ok],deg),dots[j[ok]],rcond=None)
    pdeg=deg;print(it,deg,ok.sum(),'median px',round(float(np.median(m[ok])),1))
# pdf units per metre approx
J=np.array([[c[1][0],c[2][0]],[c[1][1],c[2][1]]])
print('px per deg', c[1],c[2])
# now forward fit pdf->geo with matched
Gm=G_all[ok]; Pm=dots[j[ok]]
def fp(P,deg): x,y=P[:,0],P[:,1]; return np.c_[np.ones_like(x),x,y,x*x,x*y,y*y]
cf,*_=np.linalg.lstsq(fp(Pm,2),Gm,rcond=None)
r=fp(Pm,2)@cf-Gm; mm=np.hypot(r[:,0]*111000,r[:,1]*63000)
print('pdf->geo rms m',round(float(np.sqrt((mm**2).mean()))),'p90',round(float(np.percentile(mm,90))))
json.dump(dict(cf=cf.tolist(),ci=c.tolist(),match=[[S[i]['n'],S[i]['ll'],dots[j[i]].tolist()] for i in np.where(ok)[0]]),open('fit.json','w'))
