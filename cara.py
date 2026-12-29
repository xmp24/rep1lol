"""cara.py: hoja de caras (motor rápido)"""
import sys; sys.argv=['x','0','g']
from util import *
import numpy as np,cv2,gl
luz((.7,-.55),3.8,(1,.92,.74),'#3f9af0','#ffeccc'); caja(0,3,-.05,60,40,.1,mat('#6fae48',.9),None,0); fin_decorado()
CS=['br','ar','us','de','gb','fr','mx','es','jp','it']; reparto(**{c:(0,0) for c in CS})
E=[('d',0),('h',.6),('a',-.6),('w',.4),('s',-.3),('p',-.45),('l',0),('f',.3)]
G=None; F=[]
cd.lens=60; CAM.location=(0,-4.1,1.05); CAM.rotation_euler=(math.radians(88),0,0); C.view_layer.update()
for n,c in enumerate(CS):
    fila=[]
    for i,(m,gi) in enumerate(E):
        for x in CS: ACT[x].p.fuera()
        A=ACT[c]; q=MO[m]; A.p.pon((0,0),1.9+i*.01,gira=gi,mira=(gi*.8,0),op=(0,.7,.3,.4,0,0,.9,.5)[i],sm=q['sm'],cej=q['cej'],ojo=q['ojo'],fase=0)
        C.view_layer.update()
        if G is None: G=gl.GL(420,420,[o for o in S.objects if o.name not in ANT],[],None,None); G.luces((.3,.4,.2),(0,0,1))
        vis=[r for r in G.V if r['o'].matrix_world.translation.z>-15]; im,_=G.pinta(CAM.matrix_world,60,vis,[],(0,0,1),4); a=im[:,:,3:4]/255.; fila.append((im[:,:,2::-1]+np.array((214,190,170))*(1-a)).clip(0,255).astype(np.uint8)[40:400,20:400])
    F.append(np.hstack(fila))
cv2.imwrite('/tmp/mu3/caras0.jpg',np.vstack(F[:5]),[1,90]); cv2.imwrite('/tmp/mu3/caras1.jpg',np.vstack(F[5:]),[1,90]); print('ok')
