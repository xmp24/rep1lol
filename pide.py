import json,hashlib,re
V=dict(US='fa4c9eb3dccc4806b382b40d61c6b10a',TV='46e0918a02394873b5ca889b27b3fa66',RU='b871e425b6c0442baa5cf73f6c336bbe',GB='8d8aec63a56c460cb7def795bdf754fa',CN='fdc29e5149ea49c7b21c2556c5f05ce2',ES='b8623413606443d5b15cdb4c35ad3c9a',FI='274434b3256f4e4cb35f8fc9fd54c1b8',NP='ddc67d23e7574208a955824103e9805a',CA='d16c5ee7505e4403b1f56b3d4d6aadc3',PG='cdc1a2dc59e24a58a8b9997a5f72081f',CH='9de2386821234365afe250a45f0eba4e',JP='cbe9a9a0dde34b279a9e1b5da6e766b5',NO='02707ad5560b43809bc4c6d779af512d',AU='460823aa8860463abbcfce6411f9e59b',IN='b080019dc38545f39def724726386d30',FR='525318fedcca4948acb906f2f3a9af0d')
AC=dict(US='American',TV='small shy voice',RU='Russian accent',GB='British accent',CN='Chinese accent',ES='Spanish accent',FI='Finnish accent',NP='Nepali accent',CA='Canadian',PG='Pacific islander accent',CH='French accent',JP='Japanese accent',NO='Norwegian accent',AU='Australian accent',IN='Indian accent',FR='French accent')
if __name__!='__main__': raise_=0
L=[];sc=None;j=0
for l in open('guion.txt'):
    l=l.rstrip('\n')
    if l[:1]=='=': sc=l[1:].split('|')[0]; j=0
    elif '|' in l and l[0]!='>': h,t,x=l.split('|'); c,e=h.split(); L.append(dict(id=f'{len(L):03d}',sc=sc,c=c,e=e,t=t,tx=x)); j+=1
if __name__=='__main__': json.dump(L,open('lineas.json','w'),indent=0)
if __name__=='__main__':
    for c in V:
        q=[l for l in L if l['c']==c]; k=dict(US=5,TV=2).get(c,1); m=len(q)//k+1
        for i in range(0,len(q),m):
            z=q[i:i+m]; nm=f'{c}{i//m}'; T=''
            for l in z:
                x=re.sub(r'[A-Z]{3,}',lambda a:a[0] if a[0] in('USA',) else a[0].lower(),l['tx']); x=x[0].upper()+x[1:] if x[0].isalpha() else x
                T+=f"[{l['t']}, {AC[c]}] {x} [long pause]\n"
            open(f'voz/{nm}.txt','w').write(T); json.dump([l['id'] for l in z],open(f'voz/{nm}.ids','w')); b=T.encode(); print(nm,len(z),len(b),V[c],'sha256:'+hashlib.sha256(b).hexdigest()+':/home/claude/p3d/us3/voz/'+nm+'.txt')
