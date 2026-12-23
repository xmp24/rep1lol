import json,sys,math
S='/home/claude/ag/sp/src/shorts/'
for k in sys.argv[1:]:
    g=json.load(open(f'{S}{k}.json'));d=json.load(open(f'{S}{k}_dur.json'));t=t1=0
    for m in g['msgs']: t+=m['antes'];t1=t+d[m['id']];t+=d[m['id']]+.06
    print(math.ceil((t1+.5)*60))
