# voz/l0 (original) + voz/r42,52,107,121,267 nuevas -> voz/l con los silencios internos recortados. Actualiza cortes.json
import json,os,shutil,numpy as np,soundfile as sf,subprocess as S,pyloudnorm as pn,warnings
warnings.filterwarnings('ignore');SR=48000
if not os.path.exists('voz/l0'):shutil.copytree('voz/l','voz/l0');shutil.copy('voz/cortes.json','voz/cortes0.json')
J=json.load(open('voz/cortes0.json'));G=json.load(open('lin.json'));F=json.load(open('voz/frases.json'));m=pn.Meter(SR,block_size=.4)
OB={42:-18,52:-18,107:-18,121:-18,267:-18};ESP={40:.5,261:.5,301:.42,304:.42,313:.4,340:.4,316:.36,206:.34}
tot=0;rec=[]
for k in J:
    i=int(k);r=f'voz/r{i}.mp3'
    if i in OB:
        y=np.frombuffer(S.run(['ffmpeg','-v','error','-i',r,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
        e=10*np.log10((y[:len(y)//240*240].reshape(-1,240)**2).mean(1)+1e-10);v=np.where(e>np.percentile(e,95)-36)[0];a0=v[0]*.005;b0=(v[-1]+1)*.005;a=max(0,a0-.09);z=y[int(a*SR):int(min(len(y)/SR,b0+.22)*SR)].copy()
        v0=a0-a;v1=b0-a;q=z[int(v0*SR):int(v1*SR)];lu=m.integrated_loudness(np.tile(q,int(np.ceil(3*max(len(q),SR//2)/len(q)))));z=z*10**((OB[i]-lu)/20);z=np.clip(z,-.95,.95);z[:480]*=np.linspace(0,1,480);z[-2400:]*=np.linspace(1,0,2400);W=[]
    else:z,_=sf.read(f'voz/l0/{i}.wav');v0=J[k]['v0'];v1=J[k]['v1'];W=F.get(k,[])
    h=240;e=20*np.log10(np.sqrt((z[:len(z)//h*h].reshape(-1,h)**2).mean(1))+1e-7);s=e<e.max()-38
    C=[];x=int(v0*200)+1;n=int(v1*200)-2
    while x<n:
        if s[x]:
            q=x
            while q<len(s) and s[q]:q+=1
            if q<n:
                t0,t1=x/200,q/200;pre=[w for w in W if (w[0]+w[1])/2<(t0+t1)/2];u=pre[-1][2].strip() if pre else ''
                cap=G[i]['cap'];lim=.26 if u[-1:] in '.!?' and u else .17 if u[-1:]==',' else .13
                if i in ESP:lim=max(lim,ESP[i])
                elif '...' in cap and u[-1:] not in '.!?':lim=.2
                if i in OB:lim=.3
                if t1-t0>lim+.03:C.append((t0+lim/2,t1-lim/2))
            x=q
        else:x+=1
    if C:
        o=z[:int(C[0][0]*SR)]
        for j,(a,b) in enumerate(C):
            n2=z[int(b*SR):int(C[j+1][0]*SR) if j+1<len(C) else len(z)].copy();f=240
            if len(o)>f and len(n2)>f:w=np.linspace(0,1,f);o=np.concatenate([o[:-f],o[-f:]*(1-w)+n2[:f]*w,n2[f:]])
            else:o=np.concatenate([o,n2])
        q=(len(z)-len(o))/SR;v1-=q;tot+=q;z=o;rec.append((i,round(q,2)))
    sf.write(f'voz/l/{i}.wav',z.astype(np.float32),SR,subtype='PCM_16');J[k].update(v0=round(v0,3),v1=round(v1,3),len=len(z)/SR)
json.dump(J,open('voz/cortes.json','w'));print('recortado',round(tot,1),'s en',len(rec),'frases',rec)
