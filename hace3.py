import json,importlib.util,hashlib,sys
L=[];EV=[];sig=None
for ln in open('guion3.txt'):
    ln=ln.rstrip('\n')
    if not ln.strip(): continue
    if ln[0] in '@!':
        p=ln[1:].split(' ',1);EV.append(dict(k=ln[0]+p[0],a=p[1] if len(p)>1 else '',n=len(L)))   # n: linea siguiente
    else:
        c,to,tx=ln.split('|');j=tx[0]=='<';L.append(dict(id=f'd{len(L):03d}',c=c,to=to,tx=tx.lstrip('<'),j=j))
_V={}
for l in json.load(open('/home/claude/rec/buy3/g3.json'))['L']: _V.setdefault((l['c'],l['tx']),[]).append(l['id'])
_n=0;NUE=[]
for l in L:
    q=_V.get((l['c'],l['tx']))
    if q: l['id']=q.pop(0) if len(q)>1 else q[0]
    else: l['id']='x'+__import__('hashlib').md5((l['c']+l['tx']).encode()).hexdigest()[:6];NUE.append(l)
print('nuevas',[(l['id'],l['c'],l['tx']) for l in NUE])
json.dump(dict(L=L,EV=EV),open('g3.json','w'),ensure_ascii=False)
