import json,re,difflib,sys
sys.argv=['x']; import normaliza as Z
A=[]
import os
for i in range(4):
    os.makedirs('voz/asr',exist_ok=True); json.dump(json.load(open(f'mx/asr/m{i}.json')),open(f'voz/asr/_m{i}.json','w')); A+=[(s+304*i,e+304*i,w) for s,e,w in Z.f(f'_m{i}') if s<304 or i==3]
N=lambda s:re.sub('[^a-z0-9]','',s.lower()); T=json.load(open('tl.json')); n=0; mal=0
for S in T:
    for a,d,c,e,i,x in S['L']:
        w=' '.join(q[2] for q in A if a-.25<(q[0]+q[1])/2<a+d+.25); x2=re.sub(r'(.)\1{2,}',r'\1\1',x); r=difflib.SequenceMatcher(None,N(w),N(x2)).ratio(); n+=1
        if r<.80: mal+=1; print(round(r,2),S['k'],i,c,round(a,1),round(d,2),'|',x[:70],'|',w[:80])
print(n,mal)
