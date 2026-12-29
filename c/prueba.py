import os,sys,subprocess,json,cv2,numpy as np,time
A='../as/pr'; os.makedirs(A,exist_ok=True); os.makedirs(A+'v',exist_ok=True); PY=os.environ['PY']; os.chdir('../b3')
def r(c,e={}): z=time.time(); subprocess.run(c,shell=True,env={**os.environ,**e}); print('T',c[-60:],round(time.time()-z,1),flush=True)
for n in('hampi','taj:1'):
    f=n.replace(':','_')
    r(f'{PY} vuelo.py 2560x1440x10 {A} {n} 9 25 78'); r(f'{PY} vuelo.py 2560x1440x10 {A}v {n} 0 78 78',{'CLAVES':'10,13,22'})
r(f'{PY} placa.py 3008x1692x20 {A} hampi solo=W'); r(f'{PY} placa.py 3008x1692x32 {A}v hampi solo=W'); r(f'{PY} placa.py 3008x1692x14 {A}x hampi solo=W')
os.chdir('../c'); os.environ['AS']=A; sys.argv=['x']; import comp as K
for f in('hampi','taj_1'):
    for k in(10,13,22):
        z=time.time(); im,D=K.vuelo_(f,k); T=cv2.imread(f'{A}v/{f}_{k:04d}.jpg'); print('PSNR',f,k,round(cv2.PSNR(im,T),2),round(time.time()-z,2),flush=True)
        if k!=13: cv2.imwrite(f'../s/{f}_{k}.jpg',np.vstack([im,T]),[1,88])
a,b,c=[cv2.imread(q+'/hampi_W.jpg') for q in(A,A+'v',A+'x')]; print('PLACA 20 vs 32',cv2.PSNR(a,b),'14 vs 32',cv2.PSNR(c,b)); h,w=700,1100; cv2.imwrite('../s/placas.jpg',np.vstack([q[600:600+h,900:900+w] for q in(c,a,b)]))
