# Antártida nevada y sin corte recto abajo (solo mi copia del fondo mundial)
import numpy as np
from PIL import Image
a=np.asarray(Image.open('/home/claude/aow113/sp/public/shorts/fondo_mundo.jpg').convert('RGB')).astype(np.float32).copy();H,W,_=a.shape;y0=3040;s=a[y0:]
m=np.clip((s[...,1]-s[...,2]-5)/40,0,1);k=np.array([1,2,1])/4
L=s.mean(2);L=L/ max(1,np.median(L[m>.9]));sn=np.stack([np.clip(222*(1+(L-1)*.55),0,255),np.clip(228*(1+(L-1)*.55),0,255),np.clip(231*(1+(L-1)*.55),0,255)],2)
s=s*(1-m[...,None])+sn*m[...,None]
c=3900-y0;n=len(s)-c;src=sn[3560-y0:3560-y0+240,2300:3700];t=np.concatenate([src,src[::-1]]*4)[:n];t=np.concatenate([t,t[:,::-1]]*3,1)[:,:W]
f=np.clip(np.arange(n)/70,0,1)[:,None,None];s[c:]=s[c:]*(1-f)+t*f
a[y0:]=s;Image.fromarray(a.clip(0,255).astype(np.uint8)).save('/home/claude/p120/sp/public/shorts/fondo_mundo.jpg',quality=88,subsampling=0);print(t.mean((0,1)))
