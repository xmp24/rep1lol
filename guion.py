import json
t=json.load(open('/home/claude/his/py/tomas.json')); P={}
for k in('trato_n','trato_a','trato_b','trato_c','trato_d','trato_e'):
    for i,c,x in t[k]: P.setdefault((c,x),[]).append(i)
for k in P: P[k].sort()
S=open('/home/claude/his/guiones/trato.txt').read().split('\n'); E=[]; cur=None
for l in S:
    l=l.strip()
    if l.startswith('@esc '): cur=dict(m=l.split()[1],hud=l.split('hud=')[1].split()[0].replace('_',' '),L=[],cart=None); E.append(cur)
    elif l.startswith('@icon ') and cur: a=l.split(); cur['L'].append(('ico',a[2]))
    elif l.startswith('@fuera'): cur['L'].append(('fuera',''))
    elif l.startswith('@cartel '):
        s=l[8:]
        if cur['cart'] is None and cur['m'] not in('m00','m21','m22'): cur['cart']=s
        else: cur['L'].append(('fin',s))
    elif l and l[0] not in '@-=' and ':' in l:
        q,x=l.split(':',1); q=q.split(); c,mo=(q[0],q[1] if len(q)>1 else 'normal'); x=x.strip(); ids=P.get((c,x)); assert ids,(c,x); cur['L'].append((ids.pop(0) if len(ids)>1 else ids[0],'GB' if c=='UK' else c,mo,x))
E=[e for e in E if e['m'][0]=='m']
E[-1]['L']=[z for z in E[-1]['L'] if not(len(z)==4 and z[3] in("Next year… we sell the moon.","I'll take it!"))]
if __name__=='__main__':
    for e in E: print(e['m'],e['hud'],e['cart'],len(e['L']),sorted({z[1] for z in e['L'] if len(z)==4}),[z for z in e['L'] if z[0]=='fin'])
    print(sorted({z[1] for e in E for z in e['L'] if z[0]=='ico'}))
