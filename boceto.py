import sys
K,out=sys.argv[1:3]; TS=sys.argv[3:]; sys.argv=['mo.py',K,'x','f','1']; exec(open('mo.py').read().split("if __name__=='__main__':")[0])
n=len(S0['C']); J=range(n) if not TS else [int(x) for x in TS]; I=[]
for j in J:
    a=S0['C'][j][0]; b=S0['C'][j+1][0] if j+1<n else T1; t=a+(b-a)*float(os.environ.get('U','.65')); cam=plano(j); c=cam(t) if callable(cam) else cam; CP[0]=c[0]; pinta(t); c=cam(t) if callable(cam) else cam; camara(*c); F=acaba(compone(None,c,TAPA.get(j,())),t,.5,1); F=cv2.resize(F,(480,270),interpolation=3); cv2.putText(F,f'{j} {t:.1f}',(5,262),0,.55,(0,0,0),4); cv2.putText(F,f'{j} {t:.1f}',(5,262),0,.55,(255,255,255),1); I.append(F)
R=np.zeros((270*((len(I)+3)//4),1920,3),np.uint8)
for i,F in enumerate(I): R[i//4*270:i//4*270+270,i%4*480:i%4*480+480]=F
cv2.imwrite(out,R,[1,88])
