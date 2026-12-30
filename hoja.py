import cv2,glob,sys,numpy as np
F=sorted(glob.glob(sys.argv[1])); c=int(sys.argv[3]); w=int(sys.argv[4]); I=[]
for f in F: im=cv2.resize(cv2.imread(f),(w,w*16//9),interpolation=3); cv2.putText(im,f.split('_')[-1][:5],(4,16),0,.45,(255,255,255),2); I.append(im)
while len(I)%c: I.append(I[0]*0)
cv2.imwrite(sys.argv[2],np.vstack([np.hstack(I[i:i+c]) for i in range(0,len(I),c)]),[1,88])
