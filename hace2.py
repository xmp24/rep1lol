import json,importlib.util,hashlib
from guion2 import T
L=[];A=[];TU=[]
def add(c,t,tx,r): L.append(dict(id=f'b{len(L):03d}',c=c,to=t,tx=tx,r=r));return len(L)-1
add('N','intrigued, energetic','Every country on Earth just got a budget: all the money it makes in one year.',0);add('N','excited','And today, it can buy other countries. No negotiating. You pay, you own.',0);add('N','playful','And if you buy a country, you also get everything that country bought.',0)
# saldo inicial y reparto
bud={b:q for b,q,*_ in T if q>0};own={}
for k,(b,q,n,nt,P) in enumerate(T,1):
    tu=dict(b=b,r=k,ini=round(bud[b],4),nuevo=q>0);TU.append(tu)
    if n: tu['n']=add('N',nt,n,k)
    for v,pr,bt,bx,vt,vx in P:
        i=add(b,bt,bx,k);j=add(v.strip('*'),vt,vx,k)
        if v[0]=='*': A.append(dict(tipo='mira',b=b,v=v[1:],i=i,j=j,r=k));continue
        assert own.get(v,v)==v,('ya vendido',v,own[v]);assert own.get(b,b)==b,('comprador vendido',b);assert pr<=bud[b]+1e-9,(b,v,bud[b])
        g=[v]+[c for c,o in own.items() if o==v]
        for c in g: own[c]=b
        a=bud[b];bud[b]=a-pr;A.append(dict(tipo='compra',b=b,v=v,p=pr,i=i,j=j,r=k,g=g,a=round(a,4),d=round(bud[b],4)))
print('quedan',{b:round(q,2) for b,q in bud.items() if own.get(b,b)==b});import collections;print(collections.Counter(own.values()),len(A))
K=len(T)+1
F=[('N','tense','Now only two giants are left. And everybody is looking at them.'),('US','suspicious','China. How much for you?'),('CN','calm','More than you have. And you?'),('US','proud','More than YOU have!'),('N','mysterious','Nobody could afford the other one. And then, a very small country raised its hand.'),('CH','calm, polite','Excuse me. I would like to buy... everything.'),('US','laughing','With what money?!'),('CH','calm, polite','Yours. It is in my bank.')]
for c,t,x in F: add(c,t,x,K)
G=[('N','awe','And that is how Switzerland, the neutral one, bought the whole world.'),('CN','defeated','Can we talk about this?'),('CH','calm, polite','Of course. Monday to Friday. From nine to five.'),('N','curious, direct','Which country would you buy first?')]
for c,t,x in G: add(c,t,x,K+1)
json.dump(dict(L=L,A=A,TU=TU,K=K,OWN=own),open('g2.json','w'));print(len(L),'lineas',sum(len(l['tx']) for l in L if l['c']=='N'),sum(len(l['tx']) for l in L if l['c']!='N'))
s=importlib.util.spec_from_file_location('g','/home/claude/rec/swap/guion.py');g=importlib.util.module_from_spec(s);s.loader.exec_module(g);V=dict(g.V)
V.update(PA='de3042eb048a4d37baf2e61d10183e23',CO='ad2a0e367c664e1a88208e0311ef97ee',NG='2607a41f6f0c4a8bb12cae5f84e1fc64',BR='cdc1a2dc59e24a58a8b9997a5f72081f',GH='955096f5cb2642dd98dbd5c0b2d3c9ab',ZA='46e0918a02394873b5ca889b27b3fa66',MG=V['KZ'],KE=V['CN'],BE=V['CH'],MY=V['KR'],PH=V['JP'],EC=V['PE'],CZ=V['KZ'],LK=V['IN'],VN=V['ID'],TH=V['JP'],DK=V['DE'],JM='955096f5cb2642dd98dbd5c0b2d3c9ab',AT='2607a41f6f0c4a8bb12cae5f84e1fc64',IS=V['DE'],FI=V['PL'],NO=V['PL'],PT='4838cb6500d947f2a8dfdefcfcbe800b',MN=V['KZ'],SA=V['EG'],QA=V['EG'],MC=V['FR'],LU='9de2386821234365afe250a45f0eba4e',IE=V['NZ'],HR=V['KZ'],SG=V['CN'],NP=V['ID'])
AC=dict(FR='French',IT='Italian',NZ='New Zealand',ID='Indonesian',CL='Chilean',US='American',UY='Uruguayan Spanish',JP='Japanese',MX='Mexican',PE='Peruvian',RU='Russian',CA='Canadian',PT='Portuguese',AU='Australian',ES='Spanish',VA='Italian old man',CH='Swiss French',IN='Indian',DE='German',GB='British',PL='Polish',PK='Pakistani',BR='Brazilian',AR='Argentinian',CN='Chinese',EG='Egyptian',GR='Greek',KZ='Kazakh',KR='Korean',PA='Panamanian',MN='Mongolian',AT='Austrian',NG='Nigerian',GH='Ghanaian',CO='Colombian',BE='Belgian',PH='Filipino',MY='Malaysian',JM='Jamaican',ZA='South African',MG='Malagasy',KE='Kenyan',CZ='Czech',LK='Sri Lankan',SA='Arab',IS='Icelandic',FI='Finnish',EC='Ecuadorian',VN='Vietnamese',TH='Thai',NO='Norwegian',DK='Danish',TR='Turkish',QA='Arab',MC='French',LU='Luxembourgish, tiny voice',IE='Irish',HR='Croatian',SG='Singaporean',NP='Nepali')
def sale(n,q):
    k=list(dict.fromkeys(V[l['c']] for l in q));t=' [long pause]\n'.join((f"<|speaker:{k.index(V[l['c']])}|>" if len(k)>1 else '')+f"[{l['to']}{'' if l['c']=='N' else ', '+AC[l['c']]+' accent'}] {l['tx']}" for l in q);f=f'/home/claude/tts/{n}.txt';open(f,'w').write(t);json.dump([dict(l,t=l['to']) for l in q],open(f'/home/claude/tts/{n}.json','w'));print(n,len(q),len(t.encode()),'sha256:'+hashlib.sha256(t.encode()).hexdigest()+':'+f);print(json.dumps(k))
if __name__=='__main__':
    sale('bun',[l for l in L if l['c']=='N']);R=[l for l in L if l['c']!='N'];cs=list(dict.fromkeys(V[l['c']] for l in R));h=[[],[],[]]
    m=len(cs);print(m)
    for i,(a,b) in enumerate(((0,9),(9,20),(20,m))): sale(f'bup{i}',[l for v in cs[a:b] for l in R if V[l['c']]==v])
