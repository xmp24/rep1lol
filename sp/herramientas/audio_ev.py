# Efectos suaves por eventos: SN=sN python audio_ev.py <raiz> ; los tiempos van en herramientas/ev/sN.py (usa a(i) z(i) w(i,k) y los instrumentos)
import json,os,sys,wave,numpy as np
SN=os.environ['SN'];raiz=sys.argv[1];SR=44100;rng=np.random.default_rng(7)
J=lambda s:json.load(open(f'{raiz}/src/shorts/{SN}{s}.json'));g=J('');D=J('_dur');P=J('_pal');t=0;T={}
for m in g['msgs']: t+=m['antes'];T[m['id']]=(t,t+D[m['id']]);t+=D[m['id']]+.06
TOT=t-.06+.5;N=int(TOT*SR);fx=np.zeros(N);a=lambda i:T[i][0];z=lambda i:T[i][1];w=lambda i,k:T[i][0]+P[i][k]
X=lambda d:np.arange(int(d*SR))/SR
def pon(s,t0,v):
    i=int(max(0,t0)*SR);j=min(N,i+len(s))
    if i<N: fx[i:j]+=s[:j-i]*v
def baja(x,k): c=np.cumsum(np.concatenate((np.zeros(k),x)));return (c[k:]-c[:-k])/k
def aire(d,v0=60,v1=12): n=int(d*SR);x=rng.normal(0,1,n);p=baja(x,v0)*np.sqrt(v0);c=baja(x,v1)*np.sqrt(v1);u=np.linspace(0,1,n);return (p*(1-u)+c*u)*np.sin(np.pi*u)**2
def ficha(f): x=X(.05);return (np.sin(2*np.pi*f*x)+.4*np.sin(2*np.pi*f*2.7*x))*np.exp(-x/.009)
def pup(f): x=X(.1);return np.sin(2*np.pi*f*x*(1+1.6*x))*np.exp(-x/.028)*np.minimum(1,x/.003)
def posa(): x=X(.22);n=len(x);return (np.sin(2*np.pi*(95-120*x)*x)*np.exp(-x/.05)+.8*baja(rng.normal(0,1,n+6),6)[:n]*np.exp(-x/.018))*np.minimum(1,x/.002)
def sube(d,f0=260,f1=900): x=X(d);f=f0+(f1-f0)*(x/d)**1.6;return np.sin(2*np.pi*np.cumsum(f)/SR)*np.minimum(1,x/.1)*np.minimum(1,np.maximum(0,d-x)/.08)
def silba(d,f0=1250,f1=630): x=X(d);f=f0+(f1-f0)*(x/d)**1.3;return np.sin(2*np.pi*np.cumsum(f)/SR+.6*np.sin(2*np.pi*7*x))*np.minimum(1,x/.12)*np.minimum(1,np.maximum(0,d-x)/.05)
def campana(notas=(1046.5,1318.5,1568)):
    o=np.zeros(int(1.3*SR))
    for k,f in enumerate(notas): x=X(.9);i=int(k*.07*SR);o[i:i+len(x)]+=np.sin(2*np.pi*f*x)*np.exp(-x/.22)
    return o
def retumbo(d): x=X(d);n=len(x);s=baja(baja(rng.normal(0,1,n+400),180),120)[:n];s=s/(np.abs(s).max()+1e-9);return s*np.minimum(1,x/.05)*np.exp(-x/(d*.35))*np.minimum(1,np.maximum(0,d-x)/.1)
def fuego(): # cohete: soplo, estallido apagado y chispas
    o=np.zeros(int(1.3*SR));s=aire(.42,30,10);o[:len(s)]+=s*.12;b=posa();i=int(.42*SR);o[i:i+len(b)]+=b*.7
    for k in range(16): f=ficha(1800+rng.uniform(0,1500));j=i+int((.05+rng.uniform(0,.6))*SR);o[j:j+len(f)]+=f*.09*(1-k/20)
    return o
def llama(): x=X(.3);n=len(x);return baja(rng.normal(0,1,n+14),14)[:n]*3.2*np.minimum(1,x/.03)*np.exp(-x/.08)
def tic(): return ficha(1500)
def splash(): x=X(.5);n=len(x);return baja(rng.normal(0,1,n+4),4)[:n]*np.minimum(1,x/.01)*np.exp(-x/.12)+.5*np.sin(2*np.pi*(300+500*x)*x)*np.exp(-x/.07)
def motor(d,f=92): x=X(d);u=x/d;return (np.sin(2*np.pi*f*x)+.5*np.sin(2*np.pi*f*2.02*x)+.3*baja(rng.normal(0,1,len(x)+30),30)[:len(x)]*6)*np.sin(np.pi*u)**.7
def trocea(t0,d,n=18): # país que se deshace y llena casillas
    s=baja(rng.normal(0,1,int(.16*SR)),3);pon(s*np.hanning(len(s)),t0-.04,.2)
    for k in range(n): pon(ficha(700+900*k/n+rng.uniform(-60,60)),t0+.5+d*k/n,.12)
exec(open(f'{raiz}/herramientas/ev/{'M' if SN[:2]=='M_' else 'N1g' if SN[:2]=='N1' and SN!='N1_in' else SN[:2]}.py').read())
pon(aire(.8),TOT-.8,.03);fx=np.tanh(fx*.85);fx[-int(.1*SR):]*=np.linspace(1,0,int(.1*SR));pcm=(np.repeat(fx[:,None],2,1)*32767).astype('<i2')
with wave.open(f'{raiz}/public/shorts/{SN}/fx.wav','w') as f: f.setnchannels(2);f.setsampwidth(2);f.setframerate(SR);f.writeframes(pcm.tobytes())
print('ok',round(TOT,2),'pico',round(float(np.abs(fx).max()),2))
