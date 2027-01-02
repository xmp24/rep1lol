m=open('mezcla4.py').read()
def q(a,b):
    global m
    assert a in m,a[:60];m=m.replace(a,b,1)
# voces: una cada vez, en float32 y filtradas por bloques
q("hp=butter(2,75,'high',fs=SR,output='sos');V={}\nfor lg in('en','es'):\n","hp=butter(2,75,'high',fs=SR,output='sos')\ndef voz(lg):\n")
q("    V[lg]=sosfilt(hp,v).astype(np.float32)\n","    return sosfilt(hp.astype(np.float32),v).astype(np.float32)\n")
i=m.index("m=Med();X0=SFX.copy()")
m=m[:i]+"""import gc
fu=M[M.index('def limita'):M.index('g=-14-m')]
np.save(TMP+'s.npy',SFX.astype(np.float16));del SFX;FX.clear();gc.collect()
m=Med();lm=m.integrated_loudness(MUS)
def lim(X,c):
    p=np.zeros(N,np.float32);Q=SR*10;o=64
    for h in(0,1):
        for i in range(0,N,Q):
            a=max(0,i-o);b=min(N,i+Q+o);u=np.abs(resample_poly(X[a:b,h],4,1)).reshape(-1,4).max(1)[i-a:i-a+min(Q,N-i)];p[i:i+len(u)]=np.maximum(p[i:i+len(u)],u)
    np.maximum(p,1e-9,out=p);g=np.minimum(np.float32(1),np.float32(c)/p);del p;w=int(.006*SR);return uniform_filter1d(minimum_filter1d(g,2*w+1),w)
for lg in('en','es'):
    v=voz(lg);v*=np.float32(db(-18-m.integrated_loudness(v)))
    e=np.sqrt(uniform_filter1d(v**2,int(.05*SR)));act=uniform_filter1d((e>db(-38)).astype(np.float32),int(.12*SR));del e
    X=np.load(TMP+'s.npy').astype(np.float32);X*=np.power(np.float32(10),act*np.float32(-.25))[:,None];del act
    r=np.sqrt(np.maximum(uniform_filter1d((X[:,0]**2+X[:,1]**2)/2,int(.1*SR)),1e-12));np.minimum(np.float32(1),np.float32(db(-23))/r,out=r);X*=r[:,None];del r
    X+=MUS;X+=v[:,None];del v;gc.collect();g=-14-m.integrated_loudness(X)
    for _ in range(3):
        X*=np.float32(db(g));G_=lim(X,db(-2.0));X*=G_[:,None];fin=m.integrated_loudness(X);mx=-20*np.log10(G_.min());ac=100*(G_<.89).mean();del G_;print(lg,'paso',round(fin,2),round(float(mx),1),round(float(ac),2));g=-14-fin
        if abs(g)<.04:break
    sf.write(f'/dev/shm/pla3/mz4_{lg}.flac',X,SR,subtype='PCM_16')
    print(lg,'voz -18 | musica %.1f (dif %.1f dB) | final %.2f LUFS | efectos %d | %.3f s'%(lm,-18-lm,fin,len(LOG),len(X)/SR),flush=True);del X;gc.collect()
"""
open('mezcla4.py','w').write(m)
