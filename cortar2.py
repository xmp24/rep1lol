import json,re,difflib,os,subprocess,sys,numpy as np,soundfile as sf
import corta
corta.L={l['id']:l for l in json.load(open('lineas.json'))}; L=corta.L
os.makedirs('voz/w',exist_ok=True); os.makedirs('voz/f',exist_ok=True)
json.dump({},open('voz/cortes.json','w'))
from man import aud,segs
K=sys.argv[1:] or ['US0','US1','US2','US3','US4','TV0','TV1','G0','G1','G2']; N=lambda s:re.sub('[^a-z0-9]','',s.lower()); TR=json.load(open('voz/tramos.json')) if os.path.exists('voz/tramos.json') else {}
for k in K:
    ids=json.load(open(f'voz/{k}.ids')); R,mal=corta.toma(k); A=json.load(open(f'voz/asr/{k}.json')); dur=len(aud(k))/48000; s=[(float(a),float(b)) for a,b in segs(k,0,dur,.04) if b-a>.04]; g=[(b,c) for (a,b),(c,d) in zip(s,s[1:])]
    est={}; prev=0.
    for i in ids:
        if i in R: est[i]=R[i][:2]
        else: print('SIN',k,i,L[i]['tx'][:50])
    J=[i for i in ids if i in est]; co=[0.]
    for p,q in zip(J,J[1:]):
        lo=max(co[-1]+.15,est[p][0]+.45*(est[p][1]-est[p][0])); hi=est[q][1]-.45*(est[q][1]-est[q][0]); m=(est[p][1]+est[q][0])/2; c=[x for x in g if lo<(x[0]+x[1])/2<hi]; b=max(c,key=lambda x:min(1.2,x[1]-x[0])-1.3*max(0,x[0]-m,m-x[1])) if c else (m,m); co.append((b[0]+b[1])/2)
        if b[1]-b[0]<.30: print('corto',k,p,q,round(b[1]-b[0],2),L[p]['tx'][-30:],'|',L[q]['tx'][:30])
    co.append(dur)
    for i,a,b in zip(J,co,co[1:]):
        v=[x for x in s if a<=(x[0]+x[1])/2<=b]; TR[i]=(k,v); 
        if not v: print('VACIO',i); continue
        w=' '.join(x[2] for x in A if a-.05<(x[0]+x[1])/2<b+.05); r=difflib.SequenceMatcher(None,N(w),N(L[i]['tx'])).ratio(); n=len(L[i]['tx'].split()); d=v[-1][1]-v[0][0]
        if r<.88 or d/n>1.1 or d/n<.15: print(round(r,2),k,i,L[i]['c'],round(d,2),'|',L[i]['tx'][:70],'|',w[:80])
json.dump(TR,open('voz/tramos.json','w')); print(len(TR),'de',len(L))
