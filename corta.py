import numpy as np,soundfile as sf,json,os
x,sr=sf.read('v.wav')
# (id, quién, primera palabra aprox, última)
L=[('a0','US',0,2.96),('a1','N',3.76,4.88),('a2','US',5.68,9.52),('a3','RU',10.08,11.2),('a4','US',11.68,13.44),('a5','RU',14.0,15.68),('a6','US',16.10,17.30),('a7','N',18.02,23.62),('a8','US',24.18,25.62),('a9','N',26.34,27.70),('a10','GB',28.50,32.10),('a11','US',32.42,33.70),('a12','N',34.58,39.46),('a13','TV',40.10,41.78),('a14','US',42.42,43.30),('a15','N',44.18,46.58),('a16','US',47.14,50.66),('a17','RU',50.94,51.74),('a18','US',52.38,54.30),('a19','TV',54.79,58.31)]
h=240; e=np.sqrt(np.convolve(x**2,np.ones(960)/960,'same'))[::h]; db=20*np.log10(e+1e-6)
def valle(a,b): i,j=int(a*sr/h),max(int(a*sr/h)+1,int(b*sr/h)); return (i+int(np.argmin(np.convolve(e[i:j],np.ones(5)/5,'same'))))*h/sr
c=[0]+[valle(L[i][3]-.05,L[i+1][2]+.12) for i in range(len(L)-1)]+[len(x)/sr]
os.makedirs('vo',exist_ok=True); D={}
import librosa
for i,(k,w,_,_) in enumerate(L):
    s=x[int(c[i]*sr):int(c[i+1]*sr)]; ee=20*np.log10(np.sqrt(np.convolve(s**2,np.ones(480)/480,'same'))+1e-6); on=np.where(ee>ee.max()-38)[0]; s=s[max(0,on[0]-960):on[-1]+2400].copy(); n=len(s); s[:240]*=np.linspace(0,1,240); s[-960:]*=np.linspace(1,0,960)
    f=librosa.pyin(librosa.resample(s,orig_sr=sr,target_sr=16000),fmin=35,fmax=420,sr=16000)[0]; sf.write(f'vo/{k}.wav',s,sr); D[k]=dict(c=w,d=n/sr); print(k,w,round(c[i],2),round(c[i+1],2),'d',round(n/sr,2),'f0',float(np.nanmedian(f)),'pico',round(float(abs(s).max()),2))
json.dump(D,open('vo.json','w'))
