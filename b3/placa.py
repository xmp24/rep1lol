"""placa.py WxHxSP salida nombre[ nombre…] [solo=W,M]  -> JPG + profundidad .npz + cam.json"""
import sys,json,time,subprocess,os
if __name__=='__main__' and len(sys.argv)>4 and not sys.argv[4].startswith('solo'):
    for n in sys.argv[3:]:
        if not n.startswith('solo'): subprocess.run([sys.executable,'placa.py',sys.argv[1],sys.argv[2],n]+[a for a in sys.argv if a.startswith('solo')])
    sys.exit()
from sets import *
W,H,sp=map(int,sys.argv[1].split('x')); out=sys.argv[2]; n=sys.argv[3]; solo=next((a[5:].split(',') for a in sys.argv if a.startswith('solo=')),None); os.makedirs(out,exist_ok=True); t0=time.time(); d=monta(n); prep(W,H,sp); S.cycles.max_bounces=5; S.cycles.diffuse_bounces=3; S.cycles.adaptive_threshold=.03; f=n.replace(':','_'); CJ={}; MG=float(os.environ.get('MG','.86'))
S.render.image_settings.quality=97; print('MONTADO',n,round(time.time()-t0,1),len(D.objects),flush=True); dg=None
def ponc(c): p,o,l=c; p,o=Vector(p),Vector(o); CAM.location=p; CAM.rotation_euler=(o-p).to_track_quat('-Z','Y').to_euler(); cd.lens=l*MG
for c,v in d['c'].items():
    if solo and c not in solo: continue
    z=time.time(); ponc(v); C.view_layer.update(); S.render.filepath=os.path.abspath(f'{out}/{f}_{c}.jpg'); bpy.ops.render.render(write_still=True)
    dw,dh=W//2,H//2; dg=C.evaluated_depsgraph_get(); R3=CAM.matrix_world.to_3x3(); org=CAM.matrix_world.translation; fx=cd.lens/36*dw; Z=np.full((dh,dw),500.,np.float32)
    for j in range(dh):
        for i in range(dw):
            v_=Vector(((i+.5-dw/2)/fx,-(j+.5-dh/2)/fx,-1)); u=(R3@v_); L_=u.length; h,loc,*_=S.ray_cast(dg,org,u/L_)
            if h: Z[j,i]=(loc-org).length/L_
    np.savez_compressed(f'{out}/{f}_{c}.npz',z=Z.astype(np.float16)); CJ[c]=dict(p=list(v[0]),o=list(v[1]),l=v[2]); print('PLACA',n,c,round(time.time()-z,1),flush=True)
json.dump(CJ,open(f'{out}/{f}.json','w'))
