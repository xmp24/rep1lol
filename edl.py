"""recortes de pausas y paso de tiempos viejos a nuevos → edl.json (tramos de fotogramas) y tl2.json"""
import json
T=json.load(open('tl.json')); I=json.load(open('tl_i.json'))[0]; IN=721; F0=1513
S={s['k']:s for s in T}
FREE={'grillo','crepita','palma','corea','lagus'}
cut=[]                                  # (f0,f1) fotogramas viejos que se quitan
f=lambda x:round(x*30)
import math
up=lambda x:math.ceil(x*30-1e-6)
def quita(a,b):
    if b-a>=2: cut.append((a,b))
for s in T[2:]:
    k=s['k']; L=sorted((l[0],l[0]+l[1],l[5]) for l in s['L']); C=[up(a) for a,_ in s['C']]
    E=[(a,n) for a,n in s['V']]+[(m[0],m[1]) for m in s['M'] if m[1] in('ve','vuela','cae','cae2','baja','tiembla')]
    sf={n for _,n in s['X']}
    for (a0,b0,x),(a1,b1,y) in zip(L,L[1:]):
        g=a1-b0; ob=.40 if k not in('08','23','24','25') else .80
        if g<=ob+.12: continue
        if any(b0-.05<=e<a1-.02 for e,_ in E): continue
        cs=[c for c in C if b0*30-2<=c<=a1*30+1]
        if not cs: continue
        c=cs[-1] if len(cs)==1 else max(cs,key=lambda c:0); q=round((g-ob)*30); an=max(0,c-math.ceil(b0*30+3)); de=max(0,math.floor(a1*30-3)-c); d=min(de,q); quita(c,c+d); quita(c-min(an,q-d),c)
def frase(k,x): return next(l for l in S[k]['L'] if l[5].startswith(x))
# frases que sobran: de corte a corte
def fuera(k,x,y):
    a=frase(k,x)[0]; b=frase(k,y)[0]; C=[up(t) for t,_ in S[k]['C']]; quita(max(c for c in C if c<=a*30+1),max(c for c in C if c<=b*30+1))
fuera('13','You said anything','Sorry, I also have')
cut=sorted(set(cut)); J=[]
for a,b in cut:
    if J and a<=J[-1][1]: J[-1][1]=max(b,J[-1][1])
    else: J.append([a,b])
cut=J; FIN=max(round(s['t1']*30) for s in T); FIN=36458; TR=[]; p=F0
for a,b in cut: TR.append([p,a]); p=b
TR.append([p,FIN]); n=IN; EDL=[]
for a,b in TR: EDL.append([a,b,n]); n+=b-a
TOT=n
def tau(t):
    x=t*30
    for a,b,n in EDL:
        if x<a: return n/30
        if x<b: return (n+x-a)/30
    return TOT/30
dentro=lambda t:any(a<=t*30<b for a,b,_ in EDL)
if __name__=='__main__':
    json.dump(dict(edl=EDL,tot=TOT),open('edl.json','w')); N=[I]
    for s in T[2:]:
        z=dict(s); z['t0']=tau(s['t0']); z['t1']=tau(s['t1']); z['L']=[[tau(l[0])]+l[1:] for l in s['L'] if dentro(l[0]+.1)]
        for q in 'VX': z[q]=[[tau(v[0]),v[1]] for v in s[q]]
        z['M']=[[tau(m[0])]+m[1:] for m in s['M']]; z['C']=[[tau(c[0]),c[1]] for c in s['C']]
        if 'tit' in s: z['tit']=s['tit'][:2]+[tau(s['tit'][2])]
        N.append(z)
    json.dump(N,open('tl2.json','w')); print('cortes',len(cut),'quitan',round(sum(b-a for a,b in cut)/30,1),'s; total',TOT/30,TOT/1800)
    # solapes de voz
    A=sorted((l[0],l[0]+l[1],l[5]) for s in N for l in s['L']); [print('SOLAPE',x,y) for x,y in zip(A,A[1:]) if y[0]<x[1]-.12]
    print([ (round(s['t0'],1),s['k']) for s in N])
