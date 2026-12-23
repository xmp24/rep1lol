# voces_log.py: pasa plan/marcas.txt (N task_id / una línea por frase: inicios de palabra | fin) a plan/bagas.json y bagas_palabras.json
import json
W='/home/claude/p120';B=json.load(open(W+'/plan/bagas.json'));P=json.load(open(W+'/plan/bagas_palabras.json'))
for blo in open(W+'/plan/marcas.txt').read().strip().split('\n\n'):
    c,*L=blo.split('\n');n,tid=c.split();ms=json.load(open(f'{W}/sp/src/shorts/s{n}.json'))['msgs'];assert len(L)==len(ms),(n,len(L),len(ms));F=[];Q=[]
    for m,l in zip(ms,L):
        a,b=l.split('|');t=[float(x) for x in a.split()];b=float(b);assert len(t)==len(m['texto'].split(' ')),(n,m['id'],m['texto']);F.append([t[0],min(t[0]+.3,t[1] if len(t)>1 else b),t[-1],b]);Q.append(t)
    B[n]=dict(task_id=tid,url=f'https://platform.r2.fish.audio/tasks/2026-12-23/{tid}.mp3',frases=F);P[n]=Q;print(n,'ok')
json.dump(B,open(W+'/plan/bagas.json','w'));json.dump(P,open(W+'/plan/bagas_palabras.json','w'))
