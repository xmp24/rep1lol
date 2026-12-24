import json,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
"""Reparte los fotogramas por coste entre los trabajos."""
c=json.load(open('ghost/job.json'));N=20;i=int(sys.argv[1])
BL=dict(A=(0,173,1.),B=(169,290,1.),C=(286,518,1.),D=(514,629,1.),E=(625,695,1.),F=(691,824,1.),G=(820,885,1.),H=(882,957,1.),I=(954,1278,1.))
L=[]
for b,(a,z,w) in BL.items():
    if b in c.get('blocks','ABCDEFGHI'):
        for f in range(a,z):
            if f%c['step']==0 and (not c.get('ranges') or any(q[0]==b and q[1]<=f<=q[2] for q in c['ranges'])): L.append((b,f,w))
T=sum(x[2] for x in L);s=0;o=[]
for b,f,w in L:
    if int(min(N-1,s/T*N))==i: o.append((b,f))
    s+=w
ch=c.get('chunk',45)
for k in range(0,len(o),ch): print(','.join(f'{b}#{f}-{f}' for b,f in o[k:k+ch]))
