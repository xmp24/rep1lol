"""lote.py TAG h escena[:a-b] …  → lote de pruebas (un fotograma por plano)"""
import sys,json,os
tag=sys.argv[1]; J=[]
for i,a in enumerate(sys.argv[2:]):
    k,_,r=a.partition(':'); x=r.replace('-',' '); m='h' if not r.startswith('f') else 'f'; x=x.lstrip('f').replace(',',' ')
    J.append(dict(x=f'. ./prep.sh; ESC={os.environ.get("ESC",".5")} SF={os.environ.get("SF",12)} SV={os.environ.get("SV",6)} U={os.environ.get("U",".6")} $PY mo.py {k} fr {m} {x} 2>&1 | grep -E "CUADRO|rror|File|line" | tail -70; bash cifra.sh fr',o=f'us3-{tag}-{i}'))
json.dump(J,open('/tmp/us/l_'+tag+'.json','w')); print(len(J))
