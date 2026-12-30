import soundfile as sf,numpy as np,librosa,json
from scipy.signal import butter,sosfiltfilt,fftconvolve
Y,sr=sf.read('/home/claude/ref/stems/3_no_vocals.flac'); y=Y.mean(1)
#lp=sosfiltfilt(butter(4,[60,1600],'band',fs=sr,output='sos'),y)

P=60/140; n=lambda t:int(round(t*sr)); y=Y.copy()
def parche(a,b,d,x=.03):
    """tapa [a,b] con lo mismo d segundos después (la música se repite cada 20,000 s)"""
    i,j,k=n(a),n(b),n(d); f=n(x); w=np.ones(j-i); w[:f]=np.linspace(0,1,f); w[-f:]=np.linspace(1,0,f); w=w[:,None]; y[i:j]=y[i:j]*(1-w)+Y[i+k:j+k]*w
parche(8.92,9.62,20); parche(12.0,12.6,40)
i,j=n(11.3),n(11.98); y[i:j]=sosfiltfilt(butter(6,650,'low',fs=sr,output='sos'),y[i:j],axis=0)
a=9.8-13*P; L=n(32*P); f=n(.02); seg=y[n(a):n(a)+L+f].copy(); w=np.linspace(0,1,f)[:,None]; seg[:f]=seg[:f]*w+seg[L:L+f]*(1-w); seg=seg[:L]
# limpia el soplo del separador
D=[librosa.stft(seg[:,c],n_fft=4096,hop_length=1024) for c in(0,1)]; O=[]
for d in D: A=np.abs(d); fl=np.percentile(A,25,axis=1)[:,None]; fq=librosa.fft_frequencies(sr=sr,n_fft=4096)[:,None]; G=np.clip((A-1.1*fl)/np.maximum(A,1e-9),.22,1); G=np.where(fq<180,np.maximum(G,.8),G); O.append(librosa.istft(d*G,hop_length=1024,length=len(seg)))
seg=np.stack(O,1); sos=butter(2,9000,'low',fs=sr,output='sos'); seg=sosfiltfilt(sos,seg,axis=0)
env=np.sqrt(fftconvolve((seg**2).mean(1),np.ones(n(.25))/n(.25),'same')); print('picos de nivel dB',np.round(20*np.log10(np.abs(env[::n(.5)])+1e-6)).astype(int))
g=np.minimum(1,np.percentile(env,70)*1.6/np.maximum(env,1e-6))[:,None]; seg*=g; seg/=np.abs(seg).max()/.9; sf.write('bucle.wav',seg,sr); print('arranca en',a,len(seg)/sr)
import cv2; S=librosa.power_to_db(librosa.feature.melspectrogram(y=seg.mean(1),sr=sr,n_mels=160,hop_length=512),top_db=70); cv2.imwrite('/dev/shm/n3/s.jpg',cv2.applyColorMap(cv2.resize(((S-S.min())/(S.max()-S.min())*255).astype(np.uint8)[::-1],(1500,400)),cv2.COLORMAP_INFERNO))
