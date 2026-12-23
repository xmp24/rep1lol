import json,sys,math,numpy as np
src=open('/home/claude/pN/sp/herramientas/mapa_laea.py').read();src=src[:src.index('K,O0,A0,X0,X1,Y0,Y1')]
nm,O0,A0,X0,Y0,WK,HK,K=sys.argv[1],*map(float,sys.argv[2:9]);sys.argv=['x','/home/claude/pN/sp/datos/paises_mapa.json','/tmp','/tmp'];exec(src)
W=int(WK*K)//8*8;H=int(HK*K)//8*8;RT=6371.;q=8;f0=np.radians(A0)
xx,yy=np.meshgrid(X0+(np.arange(W//q)+.5)*q/K,-(Y0+(np.arange(H//q)+.5)*q/K));r=np.maximum(np.hypot(xx,yy),1e-6);c=2*np.arcsin(np.clip(r/(2*RT),0,1))
LAT=np.degrees(np.arcsin(np.clip(np.cos(c)*np.sin(f0)+yy*np.sin(c)*np.cos(f0)/r,-1,1))).astype(np.float32)
LON=(O0+np.degrees(np.arctan2(xx*np.sin(c),r*np.cos(f0)*np.cos(c)-yy*np.sin(f0)*np.sin(c)))).astype(np.float32);LON=(LON+180)%360-180
def pr(o,a):
    l,f=math.radians(o-O0),math.radians(max(-89.9,min(89.9,a)));d=1+math.sin(f0)*math.sin(f)+math.cos(f0)*math.cos(f)*math.cos(l)
    if d<.12: return None
    k=math.sqrt(2/d)*RT;return (k*math.cos(f)*math.sin(l)-X0)*K,(-k*(math.cos(f0)*math.sin(f)-math.sin(f0)*math.cos(f)*math.cos(l))-Y0)*K
rng=np.random.default_rng(7);im=hacer(W,H,pr,LON,LAT,max(K*111,14) if K*111<60 else min(K*111,70));im.save(f'/home/claude/cur/data/rel_{nm}.jpg',quality=90)
json.dump([X0,Y0,WK,HK],open(f'/home/claude/cur/data/rel_{nm}.json','w'));print(nm,W,H)
