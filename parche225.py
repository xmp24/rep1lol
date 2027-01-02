import json,os
D=json.load(open('linea.json'));x=D['L'][225];J=json.load(open('voz/cortes.json'))['225']
d=J['v1']-J['v0'];t0=x['s0']+.34;k=J['v0']+0
# tiempos de whisper en cr.mp3 (225 empieza tras 44, 56 y dos huecos de .6)
C=json.load(open('voz/cortes.json'));o=C['44']['len']+C['56']['len']+1.2+J['v0']
W=json.load(open('voz/cr.json'))[-10:];cap='Eight million square kilometers. He did not move an inch.'.split()
w=[[c,round(t0+max(0,a-o),3),round(t0+min(d,b-o),3)] for c,(a,b,_) in zip(cap,W)];w[0][1]=round(t0,3);w[-1][2]=round(t0+d,3)
x.update(t0=round(t0,3),t1=round(t0+d,3),w=w);assert x['t1']<x['s1']-.1
json.dump(D,open('linea.tmp','w'),ensure_ascii=False);os.replace('linea.tmp','linea.json');print(x)
