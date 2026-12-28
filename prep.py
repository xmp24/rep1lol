import json,hashlib,importlib.util,re
T=json.load(open('tl.json'));I=T['I'];E=[l.rstrip('\n').split('|') for l in open('en.txt')];print(len(I),len(E));assert len(I)==len(E)
s=importlib.util.spec_from_file_location('g','/home/claude/rec/swap/guion.py');g=importlib.util.module_from_spec(s);s.loader.exec_module(g);V=dict(g.V)
V.update(NV=V['NZ'],AE=V['EG'],AT='2607a41f6f0c4a8bb12cae5f84e1fc64',CO='de3042eb048a4d37baf2e61d10183e23',CY=V['IT'],CU='de3042eb048a4d37baf2e61d10183e23')
AC=dict(CU='Cuban',FR='French',IT='Italian',NZ='New Zealand',NV='New Zealand',US='American',UY='Uruguayan Spanish',JP='Japanese',MX='Mexican',PE='Peruvian',RU='Russian',CA='Canadian',PT='Portuguese',AU='Australian',ES='Spanish',VA='Italian old man',CH='Swiss French',IN='Indian',DE='German',GB='British',PK='Pakistani',BR='Brazilian',NL='Dutch',AR='Argentinian',CN='Chinese',EG='Egyptian',GR='Greek',NO='Norwegian',SE='Swedish',FI='Finnish',IS='Icelandic',TR='Turkish',DK='Danish',BE='Belgian',CO='Colombian',CY='Cypriot',AT='Austrian',AE='Arab Emirati')
L=[dict(id=f'r{i:03d}',o=l['id'],c=l['c'],t=e[0],tx=e[1]) for i,(l,e) in enumerate(zip(I,E))]
B=[('b0','AR','whispering, sneaky','Slowly... slowly...'),('b1','MX','asleep, mumbling','Mmm... my tacos...'),('b2','AR','mouth full, delighted','Sorry, brother. They are really good.'),('b3','MX','sleepy, suspicious','Argentina? What are you doing in my house?'),('b4','AR','innocent, scared','I am a dream.'),('b5','MX','falling asleep','Oh. Okay.'),('b6','MX','smug','Nobody robs me today.'),('b7','UY','mouth full, happy','Mmm. Delicious.'),('b8','MX','outraged','Hey!')]
L+=[dict(id='R'+a,o='',c=b,t=c,tx=d) for a,b,c,d in B]
json.dump(L,open('L_en.json','w'));K=[l for l in L if l['tx']!='...']
def sale(n,q):
    k=list(dict.fromkeys(V[l['c']] for l in q));t=' [long pause]\n'.join((f"<|speaker:{k.index(V[l['c']])}|>" if len(k)>1 else '')+f"[{l['t']}{'' if l['c']=='N' else ', '+AC[l['c']]+' accent'}] {l['tx']}" for l in q);f=f'/home/claude/tts/{n}.txt';open(f,'w').write(t);json.dump(q,open(f'/home/claude/tts/{n}.json','w'));print(n,len(q),len(t.encode()),'sha256:'+hashlib.sha256(t.encode()).hexdigest()+':'+f);print(json.dumps(k))
N=[l for l in K if l['c']=='N'];sale('ron0',N[:30]);sale('ron1',N[30:])
R=[l for l in K if l['c']!='N'];cs=list(dict.fromkeys(V[l['c']] for l in R));print(len(cs))
n=0
for i,(a,b) in enumerate(((0,6),(6,14),(14,27))): sale(f'rop{i}',[l for v in cs[a:b] for l in R if V[l['c']]==v])
