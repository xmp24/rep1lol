# momentos.py CLAVES -> "N1-mx:t1,t2.." un instante por frase
import json,sys
S='/home/claude/pN/sp/src/shorts/';o=[]
for k in sys.argv[1:]:
    D=json.load(open(f'{S}{k}_dur.json'));t=0;q=[]
    for i,m in enumerate(json.load(open(f'{S}{k}.json'))['msgs']):
        t+=m['antes'];q.append(round(t+D[m['id']]*(.65 if i else .3),2));
        if i==0: q.append(round(t+D[m['id']]+.25,2))
        if k[:2]=='M_' and i in(1,2,3,4): q.append(round(t+D[m['id']]*.97,2))
        t+=D[m['id']]+.06
    if k[:2]=='M_': q=sorted(set([0,.9]+q))
    o.append(k.replace('_','-')+':'+','.join(map(str,q)))
print(' '.join(o))
