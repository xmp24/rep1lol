"""trozos en 1440p: corta por planos; lanza_hd.py → l_*.json"""
import json
T=json.load(open('tl.json')); E=json.load(open('edl.json')); f=lambda x:round(x*30)
Q={'04','10','11','13','14','21'}; J=[]; TR=[]
g18=f(next(c[0] for s in T if s['k']=='18' for c in s['C'] if c[1]==['geiser']))
for z,s in enumerate(T[2:],2):
    k=s['k']; 
    if k in Q: continue
    a=f(s['t0']); b=f(T[z+1]['t0']) if z+1<len(T) else 36458
    P=[(a,b)]
    if k=='02': P=[(a,2413)]                # se queda en "It is ONE point!"
    if k=='18': P=[(g18,b)]
    if k=='08': P=[(a,10329),(10415,b)]      # el plano del medio es nuevo
    cu=sorted({f(c[0]) for c in s['C']})
    # fuera los trozos que el recorte quita
    for a,b in P:
        for p,q,_ in E['edl']:
            x,y=max(a,p),min(b,q)
            if x<y: TR.append((k,x,y,[c for c in cu if x<c<y]))
M=dict(arena=95,final=95,zonas=95,grada=95,noche=95); n={s['k']:s['n'] for s in T}; SEG=[]
for k,a,b,cu in TR:
    lim=M.get(n[k],150); p=a
    while b-p>lim*1.45:
        c=[x for x in cu if p+lim*.55<=x<=p+lim*1.35]; x=min(c,key=lambda v:abs(v-p-lim)) if c else p+lim; SEG.append((k,p,x)); p=x
    SEG.append((k,p,b))
# trozos muy cortos, juntos en la misma máquina
B=[];
for s in SEG:
    if B and sum(y-x for _,x,y in B[-1])+s[2]-s[1]<=M.get(n[s[0]],150)*1.2 and B[-1][0][0]==s[0]: B[-1].append(s)
    else: B.append([s])
V='ESC=.62 SF=16 timeout 2400 $PY mo.py'; G='2>&1 | grep -E "CUADRO|PLACA|rror|File|line" | tail -300'
for i,L in enumerate(B): J.append(dict(x='. ./prep.sh; '+'; '.join(f'{V} {k} fr r {a} {b} {G}' for k,a,b in L)+'; bash cifra.sh fr',o=f'us3-hv-{i}'))
json.dump(J,open('/tmp/us/l_hv.json','w')); json.dump(SEG,open('seg_v.json','w')); print(len(J),'trabajos',sum(b-a for _,a,b in SEG),'fotogramas',max(sum(y-x for _,x,y in L) for L in B),g18)
