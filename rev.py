"""rev.py K … : hoja con un fotograma cada 2 s de los trozos finales de la escena (en f/)"""
import json,sys,glob,os,subprocess,cv2,numpy as np
T=json.load(open('tl.json')); F=sorted(glob.glob('f/*.mp4')); w,h=384,216
for K in sys.argv[1:]:
    i=next(i for i,s in enumerate(T) if s['k']==K); a=T[i]['t0']*30-1; b=T[i+1]['t0']*30-1 if i+1<len(T) else 1e9; I=[]
    for f in F:
        n=int(os.path.basename(f)[:6])
        if not a<=n<b: continue
        c=cv2.VideoCapture(f); N=int(c.get(7)); q=0
        while c.grab():
            if (n+q)%60==15 or q==N-1: ok,x=c.retrieve(); x=cv2.resize(x,(w,h),interpolation=3); cv2.putText(x,str(n+q),(5,h-6),0,.5,(0,0,0),4); cv2.putText(x,str(n+q),(5,h-6),0,.5,(255,255,255),1); I.append(x)
            q+=1
        if q!=N: print('OJO',f,q,N)
    for p in range(0,len(I),30):
        G=I[p:p+30]; R=np.zeros((h*((len(G)+4)//5),w*5,3),np.uint8)
        for j,x in enumerate(G): R[j//5*h:j//5*h+h,j%5*w:j%5*w+w]=x
        cv2.imwrite(f'/tmp/us/v_{K}_{p//30}.jpg',R,[1,86])
    print(K,len(I))
