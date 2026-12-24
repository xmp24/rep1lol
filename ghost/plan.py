import json,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
"""Reparte los fotogramas por coste entre los trabajos."""
c=json.load(open('ghost/job.json'));N=20;i=int(sys.argv[1])
BL=dict(A=(0,144,1.),B=(141,532,1.),C=(528,679,.9),D=(675,1071,1.),E=(1068,1125,.6),F=(1122,1347,1.))
L=[]
for b,(a,z,w) in BL.items():
    if b in c.get('blocks','ABCDEF'):
        for f in range(a,z):
            if f%c['step']==0 and (not c.get('ranges') or any(q[0]==b and q[1]<=f<=q[2] for q in c['ranges'])): L.append((b,f,w))
T=sum(x[2] for x in L);s=0;o=[]
for b,f,w in L:
    if int(min(N-1,s/T*N))==i: o.append((b,f))
    s+=w
ch=c.get('chunk',45)
for k in range(0,len(o),ch): print(','.join(f'{b}#{f}-{f}' for b,f in o[k:k+ch]))
