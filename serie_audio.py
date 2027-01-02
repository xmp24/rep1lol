# serie_audio.py DIA : elige las frases del banco segun subs.json y escribe lineas/serie.json + voz/serie_es.wav
import json,sys,subprocess as S,numpy as np,soundfile as sf
from corta_util import pieza,nivel,SR
dia=int(sys.argv[1]);s=json.load(open('subs.json'));N=dict(cl='Chile',mx='México',ar='Argentina',pe='Perú',co='Colombia',ve='Venezuela',ec='Ecuador',py='Paraguay',gt='Guatemala')
LAT='mx ar co pe cl ve ec br gt bo do hn py uy sv cr ni pa cu'.split()
o=sorted([k for k in LAT if s.get(k)],key=lambda k:-s[k]);L,a,b=o[:3]
G={'cl':(.14,1.18),'mx':(1.70,3.02),'ar':(3.57,5.02),'pe':(5.48,6.61),'co':(6.92,8.22),'ve':(8.51,9.98),'ec':(10.24,11.60),'py':(11.84,13.14),'gt':(13.30,14.74)}
P={('mx','ar'):(15.06,16.89),('cl','ar'):(17.52,19.35),('cl','mx'):(19.95,21.61),('pe','mx'):(22.11,23.78),('pe','ar'):(24.24,25.99),('pe','cl'):(26.44,28.0),('co','mx'):(28.47,30.30),('co','ar'):(30.58,32.37),('co','pe'):(33.01,34.59),('co','cl'):(35.20,36.90),('ve','mx'):(37.34,39.22),('ve','ar'):(39.61,41.65),('ve','co'):(42.01,43.90),('ve','pe'):(44.18,45.97)}
if (L,{a,b})==('cl',{'mx','ar'}):Q=[('s_es',.14,1.06),('s_es',1.21,2.80),('s_es',2.93,5.24)]
else:
    p=P.get((a,b)) or P.get((b,a))
    if L not in G or not p:sys.exit(f'Falta grabar en Fish Audio: "¡{L} va ganando!" / "¡{a} y {b}, despierten!" (ver banco en serie_audio.py)')
    Q=[('s_banco',*G[L]),('s_banco',*p),('s_banco',46.23,48.74)]
DUR=6.0;gap=[.06,.06];d=[b-a+.08 for _,a,b in Q];k=max(1.0,sum(d)/(DUR-.10-sum(gap)-.28));assert k<1.3,k
X=np.zeros(round(DUR*SR),np.float32);t=.06;W=[]
for i,(f,a,b) in enumerate(Q):
    y=nivel(pieza(f,a,b,k));j=round(t*SR);y=y[:len(X)-j];X[j:j+len(y)]+=y;W.append([round(t,3),round(t+len(y)/SR,3)]);t+=len(y)/SR+(gap[i] if i<2 else 0)
W.append(round(W[2][0]+(W[2][1]-W[2][0])*.42,3));sf.write('voz/serie_es.wav',X,SR)
h=SR//60;e=np.sqrt(np.array([np.mean(X[j*h:(j+1)*h]**2) for j in range(360)]))
json.dump(dict(dia=dia,dur=DUR,w=W,lider=L,rivales=[a,b],hab=[round(float(z),2) for z in np.clip(e/np.percentile(e,92),0,1)]),open('lineas/serie.json','w'));print('dia',dia,'lider',o[:3],'tempo',round(k,2),W)
