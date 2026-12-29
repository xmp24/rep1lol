"""límites por silencio largo entre frases vecinas de cada toma"""
from man import *
L0={l['id']:l for l in json.load(open('lineas_v1.json'))}; MA=json.load(open('mapa_ids.json')); INV={v:k for k,v in MA.items()}
MAN={'042':(10.4,12.26),'069':(123.44,124.98),'122':(63.9,64.6),'182':(21.77,22.9),'184':(28.54,28.94),'185':(29.87,31.39),'212':(95.82,97.8),'217':(98.51,101.77),'224':(102.87,105.63),'225':(106.65,107.43),'269':(27.18,32.67),'273':(64.41,65.4),'313':(104.12,110.66),'319':(.03,4.36),'306':(46.63,50.04),'311':(50.72,52.89)}
def limites(k,ids,est):
    dur=len(aud(k))/48000; s=[(float(a),float(b)) for a,b in segs(k,0,dur,.04) if b-a>.04]; g=[(b,c) for (a,b),(c,d) in zip(s,s[1:])]
    co=[0.]
    for p,q in zip(ids,ids[1:]):
        lo=max(co[-1]+.15,est[p][0]+.45*(est[p][1]-est[p][0])); hi=est[q][1]-.45*(est[q][1]-est[q][0]); m=(est[p][1]+est[q][0])/2; c=[x for x in g if lo<(x[0]+x[1])/2<hi]; b=max(c,key=lambda x:min(1.2,x[1]-x[0])-1.3*max(0,x[0]-m,m-x[1])) if c else (m,m); co.append((b[0]+b[1])/2)
        if b[1]-b[0]<.45: print('silencio corto',k,p,q,round(b[1]-b[0],2),L0[p]['tx'][:30] if p in L0 else '','|',L0[q]['tx'][:30] if q in L0 else '')
    co.append(dur); R={}
    for i,a,b in zip(ids,co,co[1:]):
        v=[x for x in s if a<=(x[0]+x[1])/2<=b]; R[i]=(k,v)
    return R
R={}
for k in ['US0','US1','US2','US3','US4','TV0','TV1','G0','G1','G2','G3']:
    I=json.load(open(f'voz/{k}.ids')); est={i:MAN.get(i) or tuple(Q[i]['c'][:2]) for i in I}
    for i,v in limites(k,I,est).items():
        if i in INV: R[INV[i]]=v
json.dump(R,open('voz/tramos.json','w')); print(len(R))
