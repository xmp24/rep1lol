"""Mapa de tiempo: tiempo viejo (guion) <-> tiempo nuevo (mas rapido y sin silencios)."""
import json,os,numpy as np
H_=os.path.dirname(os.path.abspath(__file__));W=json.load(open(os.path.join(H_,'palabras.json')));SP=1.13;TEND=56.95
o=[0.0,W[0][1]];n=[0.0,.03]
for i,(w,a,b) in enumerate(W):
    d=(b-a)/SP
    if w=='1944': d=.98
    o.append(b if b>o[-1] else o[-1]+1e-4);n.append(n[-1]+max(d,1e-4))
    if i+1<len(W):
        g=W[i+1][1]-b
        if g>1e-3: o.append(max(W[i+1][1],o[-1]+1e-4));n.append(n[-1]+min(g/SP,.055+.20*g))
o.append(TEND);n.append(n[-1]+(TEND-o[-2])/1.02)
O=np.array(o);NN=np.array(n);DUR=float(NN[-1]);FR=int(round(DUR*30))
def m(t): return np.interp(t,O,NN)
_g=np.arange(0,DUR+.5,1/240.);_r=np.interp(_g,NN,O);_k=np.exp(-(np.arange(-60,61)/240/.085)**2);_k/=_k.sum();_s=np.convolve(np.pad(_r,60,mode='reflect',reflect_type='odd'),_k,'valid');_s=np.maximum.accumulate(_s)
def tau(t): return float(np.interp(t,_g,_s))
BT=dict(A=(0,23.30),B=(22.90,39.00),C=(38.60,46.20),D=(45.80,TEND))
def fr(b): a,z=BT[b];return int(np.floor(m(a)*30)),FR if b=='D' else int(np.ceil(m(z)*30))
if __name__=='__main__': print(DUR,FR,{b:fr(b) for b in 'ABCD'})
