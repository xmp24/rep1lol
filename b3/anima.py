"""anima.py WxHxSP salida set anim f0 f1 : toma 3D animada"""
import sys,time
from sets import *
from prof import prof
W,H,sp=map(int,sys.argv[1].split('x')); out,n,a=sys.argv[2:5]; f0,f1=map(int,sys.argv[5:7]); os.makedirs(out,exist_ok=True); d=monta(n); prep(W,H,sp); N,cam,upd=d['an'][a]; f=n.replace(':','_')
for i in range(f0,f1,int(os.environ.get('PASO','1'))):
    z=time.time(); NN=int(os.environ.get('NN',N)); u=i/(NN-1); p,o,l=cam(u); p,o=Vector(p),Vector(o); upd(u,u*(N-1)/30); CAM.location=p; CAM.rotation_euler=(o-p).to_track_quat('-Z','Y').to_euler(); cd.lens=l; C.view_layer.update(); S.render.filepath=os.path.abspath(f'{out}/{f}-{a}_{i:04d}.jpg'); bpy.ops.render.render(write_still=True); prof(W,H,4,f'{out}/{f}-{a}_{i:04d}.npz'); print('ANIMA',n,a,i,round(time.time()-z,1),flush=True)
