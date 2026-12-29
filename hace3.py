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
for l in json.load(open('g3_v1.json'))['L']: _V.setdefault((l['c'],l['tx']),[]).append(l['id'])
_n=0;NUE=[]
for l in L:
    q=_V.get((l['c'],l['tx']))
    if q: l['id']=q.pop(0) if len(q)>1 else q[0]
    else: l['id']='x'+__import__('hashlib').md5((l['c']+l['tx']).encode()).hexdigest()[:6];NUE.append(l)
print('nuevas',[(l['id'],l['c'],l['tx']) for l in NUE])
json.dump(dict(L=L,EV=EV),open('g3.json','w'),ensure_ascii=False)
s=importlib.util.spec_from_file_location('g','/home/claude/rec/swap/guion.py');g=importlib.util.module_from_spec(s);s.loader.exec_module(g);V=dict(g.V)
gh='955096f5cb2642dd98dbd5c0b2d3c9ab';co='ad2a0e367c664e1a88208e0311ef97ee'
V.update(PA=V['CU'],CO=co,NG='2607a41f6f0c4a8bb12cae5f84e1fc64',BR='cdc1a2dc59e24a58a8b9997a5f72081f',GH=gh,ZA=V['UY'],MG=V['KZ'],KE=gh,BE=V['CH'],MY=V['KR'],PH=co,CZ=V['RU'],LK=V['ID'],VN=V['ID'],TH=V['JP'],DK=V['DE'],AT='2607a41f6f0c4a8bb12cae5f84e1fc64',IS=V['DE'],FI=V['KZ'],NO=V['PL'],PT='4838cb6500d947f2a8dfdefcfcbe800b',MN=V['RU'],QA=V['EG'],MC=V['FR'],LU=V['CL'],IE=V['CA'],HR=V['KZ'],NP=V['ID'],BO=V['PE'],BS=co,PG=gh)
AC=dict(FR='French',IT='Italian',NZ='New Zealand',ID='Indonesian',CL='Chilean',US='American',UY='Uruguayan Spanish',JP='Japanese',MX='Mexican',PE='Peruvian',CA='Canadian',PT='Portuguese',AU='Australian',ES='Spanish',VA='Italian',CH='Swiss French',IN='Indian',DE='German',GB='British',PL='Polish',PK='Pakistani',BR='Brazilian',AR='Argentinian',CN='Chinese',EG='Egyptian',GR='Greek',KZ='Kazakh',KR='Korean',PA='Panamanian',MN='Mongolian',AT='Austrian',NG='Nigerian',GH='Ghanaian',CO='Colombian',BE='Belgian',PH='Filipino',MY='Malaysian',ZA='South African',MG='Malagasy',KE='Kenyan',CZ='Czech',LK='Sri Lankan',SA='Arab',IS='Icelandic',FI='Finnish',VN='Vietnamese',TH='Thai',NO='Norwegian',DK='Danish',TR='Turkish',QA='Arab',MC='French',LU='Luxembourgish',IE='Irish',HR='Croatian',NP='Nepali',SE='Swedish',NL='Dutch',BO='Bolivian',BS='Bahamian',PG='Melanesian')
def sale(n,q):
    k=list(dict.fromkeys(V[l['c']] for l in q));t=' [long pause]\n'.join((f"<|speaker:{k.index(V[l['c']])}|>" if len(k)>1 else '')+f"[{l['to']}{'' if l['c']=='N' else ', '+AC[l['c']]+' accent'}] {l['tx']}" for l in q);open(f'/home/claude/tts/{n}.txt','w').write(t);json.dump([dict(l,t=l['to']) for l in q],open(f'/home/claude/tts/{n}.json','w'));print('=====',n,len(q),len(t.encode()));print(json.dumps(k));print(t)
if __name__=='__main__' and 0:
    ncs={l['c'] for l in L}-{'N'};nom=json.load(open('nomen.json'));print('sin nombre',ncs-set(nom),'lineas',len(L),'letras',sum(len(l['tx']) for l in L))
    R=[l for l in L if l['c']!='N'];cs=list(dict.fromkeys(V[l['c']] for l in R));w={v:sum(len(l['tx'])+45 for l in R if V[l['c']]==v) for v in cs};n=3;tot=sum(w.values())/n;G=[[]];a=0
    for v in cs:
        if a+w[v]/2>tot and len(G)<n: G.append([]);a=0
        G[-1].append(v);a+=w[v]
    sale('dun',[l for l in L if l['c']=='N'])
    for i,gr in enumerate(G): sale(f'dup{i}',[l for v in gr for l in R if V[l['c']]==v])
