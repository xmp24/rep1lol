import json
from guion import G
from voces import V,Q,EM
gr=[['jov','loc','jo2','cor','uru'],['ste','de','sem','jam','ser'],['luc','col','ind','nic','mex'],['adr','jav','por','kor','pab']]
m=[]
for n,vs in enumerate(gr):
    ids=[i for i,g in enumerate(G) if g[0]!='N' and Q[g[0]] in vs]; m.append(dict(k=f'q{n}',ids=ids))
    print(json.dumps([V[v] for v in vs])); print('\n'.join(f'<|speaker:{vs.index(Q[G[i][0]])}|>{EM[G[i][1]]} {G[i][2]}' for i in ids)); print()
json.dump(m,open('quo.json','w')); print(sum(len(x['ids']) for x in m))
