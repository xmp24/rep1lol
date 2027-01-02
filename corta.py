# corta.py: trocea las tomas en lineas, las ajusta a la duracion del video y escribe lineas/<video>.json y voz/<video>_<idioma>.wav
import json,subprocess as S,numpy as np,soundfile as sf,os
SR=48000
C={'m1_es':[(0,2.88),(3.18,5.11),(5.43,6.9),(7.17,8.65),(8.97,11.8),(12.05,13.65)],'m2_es':[(0,2.3),(2.43,4.94),(5.38,7.04),(7.4,8.78),(9.08,11.94),(12.19,13.98)],
'm3_es':[(0,2.32),(2.57,4.67),(4.97,6.77),(7.02,9.01),(9.3,11.98),(12.19,13.89)],'m4_es':[(0,2.23),(2.58,4.23),(4.52,6.39),(6.7,8.31),(8.64,11.62),(11.96,13.62)],
'a1_en':[(0,1.94),(2.48,4.31),(4.6,6.27),(6.7,8.72),(9.16,11.82),(12.11,13.56)],'a2_en':[(0,2.21),(2.59,4.99),(5.57,7.46),(7.87,9.64),(10.05,12.51),(12.8,14.28)],
'a3_en':[(0,2.06),(2.57,4.52),(4.9,5.64),(6.12,7.67),(8.03,10.32),(10.57,11.98)],'a4_en':[(0,2.26),(2.7,4.54),(4.98,6.46),(6.8,8.5),(8.84,11.36),(11.65,13.11)],
'a1_hi':[(0,2.02),(2.55,4.55),(5.1,6.7),(7.03,8.61),(8.89,12.28),(12.57,14.13)],'a1_bn':[(0,1.72),(2.47,4.33),(4.83,6.19),(6.59,8.14),(8.4,11.18),(11.45,12.88)],
'a2_es':[(0,2.61),(2.9,5.59),(6.09,8.04),(8.46,10.09),(10.5,13.47),(13.73,15.42)],'a3_id':[(0,2.24),(2.76,4.67),(5.18,6.58),(7.07,8.99),(9.47,12.68),(12.94,14.66)],
'a3_tl':[(.14,2.41),(2.94,5.04),(5.55,6.4),(6.82,8.22),(8.63,11.76),(12.11,13.53)],'a4_pt':[(0,2.59),(3.0,4.71),(5.04,6.53),(6.87,8.57),(8.89,12.08),(12.38,14.23)],
'a4_fr':[(0,2.18),(2.56,4.13),(4.48,5.97),(6.2,7.98),(8.23,11.28),(11.55,12.65)]}
SUST={('a1_hi',2):('hi_in',0,2.02)}  # toma repetida
for(k_,i_),(f_,a_,b_)in SUST.items():C[k_][i_]=(a_,b_)
GAP=[.05,.10,.10,.10,.08,.42];TOP=1.25
def pieza(f,a,b,k):
    a=max(0,a-.03);b+=.05
    o=S.run(['ffmpeg','-v','error','-ss',f'{a:.3f}','-t',f'{b-a:.3f}','-i',f'tts/{f}.mp3','-af',f'highpass=75,atempo={k:.4f}','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
    y=np.frombuffer(o,np.float32).copy();n=int(.008*SR);y[:n]*=np.linspace(0,1,n);y[-n*3:]*=np.linspace(1,0,n*3);return y
def nivel(y):
    import pyloudnorm as pn
    z=np.concatenate([y,y,y,y]);l=pn.Meter(SR,block_size=.2).integrated_loudness(z);return y*10**((-18-l)/20)
os.makedirs('lineas',exist_ok=True);R={}
for v in ['m1','m2','m3','m4','a1','a2','a3','a4']:
    og=[k for k in C if k[:2]==v];o=og[0];du=lambda k:[b-a+.08 for a,b in C[k]];K0=[1.1,1.1,1.04,1.04,1.12,1.1]
    sl=[max([du(o)[i]/K0[i]]+[du(k)[i]/TOP for k in og[1:]]) for i in range(6)];t=.02;T=[]
    for i in range(6):T.append([round(t,3),round(t+sl[i],3)]);t+=sl[i]+GAP[i]
    D=round(t*60)/60;hab=None
    for k in og:
        X=np.zeros(round(D*SR),np.float32);ks=[]
        for i,(a,b) in enumerate(C[k]):
            d=du(k)[i];q=K0[i] if k==o else min(TOP,max(1.0,d/sl[i],min(1.1,1.1)))
            y=nivel(pieza(SUST.get((k,i),(k,))[0],a,b,q));s=round(T[i][0]*SR);y=y[:len(X)-s];X[s:s+len(y)]+=y;ks.append(round(q,2))
        sf.write(f'voz/{k}.wav',X,SR)
        if k==o:
            h=SR//60;e=np.sqrt(np.array([np.mean(X[j*h:(j+1)*h]**2) for j in range(round(D*60))]));hab=np.clip(e/np.percentile(e,92),0,1)
        R[k]=ks
    json.dump(dict(v=v,dur=D,L=T,hab=[round(float(z),2) for z in hab]),open(f'lineas/{v}.json','w'));print(v,round(D,2),T,[R[k] for k in og])
