# junta_voz.py M_es -> monta las líneas finales desde sus tomas
import json,sys,shutil,os
S='/home/claude/pN/sp/src/shorts/';P='/home/claude/pN/sp/public/shorts/'
for K in sys.argv[1:]:
    D={};A={};os.makedirs(P+K,exist_ok=True)
    for i,src,o in json.load(open(S+K+'_cfg.json'))['origenes']: shutil.copy(f'{P}{src}/{o}.wav',f'{P}{K}/{i}.wav');D[i]=json.load(open(f'{S}{src}_dur.json'))[o];A[i]=json.load(open(f'{S}{src}_pal.json'))[o]
    json.dump(D,open(f'{S}{K}_dur.json','w'));json.dump(A,open(f'{S}{K}_pal.json','w'));print(K,round(sum(D.values()),2))
