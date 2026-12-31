import sys,os; sys.path.insert(0,'.'); FL=os.environ.get('FL','/home/claude/mx/fl')
from g import *
def hace(x0,x1,y0,y1,k,lw,n):
    w,h=int((x1-x0)*k),int((y1-y0)*k); B=np.zeros((h,w,4),np.uint8); Q_=16
    def ll(X): return np.stack([np.degrees(np.arctan2(X[:,1],X[:,0])),np.degrees(np.arcsin(np.clip(X[:,2],-1,1)))],1)
    borde=[]; D2=np.zeros((h,w,2),np.uint8); KI=['']+sorted(c for c in G if len(c)==2)
    for c in sorted(G,key=lambda c:-G[c]['r']):
        if len(c)!=2: continue
        g=G[c]; b=g['b']; f=flag(c,2400 if k>60 and g['r']>3 else 1200 if g['r']>1 else 600); fh,fw=f.shape[:2]; kk=math.cos(rad(g['c'][1])); bw,bh=(b[2]-b[0])*kk,b[3]-b[1]; q=max(bw/fw,bh/fh); mx,my=(b[0]+b[2])/2,(b[1]+b[3])/2
        rs=[]
        for R,cc,r,l_,ar in g['L'][0]:
            o=[]
            for X in R:
                p=ll(np.asarray(X,float)); d=np.diff(p[:,0]); p[1:,0]-=np.cumsum(np.round(d/360))*360; o.append(p)
            m=o[0][:,0].mean(); o=[np.stack([p[:,0]+360*round((m-p[:,0].mean())/360),p[:,1]],1) for p in o]; rs.append(o)
        for off in(-360,0,360):
            P=[[ (p+[off,0]-[x0,0])*[k,-k]+[0,y1*k] for p in o] for o in rs]; P=[o for o in P if o[0][:,0].max()>0 and o[0][:,0].min()<w and o[0][:,1].max()>0 and o[0][:,1].min()<h and (np.ptp(o[0],0)>.6).any()]
            if not P: continue
            al=np.concatenate([o[0] for o in P]); X0,Y0=np.maximum(0,al.min(0).astype(int)-2); X1,Y1=np.minimum([w,h],al.max(0).astype(int)+3)
            if X1<=X0 or Y1<=Y0: continue
            m=np.zeros((Y1-Y0,X1-X0),np.uint8)
            for o in P: I_=[np.round((p-[X0,Y0])*Q_).astype(np.int32) for p in o]; cv2.fillPoly(m,I_,255,cv2.LINE_AA,4); borde+=[np.round(p*Q_).astype(np.int32) for p in o]
            xs=(((np.arange(X0,X1)+.5)/k+x0-off-mx+180)%360-180)*kk/q+fw/2-.5; ys=(my-(y1-(np.arange(Y0,Y1)+.5)/k))/q+fh/2-.5
            z=1/(k*q/kk); fz=f if z<1.5 else cv2.GaussianBlur(f,(0,0),z*.4)
            I=cv2.remap(fz,np.repeat(xs.astype(np.float32)[None],Y1-Y0,0),np.repeat(ys.astype(np.float32)[:,None],X1-X0,1),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
            q2=D2[Y0:Y1,X0:X1,0]; q2[m>127]=KI.index(c); D=B[Y0:Y1,X0:X1]; a=(m/255.)[...,None]; D[...,:3]=D[...,:3]*(1-a)+I[...,:3]*a; D[...,3]=np.maximum(D[...,3],m)
    ot=B[...,3]; L_=np.zeros((h,w),np.uint8)
    for i in range(0,len(borde),400): cv2.polylines(L_,borde[i:i+400],True,255,lw,cv2.LINE_AA,4)
    a=(L_/255.).astype(np.float32)[...,None]; B[...,:3]=(B[...,:3]*(1-a)+np.array([52,24,18],np.float32)*a).astype(np.uint8); sol=cv2.erode((ot>127).astype(np.uint8),np.ones((2*lw+3,2*lw+3),np.uint8)); A_=np.maximum(ot,L_); A_=np.where((L_>60)&(sol==0),np.minimum(A_,200),A_); B[...,3]=A_
    D2[...,1]=L_; np.save(f'{FL}/i{n}.npy',D2); np.save(f'{FL}/{n}.npy',B); cv2.imwrite(f'{FL}/{n}.jpg',cv2.resize(B[...,:3],None,fx=1600/w,fy=1600/w,interpolation=cv2.INTER_AREA)); print(n,B.shape)

P_=dict(G=(-180,180,-90,90,12288/360,2),R=(-128,-58,2,54,110,5),E=(-30,46,24,64,100,5),A=(-20,56,-37,38,100,5),S=(54,160,-14,57,80,4))
for n in(sys.argv[1:] or P_): hace(*P_[n],n)
