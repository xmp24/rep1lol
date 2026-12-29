import json,sys
P=json.load(open('plan.json')); a,b,n=map(int,sys.argv[1:4]); o=[]
for e in P['esc'][a:b]:
    if e['k']=='set': o+=[min(p[5]-4,p[0]+min(70,int((p[5]-p[0])*.6))) for p in e['planos']]
    else: o+=[int(e['ini']+(e['fin']-e['ini'])*q) for q in(.15,.4,.65,.88)]
k=max(1,len(o)/n); print(*[o[int(i*k)] for i in range(min(n,len(o)))])
