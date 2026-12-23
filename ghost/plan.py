import json,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import ritmo
"""Reparte los fotogramas por coste entre los trabajos."""
c=json.load(open('ghost/job.json'));N=20;i=int(sys.argv[1])
BL={b:ritmo.fr(b)+(w,) for b,w in(('A',1.0),('B',.95),('C',.95),('D',1.0))};L=[]
for b,(a,z,w) in BL.items():
    if b in c.get('blocks','ABCD'):
        for f in range(a,z):
            if f%c['step']==0 and (not c.get('ranges') or any(q[0]==b and q[1]<=f<=q[2] for q in c['ranges'])): L.append((b,f,w))
T=sum(x[2] for x in L);s=0;o=[]
for b,f,w in L:
    if int(min(N-1,s/T*N))==i: o.append((b,f))
    s+=w
ch=c.get('chunk',45)
for k in range(0,len(o),ch): print(','.join(f'{b}#{f}-{f}' for b,f in o[k:k+ch]))
