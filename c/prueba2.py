import os,sys,subprocess,json,cv2,numpy as np,time
q=sys.argv[1]; A='../as/pr'; os.makedirs(A,exist_ok=True); os.makedirs(A+'v',exist_ok=True); PY=os.environ['PY']; os.chdir('../b3')
def r(c,e={}): z=time.time(); subprocess.run(c+" 2>&1 | grep -vE 'Fra:|Saved:|^Time'",shell=True,env={**os.environ,**e}); print('T',c[-60:],round(time.time()-z,1),flush=True)
if q=='v':
    n='taj:1'; L=(10,11,34); r(f'{PY} vuelo.py 2560x1440x10 {A} {n} 9 13 78'); r(f'{PY} vuelo.py 2560x1440x10 {A} {n} 33 37 78'); r(f'{PY} vuelo.py 2560x1440x10 {A}v {n} 0 78 78',{'CLAVES':'10,11,34'})
else:
    A_={'m':('moon','aluniza',352,60),'e':('camp','elef',105,40),'l':('rocket','lanza',120,70)}[q]; s,a,N,k=A_; L=(k+1,); r(f'PASO=2 NN={N} {PY} anima.py 2560x1440x10 {A} {s} {a} {k} {k+3}'); r(f'NN={N} {PY} anima.py 2560x1440x10 {A}v {s} {a} {k+1} {k+2}')
os.chdir('../c'); os.environ['AS']=A; sys.argv=['x']; import comp as K
for k in L:
    f='taj_1' if q=='v' else f'{s}-{a}'; z=time.time(); im=K.vuelo_(f,k)[0] if q=='v' else K.mezcla_(f,k-1,k+1,.5); T=cv2.imread(f'{A}v/{f}_{k:04d}.jpg'); print('PSNR',f,k,round(cv2.PSNR(im,T),2),round(time.time()-z,2),flush=True); cv2.imwrite(f'../s/{f}_{k}.jpg',np.vstack([im,T]),[1,90])
