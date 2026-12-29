import json,subprocess,numpy as np,soundfile as sf,re,sys
SR=48000; SX='/home/claude/claude-render/elmapahincha/buildliga/public/sfx2/'
def rd(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
G=json.load(open('src/shorts/evs_g.json'))['msgs'];D=json.load(open('src/shorts/evs_dur.json'));P=json.load(open('src/shorts/evs_pal.json')); t=0;T={}
for m in G: t+=m['antes']; T[m['id']]=t; t+=D[m['id']]+.06
FIN=T['a18']+D['a18']+.4; NF=int(np.ceil(FIN*60)); N=NF*800; vo=np.zeros(N); fx=np.zeros(N); e=lambda k:T[k]+D[k]
def pon(b,x,t): i=max(0,int(t*SR)); x=x[:max(0,N-i)]; b[i:i+len(x)]+=x
for m in G: pon(vo,sf.read(f"public/shorts/evs/{m['id']}.wav")[0],T[m['id']])
def golpe():
    t=np.arange(int(.5*SR))/SR; x=np.sin(2*np.pi*np.cumsum(52+95*np.exp(-t*22))/SR)*np.exp(-t*8); r=np.convolve(np.random.RandomState(1).normal(size=len(t)),np.ones(14)/14,'same')*np.exp(-t*45); x=x+r; x[:60]*=np.linspace(0,1,60); return x*np.minimum(1,(t[-1]-t)/.06)
F=[]; f=lambda n,t,g:F.append((n,t,g))
S=[T['a2']+P['a2'][3],T['a5']-.1,e('a7')+.95,e('a9')+.9]; I=[T['a2'],T['a4'],T['a7'],T['a9']]
for i,(s,a) in enumerate(zip(S,I)): f('Swoosh_0%d.wav'%(i+1),a-.15,.22); f('G',s,.44); f('TOONBoing_BounceCartoony_0%d.wav'%(i+1),s+.05,.09); f('k_handleCoins.wav',s+.12,.05)
for k,s in(('a4',S[1]),('a7',S[2]),('a9',S[3])): [f('k_pepSound%d.wav'%(1 if j<2 else 3),s-.9+.3*j,.12) for j in range(3)]
f('TOONBoing_BounceCartoony_02.wav',.9,.09); f('WhooshSmall_02.wav',.5,.12); f('Swoosh_05.wav',T['a8']-.16,.24); f('Swoosh_06.wav',T['a12']-.15,.22); f('Swoosh_01.wav',T['a18']-.02,.2)
for i,k in enumerate(('a13','a14','a15','a16')): f('WhooshSmall_0%d.wav'%(i%3+1),T[k]-.1,.15); f('TOONBoing_BounceCartoony_0%d.wav'%(i+1),T[k]+.2,.12)
f('k_jingles_NES07.wav',T['a17']-.12,.07)
for n,t,g in F: x=golpe() if n=='G' else rd(SX+n); pon(fx,x/np.abs(x).max()*g,t)
m=rd('/mnt/user-data/outputs/music_lib/freepd/'+sys.argv[1]+'.mp3'); m=m[np.argmax(np.abs(m)>.01):][:N].copy(); en=np.sqrt(np.convolve(m*m,np.ones(SR)/SR,'same'))+1e-4; m*=(np.median(en)/en)**.85
rv=np.sqrt((vo[np.abs(vo)>.01]**2).mean()); m*=rv*10**(-19.6/20)/np.sqrt((m**2).mean()); m[:240]*=np.linspace(0,1,240); m[-int(.1*SR):]*=np.linspace(1,0,int(.1*SR))
x=vo+m+fx; sf.write('/tmp/evs_m.wav',np.stack([x,x],1),SR); L=lambda w:float(re.findall(r'I:\s+(-?[\d.]+)',subprocess.run(['ffmpeg','-hide_banner','-i',w,'-af','ebur128=framelog=quiet','-f','null','-'],capture_output=True,text=True).stderr)[-1]); k=-14-L('/tmp/evs_m.wav')
for _ in range(3): subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/evs_m.wav','-af',f'volume={k}dB,alimiter=limit=0.84:level=0','-ar','48000','mezcla.wav'],check=True); k+=-14-L('mezcla.wav')
print(NF,'fot',round(NF/60,2),'s LUFS',L('mezcla.wav'),'música media/1er s/máx dB',[round(20*np.log10(v/rv),1) for v in(np.sqrt((m**2).mean()),np.sqrt((m[:SR]**2).mean()),max(np.sqrt((m[i*SR:(i+1)*SR]**2).mean()) for i in range(N//SR)))])
