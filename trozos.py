"""trozos.py TAG escenas… → trozos finales cortados por planos (ESC .8, SF 20); escribe /tmp/us/l_TAG.json y lista.json"""
import json,sys,math
T=json.load(open('tl.json')); tag=sys.argv[1]; K=sys.argv[2:] or [s['k'] for s in T]; J=[]; PU={'00':2.6,'01':2.6,'24':2.8}; MAX=float(__import__('os').environ.get('MAX','560'))
up=lambda x:math.ceil(x*30-1e-6)
for i,s in enumerate(T):
    if s['k'] not in K: continue
    c=PU.get(s['k'],1.3); fin=up(T[i+1]['t0']) if i+1<len(T) else round(s['t1']*30); C=[up(a) for a,_ in s['C']]; C[0]=up(s['t0']); C.append(fin); a=C[0]; q=0
    for j in range(len(C)-1):
        w=62+(C[j+1]-C[j])*c
        if q and q+w>MAX: J.append((s['k'],a,C[j],q)); a=C[j]; q=0
        q+=w
    J.append((s['k'],a,fin,q))
json.dump([dict(x=f'. ./prep.sh; ESC=.8 SF=20 $PY mo.py {k} fr r {a} {b} 2>&1 | grep -E "CUADRO|PLACA|rror|File|line" | tail -400; bash cifra.sh fr',o=f'us3-{tag}-{i}') for i,(k,a,b,q) in enumerate(J)],open(f'/tmp/us/l_{tag}.json','w'))
print(len(J),'trozos',round(sum(q for *_,q in J)/3600,1),'h máquina; mayor',round(max(q for *_,q in J)/60,1),'min')
