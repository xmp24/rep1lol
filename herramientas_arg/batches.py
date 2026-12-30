import re,hashlib,json
from guion import G
s=lambda x:re.sub(r'<[^>]*>|\{..\}|\[..\]','',x)
B=[];cur=[];n=0
for i,g in enumerate(G):
    if g[0]!='N': continue
    t=s(g[2])
    if n+len(t)>2350: B.append(cur);cur=[];n=0
    cur.append(i);n+=len(t)+1
B.append(cur)
m=[]
for k,b in enumerate(B):
    tx='\n'.join(s(G[i][2]) for i in b); p=f'/home/claude/w/n{k}.txt'; open(p,'w').write(tx)
    m.append(dict(k=f'n{k}',ids=b)); print(len(tx),'sha256:'+hashlib.sha256(tx.encode()).hexdigest()+':'+p)
json.dump(m,open('narr.json','w'))
