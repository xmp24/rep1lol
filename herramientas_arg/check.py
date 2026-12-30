import json,re,sys
from guion import G,A
R='/home/claude/r1/src/'; P=json.load(open(R+'emx_geo.json'))['P']
cur=None; dead=set(); by={}
for w,e,x,o in G:
    if 'r' in o: cur=o['r']; by[cur]=[]
    for c in re.findall(r'\{(\w\w)\}',x):
        assert c not in dead,c; assert P[c]['a']<A[cur][2],(c,P[c]['a'],cur); dead.add(c); by[cur].append(c)
ks=list(A); assert list(by)==ks; assert [A[k][2] for k in ks]==sorted(A[k][2] for k in ks)
n=195
for k in ks:
    must={c for c in P if c not in dead or c in by[k]}
    acc=set(sum([by[q] for q in ks[:ks.index(k)+1]],[]))
    miss=[c for c in P if P[c]['a']<A[k][2] and c not in acc]; assert not miss,(k,miss)
    n-=len(by[k]); 
    nx=min((P[c]['a'],c) for c in P if c not in acc); print(k,A[k][2],len(by[k]),'quedan',n,'siguiente',nx, nx[0]-A[k][2])
print([ (c,P[c]['a']) for c in P if P[c]['a']>2.6e6])
s=lambda x:re.sub(r'<[^>]*>|\{..\}|\[..\]','',x)
print('palabras N',sum(len(s(g[2]).split()) for g in G if g[0]=='N'),'otros',sum(len(s(g[2]).split()) for g in G if g[0]!='N'),'lineas',len(G),{g[0] for g in G})
T=json.load(open(R+'emx_tl.json'))['L']; print('mx',sum(len(l['x'].split()) for l in T))
