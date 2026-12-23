F=json.load(open(f'{raiz}/src/shorts/s1_fichas.json'))[SN];M=F['mom'];n0=0;t0=0;Q=[]
for n,f,p in F['hitos']:
    t1=w(f,p)+.1
    for k in range(n0+1,n+1): Q.append(t1 if n0==0 else t0+(t1-t0)*(k-n0)/(n-n0))
    n0,t0=n,t1
ul=-9
for i,q in enumerate(Q):
    d=min(q-Q[i-1] if i else 9,9)
    if d>=.3: pon(aire(.4),q-.4,.05);pon(posa(),q,.85);pon(ficha(500+40*min(i,14)),q+.03,.12)
    elif q-ul>=.085: pon(ficha(520+700*i/len(Q)),q,.1);ul=q
pon(posa(),Q[-1],.7);pon(aire(1.7,40,14),.75,.06);pon(aire(.6),a(M['mide'])-.1,.05);pon(sube(.5,300,700),a(M['mide'])+.1,.03)
pon(sube(.6,240,520),a(M['hueco'])+.2,.03);pon(sube(.9,300,980),a(M['aprieta'])+.3,.04);tf=a(M['final'])-.05
pon(posa(),tf,1.);pon(campana(),tf+.05,.2);pon(aire(1.2),tf+.2,.05)
for o in F['otros']: pon(posa(),w(o['frase'],o['palabra'])-.02,.5);pon(pup(620),w(o['frase'],o['palabra']),.18)
pon(aire(.8),a(M['preg'])-.3,.05)
