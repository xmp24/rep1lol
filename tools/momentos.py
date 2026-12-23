import json,sys
S='/home/claude/ag/sp/src/shorts/';o=[]
for k in sys.argv[1:]:
    D=json.load(open(f'{S}{k}_dur.json'));t=0;q=[.05]
    for m in json.load(open(f'{S}{k}.json'))['msgs']:
        i=m['id'];t+=m['antes'];q.append(round(t+D[i]*.6,2))
        if k[0]=='A' and i in('b3','d1'): q.append(round(t+D[i]*.93,2))
        t+=D[i]+.06
    q.append(round(t+.35,2));o.append(k.replace('_','-')+':'+','.join(map(str,q)))
print(' '.join(o))
