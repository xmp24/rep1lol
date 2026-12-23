# mapas_ci.py ISO DESTINO [pxancho] : fondos de relieve LAEA de cada continente y de la casa del país
import sys,os,json,math,numpy as np
from PIL import ImageFilter
ISO,DST=sys.argv[1:3];WP=int(sys.argv[3]) if len(sys.argv)>3 else 2700;V=json.load(open('ci/ventanas3.json'))[ISO];src=open('ci/mapa_base.py').read();sys.argv=['x','ci/paises_mapa.json','/tmp','/tmp'];exec(src);os.makedirs(DST,exist_ok=True)
for k,v in V.items():
    U=v['U'];K=WP/(v['X1']-v['X0']);O0,A0,X0,Y0=v['o'],v['a'],v['X0'],v['Y0'];W,H=WP,int((v['Y1']-Y0)*K);RT=6371./U;q=8;f0=np.radians(A0)
    xx,yy=np.meshgrid(X0+(np.arange(W//q)+.5)*q/K,-(Y0+(np.arange(H//q)+.5)*q/K));r=np.maximum(np.hypot(xx,yy),1e-6);cc=2*np.arcsin(np.clip(r/(2*RT),0,.97))
    LAT=np.degrees(np.arcsin(np.clip(np.cos(cc)*np.sin(f0)+yy*np.sin(cc)*np.cos(f0)/r,-1,1))).astype(np.float32);LON=(O0+np.degrees(np.arctan2(xx*np.sin(cc),r*np.cos(f0)*np.cos(cc)-yy*np.sin(f0)*np.sin(cc)))).astype(np.float32);LON=(LON+180)%360-180
    def pr(o,a):
        l,f=math.radians(o-O0),math.radians(max(-89.9,min(89.9,a)));d=1+math.sin(f0)*math.sin(f)+math.cos(f0)*math.cos(f)*math.cos(l)
        if d<.12: return None
        z=math.sqrt(2/d)*RT;return (z*math.cos(f)*math.sin(l)-X0)*K,(-z*(math.cos(f0)*math.sin(f)-math.sin(f0)*math.cos(f)*math.cos(l))-Y0)*K
    im=hacer(W,H,pr,LON,LAT,K/U*111).convert('RGB')
    if LAT.min()<-60: # Antártida en blanco
        a=np.asarray(im).astype(np.float32);la=np.asarray(Image.fromarray(LAT).resize((W,H),Image.BILINEAR));t=((a[...,1]>a[...,2]+8)&(la<-60))[...,None];l=a.mean(-1,keepdims=True);b=np.clip(np.concatenate([205+l*.28,214+l*.25,222+l*.2],-1),0,255);m=np.asarray(Image.fromarray((t[...,0]*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.5))).astype(np.float32)[...,None]/255;im=Image.fromarray((a*(1-m)+b*m).astype(np.uint8))
    im.save(f'{DST}/{k}.jpg',quality=86);print(ISO,k,W,H,flush=True)
