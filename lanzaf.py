import json,subprocess as S,sys
T=json.load(open('tl.json'));t=[]
for l in T['I']: t.append(round(l['t']+min(l['d']*.6,.9),2))
if len(sys.argv)>1: t=[float(x) for x in sys.argv[1:]]
else: t=[0.8]+t[1::3]+[b['t']+1.4 for b in T['BUY'][::4]]+[T['X']['todo']+x for x in(.8,1.6,3)]+[T['X']['eti']+3,T['X']['resto']+1.5,T['X']['fin']+2]
t=sorted(t);n=max(1,min(8,len(t)//12));G=[t[i::n] for i in range(n)];json.dump(G,open('/tmp/fotos.json','w'))
json.dump([{"x":"export RES=720 SS=1 DB=-DBORR NP=4 OMP=1; . ./prep_r.sh; python3 fot.py buy3.py "+" ".join(str(round(x,2)) for x in g)+"; bash cifra.sh","o":f"glob-b3f0100-{i}"} for i,g in enumerate(G)],open('lote.json','w'));print(n,len(t))
