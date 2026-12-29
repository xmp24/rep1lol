"""vuelo.py WxHxSP salida nombre f0 f1 N : fotogramas del vuelo de entrada (N en total)"""
import sys,time
from sets import *
from prof import prof
W,H,sp=map(int,sys.argv[1].split('x')); out,n=sys.argv[2:4]; f0,f1,N=map(int,sys.argv[4:7]); os.makedirs(out,exist_ok=True); d=monta(n); prep(W,H,sp); K=d['fly']; f=n.replace(':','_')
def bez(a,b,c,u): return [(1-u)**2*x+2*u*(1-u)*y+u*u*z for x,y,z in zip(a,b,c)]
for i in range(f0,f1,int(os.environ.get("PASO","1"))):
    u=i/(N-1); u=u*u*(3-2*u)*.55+.45*(1-(1-u)**2.2); z=time.time(); p,o=[Vector(bez(K[0][k],K[1][k],K[2][k],u)) for k in(0,1)]; CAM.location=p; CAM.rotation_euler=(o-p).to_track_quat('-Z','Y').to_euler(); cd.lens=bez([K[0][2]],[K[1][2]],[K[2][2]],u)[0]; C.view_layer.update(); S.render.filepath=os.path.abspath(f'{out}/{f}_{i:04d}.jpg'); bpy.ops.render.render(write_still=True); prof(W,H,4,f'{out}/{f}_{i:04d}.npz'); print('VUELO',n,i,round(time.time()-z,1),flush=True)
