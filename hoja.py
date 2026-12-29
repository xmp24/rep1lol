import cv2,sys,numpy as np,glob
F=sorted(glob.glob('fr/*.jpg')); k=int(sys.argv[2]) if len(sys.argv)>2 else 4; B=[]
for f in F: a=cv2.resize(cv2.imread(f),(480,270),interpolation=cv2.INTER_AREA); cv2.putText(a,f[3:-4].lstrip('0'),(6,264),0,.45,(0,0,0),3); cv2.putText(a,f[3:-4].lstrip('0'),(6,264),0,.45,(255,255,255),1); B.append(a)
while len(B)%k: B.append(B[0]*0)
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(B[i:i+k]) for i in range(0,len(B),k)]),[1,88])
