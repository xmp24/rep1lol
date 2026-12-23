# geo_m.py M_es -> base sin el país + parches nítidos de origen y destino (misma proyección) + silueta lon/lat
import json,math,sys,os
import numpy as np
R='/home/claude/pN/sp/';K_=sys.argv[1];SOLO=len(sys.argv)>2;c=json.load(open(R+f'src/shorts/{K_}_cfg.json'));src=open(R+'herramientas/mapa_laea.py').read();src=src[:src.index('K,O0,A0,X0,X1,Y0,Y1')];CF=c
sys.argv=['x',R+'datos/paises_mapa.json','/tmp','/tmp'];exec(src);c=CF
D=R+f'public/shorts/{K_}';os.makedirs(D,exist_ok=True);O0,A0=c['C'];f0=math.radians(A0);RT=6371.
def km(o,a):
    l,f=math.radians(o-O0),math.radians(max(-89.9,min(89.9,a)));d=1+math.sin(f0)*math.sin(f)+math.cos(f0)*math.cos(f)*math.cos(l)
    if d<.12: return None
    s=math.sqrt(2/d)*RT;return s*math.cos(f)*math.sin(l),-s*(math.cos(f0)*math.sin(f)-math.sin(f0)*math.cos(f)*math.cos(l))
b=c['caja'];den=lambda r:b[0]<=sum(o for o,_ in r)/len(r)<=b[1] and b[2]<=sum(a for _,a in r)/len(r)<=b[3];sil=[]
for x in P:
    if x['n']==c['n']: sil=[[[round(o,3),round(a,3)] for o,a in p[0]] for p in x['p'] if den(p[0]) and len(p[0])>7];x['p']=[p for p in x['p'] if not den(p[0])]
def mapa(nom,cx,cy,H,px,ppd,q=86):
    W=int(2*H*px)//8*8;xx,yy=np.meshgrid(cx-H+(np.arange(W//8)+.5)*8/px,-(cy-H+(np.arange(W//8)+.5)*8/px));r=np.maximum(np.hypot(xx,yy),1e-6);cc=2*np.arcsin(np.clip(r/(2*RT),0,1))
    LAT=np.degrees(np.arcsin(np.clip(np.cos(cc)*np.sin(f0)+yy*np.sin(cc)*np.cos(f0)/r,-1,1))).astype(np.float32);LON=(O0+np.degrees(np.arctan2(xx*np.sin(cc),r*np.cos(f0)*np.cos(cc)-yy*np.sin(f0)*np.sin(cc)))).astype(np.float32);LON=(LON+180)%360-180
    g=globals();g['rng']=np.random.default_rng(7);pr=lambda o,a:(lambda p:None if p is None else ((p[0]-cx+H)*px,(p[1]-cy+H)*px))(km(o,a));hacer(W,W,pr,LON,LAT,ppd).save(f'{D}/{nom}.jpg',quality=q);print(nom,W)
HB=10400 if K_=='M_ar' else 9000;mapa('base',0,0,HB,4800/18000,4800/18000*111)
if SOLO: g=json.load(open(R+f'src/shorts/{K_}_geo.json'));g['H']=HB;json.dump(g,open(R+f'src/shorts/{K_}_geo.json','w'),separators=(',',':'));sys.exit()
o=km(*c['o']);d=km(*c['d']);po,pd,k=c['patO'],c['patD'],c['ppD'];mapa('orig',*o,po,min(k*1.1,3600/2/po),min(k*111,55));mapa('dest',*d,pd,k,min(k*111,55))
json.dump({'H':HB,'C':c['C'],'es':sil,'orig':[o[0]-po,o[1]-po,2*po],'dest':[d[0]-pd,d[1]-pd,2*pd]},open(R+f'src/shorts/{K_}_geo.json','w'),separators=(',',':'));print(K_,len(sil),sum(map(len,sil)))
