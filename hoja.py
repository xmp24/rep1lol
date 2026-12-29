import cv2,sys,numpy as np
v=cv2.VideoCapture(sys.argv[1]); n=int(v.get(7)); st=int(sys.argv[2]); A=[]; P=None; D=[]; i=0
while True:
    ok,f=v.read()
    if not ok: break
    g=cv2.resize(f,(108,192),interpolation=3).astype(np.float32); D.append(0 if P is None else float(np.abs(g-P).mean())); P=g; 
    if i==0: G0=g
    if i%st==0: A.append(cv2.putText(cv2.resize(f,(300,533),interpolation=3),f'{i/60:.2f}',(4,526),0,.6,(0,255,255),2))
    i+=1
d=np.array(D[1:]); r=d[1:-1]/(np.minimum(d[:-2],d[2:])+.6); print('fot',i,'congelados',int((d<.02).sum()),'quietos<.25:',int((d<.25).sum()),'saltos',[(round((k+2)/60,2),round(d[k+1],1),round(float(r[k]),1)) for k in np.argsort(-r)[:8]],'bucle',round(float(np.abs(P-G0).mean()),1))
for k in range(0,len(A),36): B=A[k:k+36]; B+=[A[0]*0]*((-len(B))%9); cv2.imwrite(f'/tmp/ev{k//36}.jpg',np.vstack([np.hstack(B[j:j+9]) for j in range(0,len(B),9)]),[1,85])
