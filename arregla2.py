import re,json
src=open('arregla.py').read();pre=src.split("y=carga('voz/p2s.mp3')")[0];exec(pre)
y=carga('voz/p1s.mp3')
for i,a,b in[(66,47.95,49.85),(67,50.03,51.6),(68,51.74,53.1),(69,53.25,56.2),(70,56.55,57.95),(71,58.32,62.85),(72,63.38,66.12),(73,66.28,68.33)]:pon(i,y[int(a*SR):int(b*SR)])
y=carga('voz/p0s.mp3')
h=240;e=10*np.log10((y[:len(y)//h*h].reshape(-1,h)**2).mean(1)+1e-10);print([int(v) for v in e[int(58.2*200):int(60.7*200):6]])
pon(23,y[int(58.45*SR):int(59.77*SR)]);pon(24,y[int(59.78*SR):int(60.5*SR)]);pon(25,y[int(60.5*SR):int(64.72*SR)])
sf.write('/dev/shm/w.wav',y[int(59.78*SR):int(60.5*SR)],SR);S.run('ffmpeg -v error -y -i /dev/shm/w.wav -af rubberband=tempo=0.55 /dev/shm/w2.wav',shell=True);pon(24,carga('/dev/shm/w2.wav'))
x=carga('voz/pxs.mp3');z=x[int(4.1*SR):int(6.12*SR)];e=10*np.log10((z[:len(z)//h*h].reshape(-1,h)**2).mean(1)+1e-10);print([int(v) for v in e[::10]]);m0=int((np.argmin(np.convolve(e[120:300],np.ones(9)/9,'same'))+120)*h);print('corte NO',m0/SR)
parts={242:[(.0,1.1),(1.35,2.5),(2.7,3.93)],266:[(4.1,4.1+m0/SR),(4.1+m0/SR,6.12),(6.36,7.6)]}
L0=carga('voz/p7s.mp3');
for i,rs in parts.items():
    z,_=sf.read(f'voz/l/{i}.wav');a=int(J[str(i)]['v0']*SR);o=np.zeros(len(z)+2*SR);o[:len(z)]+=z
    for n,(p,q) in enumerate(rs):
        w=x[int(p*SR):int(q*SR)];u,v=trim(w);w=niv(w[u:v]);d=a+int(.03*n*SR);w=w[:len(o)-d];o[d:d+len(w)]+=w*.7
    pon(i,o)
json.dump(J,open('voz/cortes.json','w'));print({i:round(J[str(i)]['v1']-J[str(i)]['v0'],2) for i in(23,24,25,66,67,68,69,70,71,72,73,242,266)})
