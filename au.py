# mezcla en BUCLE: musica estirada a L exactos con cruce en la costura, efectos que dan la vuelta, voz. -14 LUFS, pico -1
import json,subprocess as S,numpy as np,soundfile as sf,pyloudnorm as pn,os,glob,warnings
from cfg import S as C
warnings.filterwarnings('ignore');SR=48000;db=lambda v:10**(v/20);M=json.load(open('musica.json'));PI={os.path.basename(f):f for f in open('pistas.txt').read().split('\n') if f}
G=json.loads(S.run(['node','main.mjs','golpes'],capture_output=True,text=True,check=True).stdout);SF='/home/claude/frb/nv/sfx/';OUT='/dev/shm/shv/au';os.makedirs(OUT,exist_ok=True);cs={}
def ef(n,ton=1,dur=None):
    k=(n,ton,dur)
    if k not in cs:
        y,r=sf.read(SF+n+'.flac',dtype='float32');y=y.mean(1) if y.ndim>1 else y
        i=np.arange(0,len(y)-1,r/SR*ton);y=np.interp(i,np.arange(len(y)),y).astype(np.float32)
        a=np.where(np.abs(y)>.02*np.abs(y).max())[0][0];y=y[max(0,a-60):]
        if dur:y=y[:int(dur*SR)].copy();f=min(len(y),int(.12*SR));y[-f:]*=np.linspace(1,0,f)
        cs[k]=y/np.abs(y).max()
    return cs[k]
def musica(c):
    L=c['L'];r=[m for m in M if m[0]==L and c['mus'].lower() in m[1].lower() and 'slower' not in m[1]];r=r or [m for m in M if m[0]==L and c['mus'].lower() in m[1].lower()];r=r[0];s,P=r[5],r[6]
    y=np.frombuffer(S.run(['ffmpeg','-v','error','-ss',str(max(0,s-1)),'-i',PI[r[1]],'-t',str(P+3),'-af',f'aresample=48000,atempo={P/L:.6f}','-ac','2','-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2)
    k=round(min(1,s)*L/P*SR);n=L*SR;# afina la costura: desplazamiento que mejor casa final con principio
    w=2400;a=y[k-w:k].mean(1);best=max(range(-900,901,3),key=lambda d:float((a*y[k+n+d-w:k+n+d].mean(1)).sum()/(np.linalg.norm(y[k+n+d-w:k+n+d].mean(1))+1e-9)))
    z=y[k:k+n+best].copy()
    if best:z=np.stack([np.interp(np.linspace(0,len(z)-1,n),np.arange(len(z)),z[:,j]) for j in(0,1)],1).astype(np.float32)
    f=np.linspace(0,1,w)[:,None];z[-w:]=z[-w:]*np.cos(f*np.pi/2)+y[k-w:k]*np.sin(f*np.pi/2);return z,r[1]
PT={'A':[('pop_in',-15,1),('crowd_ooh',-27,1)],'ring':[('impact_punch',-13,1)],'comida':[('mud_squelch',-14,1),('whoosh_fast',-24,1.1)],'futbol':[('volley_bump',-12,1)],'pan':[('baton_slap',-13,1)],'arepa':[('boing',-15,1),('impact_punch',-17,1)],'llamas':[('whoosh_passby',-19,1),('pop_in',-17,.8)],'baile':[('whoosh_fast',-19,1),('trophy_shine',-24,1)],'pulso':[('impact_big',-16,1)],'chile':[('whoosh_heavy',-14,1)],'espagueti':[('rope_strain',-16,1),('whoosh_fast',-21,.9)],'coches':[('impact_punch',-14,.8),('whoosh_passby',-19,1)]}
AMB={'ring':'amb_stadium','futbol':'amb_stadium','pulso':'amb_gym','A':'amb_gym','baile':None}
mt=pn.Meter(SR,block_size=.4);INF={}
for k,c in C.items():
    L=c['L'];n=L*SR;g=G[k];X=np.zeros((n,2),np.float32)
    def pon(nm,t,d,ton=1,dur=None,pan=0):
        y=ef(nm,ton,dur)*db(d);i=(np.arange(len(y))+round(t*SR))%n;p=.5+.28*pan
        np.add.at(X[:,0],i,y*np.sqrt(1-p)*1.414);np.add.at(X[:,1],i,y*np.sqrt(p)*1.414)
    for j,(t,l) in enumerate(g['h']):
        for nm,d,to in PT[g['e']]:pon(nm,t,d,to*[1,1.08,.94,1.04][j%4],.9,l*-.6 if g['e']!='A' else 0)
    if g['e']=='A':
        for t in(0,2.5):pon('crowd_cheer',t,-27,1,2)
    else:
        q=g['cu'];pon('pop_in',q['like'],-13,1.2);pon('trophy_shine',q['like']+.03,-22);pon('pop_in',q['com'],-13,.9);pon('trophy_shine',q['com']+.03,-22,.9);pon('whoosh_fast',q['f']-.05,-20);pon('impact_punch',6.5,-15,1.1,.6);pon('rewind',6.5,-22,1.3,.48)
        if g['e'] in('llamas',):pon('footsteps_run_loop',0,-24,1,3.4);pon('footsteps_run_loop',3.5,-24,1,3.4)
        if g['e']=='chile':
            for t in(0,1.75,3.5,5.25):pon('whoosh_heavy',t,-21,.7,1.7)
    a=AMB.get(g['e'])
    if a:
        y=ef(a);f=SR//2
        if len(y)>n+f:
            z=y[f:f+n].copy();z[-f:]=z[-f:]*np.linspace(1,0,f)+y[:f]*np.linspace(0,1,f);z*=db(-34)/(np.sqrt((z**2).mean())+1e-9);X+=z[:,None]
    mu,nm=musica(c);mu=mu*db(-29-mt.integrated_loudness(np.tile(mu,(2,1))))
    for l in [c['or_']]+c['ext']:
        v,_=sf.read(f'voz/f/{k}_{l}.wav',dtype='float32');v=v*db(-15-mt.integrated_loudness(np.pad(v,(0,max(0,SR-len(v))))));V=np.zeros((n,2),np.float32);o=round(.03*SR);assert o+len(v)<n,(k,l);V[o:o+len(v)]=v[:,None]
        # la voz aparta un poco los efectos
        e=np.convolve(np.abs(V[:,0]),np.ones(4800)/4800,'same');duck=(1-.35*np.clip(e/.05,0,1))[:,None]
        for sfx,m in(('',mu*1.),('_sinmusica',0)):
            if sfx and l!=c['or_'] and 0:continue
            y=V+X*.8*duck+m
            for _ in range(3):
                y=y*db(-14-mt.integrated_loudness(np.tile(y,(2,1))));p=np.abs(y)
                if p.max()>.86:# limitador suave circular
                    from scipy.ndimage import maximum_filter1d,uniform_filter1d
                    h=maximum_filter1d(p.max(1),481,mode='wrap');g_=uniform_filter1d(np.minimum(1,.86/h),481,mode='wrap');y=y*g_[:,None]
            sf.write(f'{OUT}/{k}_{l}{sfx}.wav',y,SR,subtype='PCM_24')
            if not sfx:INF[f'{k}_{l}']=(round(mt.integrated_loudness(np.tile(y,(2,1))),1),round(20*np.log10(np.abs(y).max()),1),round(float(np.abs(y[0]-y[-1]).max()),3),nm)
json.dump(INF,open('au.json','w'),ensure_ascii=False)
for a,b in INF.items():print(a,*b)
