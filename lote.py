"""lote.py CORTO [WxHxSP] [cuadros] → /dev/shm/n3/CORTO.json"""
import sys,json
from linea import L
k=sys.argv[1]; R=sys.argv[2] if len(sys.argv)>2 else '864x1536x8'; n=int(sys.argv[3]) if len(sys.argv)>3 else 36; N=L(k).N; J=[]
for i,a in enumerate(range(0,N,n)): J.append(dict(x=f'. ./prep.sh; timeout 3000 $PY escena.py {k} {R} fr r {a} {min(N,a+n)} 2>&1 | grep -E "CUADRO|rror:|File|line" | tail -60; bash cifra.sh fr',o=f'n3f-{k}-{i}'))
json.dump(J,open(f'/dev/shm/n3/{k}.json','w')); print(len(J))
