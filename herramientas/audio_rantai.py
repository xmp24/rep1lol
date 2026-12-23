# Efectos suaves del Short 10 (cadena humana hasta la Luna)
import json,os,sys,wave,numpy as np
SN=os.environ['SN'];raiz=sys.argv[1];SR=44100;rng=np.random.default_rng(7)
J=lambda s:json.load(open(f'{raiz}/src/shorts/{SN}{s}.json'));g=J('');D=J('_dur');P=J('_pal');t=0;T={}
for m in g['msgs']: t+=m['antes'];T[m['id']]=(t,t+D[m['id']]);t+=D[m['id']]+.06
TOT=t-.06+.55;N=int(TOT*SR);fx=np.zeros(N);w=lambda i,k:T[i][0]+P[i][k]
def pon(s,t0,v):
    i=int(max(0,t0)*SR);j=min(N,i+len(s))
    if i<N: fx[i:j]+=s[:j-i]*v
def baja(x,k): c=np.cumsum(np.concatenate((np.zeros(k),x)));return (c[k:]-c[:-k])/k
def aire(d,v0=60,v1=12):
    n=int(d*SR);x=rng.normal(0,1,n);a=baja(x,v0)*np.sqrt(v0);c=baja(x,v1)*np.sqrt(v1);u=np.linspace(0,1,n);return (a*(1-u)+c*u)*np.sin(np.pi*u)**2
def ficha(f): x=np.arange(int(.05*SR))/SR;return (np.sin(2*np.pi*f*x)+.4*np.sin(2*np.pi*f*2.7*x))*np.exp(-x/.009)
def pup(f): x=np.arange(int(.1*SR))/SR;return np.sin(2*np.pi*f*x*(1+1.6*x))*np.exp(-x/.028)*np.minimum(1,x/.003)
def posa():
    n=int(.22*SR);x=np.arange(n)/SR;return (np.sin(2*np.pi*(95-120*x)*x)*np.exp(-x/.05)+.8*baja(rng.normal(0,1,n+6),6)[:n]*np.exp(-x/.018))*np.minimum(1,x/.002)
def sube(d,a=260,b=900): n=int(d*SR);x=np.arange(n)/SR;f=a+(b-a)*(x/d)**1.6;return np.sin(2*np.pi*np.cumsum(f)/SR)*np.minimum(1,x/.1)*np.minimum(1,(d-x)/.08)
def campana():
    o=np.zeros(int(1.3*SR))
    for k,f in enumerate((1046.5,1318.5,1568)): x=np.arange(int(.9*SR))/SR;i=int(k*.07*SR);o[i:i+len(x)]+=np.sin(2*np.pi*f*x)*np.exp(-x/.22)
    return o
def baj2(): x=np.arange(int(.5*SR))/SR;f=420-300*x;return np.sin(2*np.pi*np.cumsum(f)/SR)*np.minimum(1,x/.02)*np.exp(-x/.2)
for k in range(6): pon(pup(300+60*k),.1+k*.14,.12)
pon(posa(),T['h3'][1]+.02,.8);G=w('a2',5)-.05
c0,c1=T['a1'][0]-.12,T['a1'][1]-.2
for k in range(34): pon(ficha(650+22*k+rng.uniform(-40,40)),c0+(c1-c0)*(k/34),.1)
for k in range(14): pon(pup(360+30*k),T['a2'][0]+.3+(G-T['a2'][0]-.3)*k/14,.07)
pon(posa(),G,.7);pon(aire(1.3),G,.07);pon(sube(1.1),G,.035)
for i in('b1','b2','b3'): pon(baj2(),T[i][0]-.1,.11)
for i in('b1','b2','c1','d1'): pon(aire(.7),T[i][1]-.15,.035)
TO=T['c3'][0]+.2;d=TO-T['c2'][0];pon(sube(d,220,620),T['c2'][0],.03);pon(posa(),TO,1);pon(campana(),TO+.05,.16)
pon(aire(1.0),T['d1'][0]-.15,.05);pon(aire(.9),T['d2'][0]-.65,.05)
for k in range(16): pon(ficha(700+45*k),T['d2'][0]+(T['d2'][1]-T['d2'][0])*k/16,.09)
pon(campana(),T['d2'][1]-.1,.09);pon(aire(1.1),T['e1'][0]-.95,.06);pon(aire(.8),TOT-.8,.03)
fx=np.tanh(fx*.85);fx[-int(.1*SR):]*=np.linspace(1,0,int(.1*SR));pcm=(np.repeat(fx[:,None],2,1)*32767).astype('<i2')
with wave.open(f'{raiz}/public/shorts/{SN}/fx.wav','w') as f: f.setnchannels(2);f.setsampwidth(2);f.setframerate(SR);f.writeframes(pcm.tobytes())
print('ok',round(TOT,2),'pico',round(float(np.abs(fx).max()),2))
