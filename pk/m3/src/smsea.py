import numpy as np,cv2,sys; sys.path.insert(0,'src'); sys.argv=['x']
exec(open('src/fixsea.py').read().split("for n,b in [('G'")[0])
def blur(q,m,s): # masked blur at reduced size
    k=max(1,int(s/3)); h,w=m.shape; sm=lambda a:cv2.resize(a,(w//k,h//k),interpolation=cv2.INTER_AREA); M=sm(m); C=sm(q*m[...,None]); g=lambda a:cv2.GaussianBlur(a,(0,0),s/k); M2=g(M); C2=g(C)/np.maximum(M2,1e-3)[...,None]; return cv2.resize(C2,(w,h),interpolation=cv2.INTER_LINEAR)
for n,b,s in [('G',(-180,180,-90,90),7)]+[('P_%s_c'%k,v[:4],7*v[4]*60/(30*2) if 0 else 7*(v[4]*60*(1/30))/1) for k,v in T.REG.items()]:
    a=np.load(f'data/{n}.npy'); s=float(s if n=='G' else a.shape[1]/(b[1]-b[0])/30*7); m=1-land(*a.shape[:2],b).astype(np.float32)/255; H=a.shape[0]; pad=int(s*4); out=a.copy(); st=900
    for i in range(0,H,st):
        i0,i1=max(0,i-pad),min(H,i+st+pad); q=a[i0:i1].astype(np.float32); mm=(m[i0:i1]>.98).astype(np.float32); B=blur(q,mm,s); near=np.clip((q.mean(2)-120)/50,0,1)*mm*.97; r=q*(1-near[...,None])+B*near[...,None]; e=min(H,i+st); out[i:e]=np.clip(r[i-i0:i-i0+e-i],0,255)
    np.save(f'data/{n}.npy',out); print(n,s)
