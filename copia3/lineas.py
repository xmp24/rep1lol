import json
V=dict(N='536d3a5e000945adb7038665781a4aca',US='fa4c9eb3dccc4806b382b40d61c6b10a',RU='b871e425b6c0442baa5cf73f6c336bbe',CN='fdc29e5149ea49c7b21c2556c5f05ce2',CA='d16c5ee7505e4403b1f56b3d4d6aadc3',FR='525318fedcca4948acb906f2f3a9af0d',ES='b8623413606443d5b15cdb4c35ad3c9a',GB='8d8aec63a56c460cb7def795bdf754fa',VA='89f9b766ac6a4332ad26bb4e8be45d27',BR='2607a41f6f0c4a8bb12cae5f84e1fc64',AU='460823aa8860463abbcfce6411f9e59b',ID='a41b08afbcc347bb910015cd70758283',EG='b26519ebdcd14bec967c020c5aabc927',MX='ea8b39db5e1c4be38f4f015eaf748b8e',IN='b080019dc38545f39def724726386d30',AR='eb0d6a8031af48e6b419def7f9ac5662',CO='de3042eb048a4d37baf2e61d10183e23',EA='79d0bd3e4e5444b18f7b6d89b5927bf1',LN='be3a29e6405b413292fe257325ef3f8e',PL='c4b91a220f7543a885b8a23744fa711b',CL='d85aae3c4f4d4c70860997c27554f533',DE='164f91694aef42509dc9ba1b7f8e2c7e',MG='659f2173c5e346c198ea856f5f22eb15',JP='cbe9a9a0dde34b279a9e1b5da6e766b5',NG='02e950ce577d4f008a2dfb4782789a3a')
import os
OLD=json.load(open('lin.json'))['L'] if os.path.exists('lin.json') else []
vie={}
for x in OLD:vie.setdefault((x['c'],x['en'],x['es']),[]).append(x['i'])
nx=len(OLD);L=[];S=[]
for l in open('guion.txt'):
    l=l.rstrip('\n')
    if l[:3]=='== ':
        p=[a.strip() for a in l[3:].split('|')];c={}
        if len(p)>3:
            for a in p[3].split():k,x,r=a.split(':');c[k.lower()]=[int(x),int(r)]
        S.append(dict(id=p[0],k=p[1],arg=p[2],p=c,l=[]))
    elif l:
        c,f,t,en,es,fx,g=l.split('|');k_=(c,en,es)
        if vie.get(k_):i=vie[k_].pop(0)
        else:i=nx;nx+=1;print('nueva',i,c,en)
        L.append(dict(i=i,s=S[-1]['id'],c=c,f=f or 'neutral',t=t,en=en,es=es,fx=fx.split(),g=float(g or 0)));S[-1]['l'].append(i)
assert not any(vie.values()),[v for v in vie.values() if v]
L.sort(key=lambda x:x['i']);assert all(x['i']==k for k,x in enumerate(L))
json.dump(dict(L=L,S=S),open('lin.json','w'),ensure_ascii=False)
if __name__=='__main__' and 0:
    N=[x for x in L if x['c']=='N'];P=[x for x in L if x['c']!='N' and x['t']!='x'];B={}
    for j in range(3):B[f'n{j}']=N[j*len(N)//3:(j+1)*len(N)//3]
    for j in range(5):B[f'p{j}']=P[j*len(P)//5:(j+1)*len(P)//5]
    json.dump({k:[x['i'] for x in v] for k,v in B.items()},open('voz/bloques.json','w'))
    for lg in('en','es'):
        for k,v in B.items():
            vs=list(dict.fromkeys(x['c'] for x in v));print('##',k,lg,json.dumps([(V[c] if not(lg=='es' and c=='N') else '1bd666ea8ada44c789e0fec21cf78f33') for c in vs]))
            print('\n'.join((f"<|speaker:{vs.index(x['c'])}|>" if k[0]=='p' else '')+f"[{x['t']}] {x[lg]} [long pause]" for x in v))
