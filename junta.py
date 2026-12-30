import sys,glob,cv2,numpy as np
d=sys.argv[1]; L=sorted(glob.glob(f'/dev/shm/n11/{d}/*.jpg')); I=[]; n=9
for f in L: a=cv2.resize(cv2.imread(f),(216,384),interpolation=3); cv2.putText(a,f[-9:-4],(4,378),0,.5,(0,255,255),1); I.append(a)
for p in range(0,len(I),36):
    q=I[p:p+36]; q+=[np.zeros_like(I[0])]*(-len(q)%n); cv2.imwrite(f'/dev/shm/n11/J{d}_{p//36}.jpg',np.vstack([np.hstack(q[i:i+n]) for i in range(0,len(q),n)]),[1,88])
print(len(L))
