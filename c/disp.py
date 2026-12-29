"""lista cuadros de planos cuyos fondos ya están y no se han visto"""
import json,os,sys
P=json.load(open('plan.json')); V=set(json.load(open('vistos.json'))) if os.path.exists('vistos.json') else set(); o=[]; mx=int(sys.argv[1])
for e in P['esc']:
    if e['k']!='set': continue
    L=e['planos']
    for j,p in enumerate(L):
        if p[1] in'VA':
            k=j
            while L[k][4] and L[k-1][1]=='A': k-=1
            nm=p[2].replace(':','_'); fr=[p[0]+int((min(p[5],p[0]+78)-p[0])*q) for q in(.15,.6)]; fr=[f for f in fr if os.path.exists(f'../as/s/{nm}_{f-L[k][0]:04d}.npz')]; ids=[f'{p[2]}{f}' for f in fr]
        else: f=min(p[5]-3,p[0]+min(75,int((p[5]-p[0])*.6))); fr=[f] if os.path.exists(f"../as/s/{p[2].replace(':','_')}_{p[1]}.npz") else []; ids=[f'{p[2]}.{p[1]}.{j}']
        for f,i in zip(fr,ids):
            if i not in V and len(o)<mx: o.append(f); V.add(i)
json.dump(sorted(V),open('vistos.json','w')); print(*o)
