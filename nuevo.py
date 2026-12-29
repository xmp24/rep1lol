"""guion_n.txt → lineas_n.json (ids nuevos n00…, reutiliza los viejos con @) y textos para Fish"""
import json,hashlib,re,sys
exec(open('pide.py').read().split("if __name__!=")[0])
O=json.load(open('lineas.json')); L=[]; sc=None; n=0; G=[]
EX=[('x0','GB','L','announcer, punchy','People!'),('x1','GB','L','announcer, punchy','Military!'),('x2','GB','D','announcer, deadpan','And... food.'),
('x3','US','N','muffled, annoyed','It is one point! Give me a test with people! People LOVE me!'),
('x4','TV','T','sincere, warm','I saw you fall out of the sky. And you got up. A billion people carried you away. And you got up. You fell through the ice... and you said, again.')]
for l in open('guion_n.txt'):
    l=l.rstrip('\n')
    if l[:1]=='=': sc=l[1:]
    elif l[:1]=='@':
        c,x=l[1:].split('|'); q=[o for o in O if o['c']==c and o['tx']==x]; assert q,l; L.append(dict(q[0],sc=sc)); 
    elif '|' in l and l[0]!='>': h,t,x=l.split('|'); c,e=h.split(); L.append(dict(id=f'n{n:02d}',sc=sc,c=c,e=e,t=t,tx=x)); n+=1
json.dump(L,open('lineas_n.json','w'),indent=0)
N=[l for l in L if l['id'][0]=='n']+[dict(id=i,sc='',c=c,e=e,t=t,tx=x) for i,c,e,t,x in EX]; json.dump(N,open('lineas_v.json','w'),indent=0)
def di(l):
    x=re.sub(r"[A-Z]{3,}",lambda a:a[0] if a[0]=='USA' else a[0].lower(),l['tx']); x=x[0].upper()+x[1:] if x[0].isalpha() else x; return re.sub(r'(?i)y{3,}','yy',x)
if __name__=='__main__':
    for c in dict.fromkeys(l['c'] for l in N):
        z=[l for l in N if l['c']==c]; b=''.join(f"[{l['t']}, {AC[c]}] {di(l)} [long pause]\n" for l in z).encode(); open(f'voz/N{c}.txt','wb').write(b); json.dump([l['id'] for l in z],open(f'voz/N{c}.ids','w')); print(c,len(z),len(b),V[c],'sha256:'+hashlib.sha256(b).hexdigest()+f':/home/claude/p3d/us3/voz/N{c}.txt')
