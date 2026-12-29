import sys,os,time
sys.argv=['mo.py',sys.argv[1],'x','f']+sys.argv[2:]; exec(open('mo.py').read().split("if __name__=='__main__':")[0])
import glob
for t in map(float,sys.argv[4:]):
    j=jplano(t); cam=plano(j); pinta(t); camara(*cam)
    B=np.full((RH,RW,3),.55,np.float32); B[int(RH*.55):]=(.45,.55,.65); z=time.time(); F=compone(B,cam); print('gl',time.time()-z); z=time.time(); F=compone(B,cam); print('gl2',time.time()-z); G=acaba(F,t,.5,1); cv2.imwrite(f'/tmp/us/gl_{S0["k"]}_{int(t*30)}.jpg',G)
