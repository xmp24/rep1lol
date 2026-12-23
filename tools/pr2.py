import sys;sys.path.insert(0,'/home/claude/p120/tools');from tts import *
import numpy as np,soundfile as sf
def f0(w):
    a,sr=sf.read(w);a=a if a.ndim==1 else a[:,0];h=int(.02*sr);n=int(.04*sr);F=[]
    for i in range(0,len(a)-n,h):
        x=a[i:i+n]*np.hanning(n)
        if np.sqrt((x**2).mean())<.02: continue
        c=np.fft.irfft(np.abs(np.fft.rfft(x,4*n))**2)[:n];lo,hi=sr//400,sr//70;k=lo+int(c[lo:hi].argmax())
        if c[k]>.35*c[0]: F.append(sr/k)
    F=np.array(F);return len(a)/sr,np.median(F),12*np.std(np.log2(F)),20*np.log10(np.sqrt((a**2).mean()))
T="Kalau gali lubang, tembus ke Brasil! Hah? Kok banyak sapi? Air semua! Tolong!"
for n,v,e,s in (('galang_exc','04b567df-2923-4b0c-896b-4b7df0a07e1a','excited',1.1),('galang_ent','04b567df-2923-4b0c-896b-4b7df0a07e1a','enthusiastic',1.1),('galang_neu','04b567df-2923-4b0c-896b-4b7df0a07e1a','neutral',1.0),('tanner','710feaa3-b550-42f3-b3eb-6f37f2a7cc0a','excited',1.0),('zain','40f9b5d1-bc79-43a6-b5cc-1c692b3b40d2','excited',1.0)):
    w=f'takes/pr/{n}.wav';tts(v,e,s,w,T);print(n,['%.2f'%x for x in f0(w)],stt(w).get('text'))
