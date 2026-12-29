"""lote.py TAG "h 00:0-9 01" "r 05:900-990" … → cada argumento es una máquina; h un fotograma por plano, f tiempos, r fotogramas a mp4"""
import sys,json,os
e=os.environ.get; tag=sys.argv[1]; J=[]
for i,a in enumerate(sys.argv[2:]):
    w=a.split(); m=w[0]; X=[]
    for s in w[1:]: k,_,r=s.partition(':'); X.append(f'ESC={e("ESC",".5")} SF={e("SF","8")} U={e("U",".6")} $PY mo.py {k} fr {m} {r.replace("-"," ").replace(","," ")} 2>&1 | grep -E "CUADRO|PLACA|rror|File|line" | tail -120')
    J.append(dict(x='. ./prep.sh; '+'; '.join(X)+'; bash cifra.sh fr',o=f'us3-{tag}-{i}'))
json.dump(J,open('/tmp/us/l_'+tag+'.json','w')); print(len(J))
