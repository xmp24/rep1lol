import json,hashlib,importlib.util as u
AC=dict(JP='Japanese',US='American',ES='Spanish',CL='Chilean',PE='Peruvian',EG='Egyptian',GB='British',AU='Australian',CA='Canadian',FR='French',IT='Italian',RU='Russian',PK='Pakistani',NO='Norwegian',PL='Polish',VA='Italian')
import guion as g
old={}
for l in json.load(open('../swap/lineas.json'))['L']: old.setdefault((l['c'],l['tx']),[]).append(l['id'])
old[('VN','A tree.')]=old[('ID','A tree.')]
L=[];Q=[];n=0
for k,r in enumerate(g.R):
    for c,t,x,a in r[3]:
        o=old.get((c,x))
        if o: i=o.pop(0)
        else: i=f'sy{n:02d}';n+=1;Q.append(dict(id=i,c=c,t=t,tx=x,v=g.V[c]))
        L.append(dict(id=i,r=k,c=c,to=t,tx=x,a=a))
json.dump(dict(L=L,R=[r[:3] for r in g.R]),open('lineas.json','w'),ensure_ascii=False)
Q.sort(key=lambda x:x['c']!='N');K=list(dict.fromkeys(q['v'] for q in Q));q1=[q for q in Q if K.index(q['v'])<8];q2=[q for q in Q if K.index(q['v'])>=8]
for nm,q in(('sy1',q1),('sy2',q2)):
    q.sort(key=lambda l:K.index(l['v']));k=list(dict.fromkeys(l['v'] for l in q));T=' [long pause]\n'.join(f"<|speaker:{k.index(l['v'])}|>[{l['t']}{'' if l['c']=='N' else ', '+AC[l['c']]+' accent'}] {l['tx']}" for l in q);json.dump(q,open(f'/home/claude/tts/{nm}.json','w'));print(json.dumps(k));print(T)
