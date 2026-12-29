import json,hashlib,re
from pide import V,AC
L=[];sc=None
for l in open('guion.txt'):
    l=l.rstrip('\n')
    if l[:1]=='=': sc=l[1:].split('|')[0]
    elif '|' in l and l[0]!='>': h,t,x=l.split('|'); c,e=h.split(); L.append(dict(id=f'{len(L):03d}',sc=sc,c=c,e=e,t=t,tx=x))
json.dump(L,open('lineas.json','w'),indent=0); N={}
def di(l):
    x=re.sub(r"[A-Z]{3,}",lambda a:a[0] if a[0]=='USA' else a[0].lower(),l['tx']); x=x[0].upper()+x[1:] if x[0].isalpha() else x; x=re.sub(r'O{3,}|o{3,}','oo',x); x=re.sub(r'i{3,}','ii',x); return x
def fuera(nm,z,vs):
    T=''
    for l in z: T+=(f"<|speaker:{vs.index(l['c'])}|>" if len(vs)>1 else '')+f"[{l['t']}, {AC[l['c']]}] {di(l)} [long pause]\n"
    b=T.encode(); open(f'voz/{nm}.txt','wb').write(b); json.dump([l['id'] for l in z],open(f'voz/{nm}.ids','w')); print(nm,len(z),len(b),[V[c] for c in vs],'sha256:'+hashlib.sha256(b).hexdigest()+':/home/claude/p3d/us3/voz/'+nm+'.txt')
for c,k in(('US',5),('TV',2)):
    q=[l for l in L if l['c']==c]; m=-(-len(q)//k)
    for i in range(0,len(q),m): fuera(f'{c}{i//m}',q[i:i+m],[c])
for i,g in enumerate((['RU','GB','CN'],['ES','FI','NP','CA'],['PG','CH','JP','NO','AU','IN','FR'])): fuera(f'G{i}',[l for c in g for l in L if l['c']==c],g)
