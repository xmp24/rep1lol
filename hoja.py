import cv2,sys,glob,numpy as np
k=sys.argv[1]; n=int(sys.argv[2]) if len(sys.argv)>2 else 4; F=sorted(glob.glob(f'{sys.argv[3] if len(sys.argv)>3 else "t"}/{k}_*.jpg')); w=1920//n; h=w*9//16; P=n*n if n<5 else n*5
for p in range(0,len(F),P):
    G=F[p:p+P]; R=np.zeros((h*((len(G)+n-1)//n),w*n,3),np.uint8)
    for i,f in enumerate(G): I=cv2.resize(cv2.imread(f),(w,h),interpolation=3); cv2.putText(I,f[-9:-4],(6,h-8),0,.6,(0,0,0),4); cv2.putText(I,f[-9:-4],(6,h-8),0,.6,(255,255,255),1); R[i//n*h:i//n*h+h,i%n*w:i%n*w+w]=I
    cv2.imwrite(f'/tmp/us/h_{k}_{p//P}.jpg',R,[1,86])
