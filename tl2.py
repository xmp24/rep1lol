import json,subprocess,numpy as np,soundfile as sf
G=json.load(open('g2.json'));L,A,TU,K=G['L'],G['A'],G['TU'],G['K'];SR=48000;import sys;VN,VP,XG=[float(x) for x in sys.argv[1:4]]
def vel(x,v): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar','48000','-ac','1','-i','-','-af',f'atempo={v}','-f','f32le','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stdout,np.float32).astype(float)
def lim(x): n=len(x)//240;e=np.sqrt((x[:n*240].reshape(n,240)**2).mean(1));on=np.where(e>max(np.percentile(e,95)*.05,1e-3))[0];return x[max(0,on[0]*240-1200):on[-1]*240+3000]
ci={a['i']:a for a in A};cj={a['j']:a for a in A};VO={};AU={};t=.12;I=[];pr=None
for k,l in enumerate(L):
    x=lim(vel(sf.read(f'/home/claude/tts/wb/{l["id"]}.wav')[0],VN if l['c']=='N' else VP));f=SR//60;m=len(x)//f;en=np.sqrt((x[:m*f].reshape(m,f)**2).mean(1));en=(en/(np.percentile(en,95)+1e-9)).clip(0,1);VO[l['id']]=dict(c=l['c'],env=[round(float(v),2) for v in en]);AU[l['id']]=x*.11/np.sqrt((x[np.abs(x)>.01]**2).mean());d=round(len(x)/SR,2)
    if k:
        g=.16
        if l['r']!=L[k-1]['r']: g=.80
        elif k in ci: g=.50
        if k in cj and cj[k]['tipo']=='compra': g=.95      # se ve la bandera extenderse
        t+=g*XG
    I.append(dict(id=l['id'],c=l['c'],t=round(t,3),d=d,r=l['r'],to=l['to'],tx=l['tx']));t+=d
for a in A:
    a['t']=round(I[a['i']]['t']+I[a['i']]['d']-.10,3);a['r']=L[a['i']]['r']
CH=[]
for r in range(K+2): ls=[l for l in I if l['r']==r];CH.append(dict(r=r,t0=round(ls[0]['t']-(.5 if r else 0),2),b=TU[r-1]['b'] if 0<r<K else ''))
FIN=round(t+.75,2)
for a,b in zip(CH,CH[1:]): a['t1']=b['t0']
CH[-1]['t1']=FIN
fin=[l for l in I if l['r']==K][-1];TODO=round(fin['t']+fin['d']+.15,2)
FX=[]
for i,c in enumerate(CH[1:]): FX.append((['Swoosh_01.wav','Swoosh_04.wav'][i%2],c['t0']-.05,.12))
for i,a in enumerate(A):
    if a['tipo']=='compra': FX+=[('k_handleCoins.wav',a['t']+.05,.13),('WhooshSmall_02.wav',a['t']+.1,.13),(['TOONBoing_BounceCartoony_01.wav','TOONBoing_BounceCartoony_02.wav','TOONBoing_BounceCartoony_03.wav'][i%3],a['t']+1.15,.10)]
FX+=[('Swoosh_05.wav',TODO,.3),('k_powerUp2.wav',TODO+.2,.14)]
json.dump(dict(I=I,CH=CH,A=A,TU=TU,TODO=TODO,FX=FX,FIN=FIN,K=K),open('tl.json','w'),ensure_ascii=False);json.dump(VO,open('vo_es.json','w'));np.savez('au.npz',**AU);print('FIN',FIN,'TODO',TODO)
