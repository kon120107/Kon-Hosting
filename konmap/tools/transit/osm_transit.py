import osmium, json, collections
PBF='/mnt/user-data/uploads/Copenhagen_osm.pbf'
rels=[]; wayneed=set()
class R(osmium.SimpleHandler):
    def relation(self,r):
        t=r.tags
        if t.get('type')=='route' and t.get('route') in ('train','subway','light_rail','tram'):
            ws=[m.ref for m in r.members if m.type=='w' and m.role in ('','forward','backward')]
            rels.append(dict(id=r.id,route=t.get('route'),ref=t.get('ref'),name=t.get('name'),op=t.get('operator'),net=t.get('network'),col=t.get('colour'),ways=ws))
            wayneed.update(ws)
R().apply_file(PBF)
geo={}; st=[]
class W(osmium.SimpleHandler):
    def node(self,n):
        t=n.tags
        if t.get('railway') in ('station','halt') or (t.get('public_transport')=='station' and (t.get('train')=='yes' or t.get('subway')=='yes' or t.get('light_rail')=='yes')):
            st.append(dict(n=t.get('name'),ll=[round(n.location.lat,6),round(n.location.lon,6)],st=t.get('station'),rw=t.get('railway'),net=t.get('network'),zone=t.get('zone') or t.get('ref:zone')))
    def way(self,w):
        if w.id in wayneed:
            try: geo[w.id]=[(round(n.lat,6),round(n.lon,6)) for n in w.nodes]
            except osmium.InvalidLocationError: pass
W().apply_file(PBF,locations=True)
json.dump(dict(rels=rels,geo={str(k):v for k,v in geo.items()},st=st),open('osm_transit.json','w'))
print(len(rels),'routes',len(st),'stations')
for r in rels: print(r['route'],r['ref'],r['name'],r['col'],len(r['ways']))
