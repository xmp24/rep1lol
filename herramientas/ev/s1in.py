# caídas (mismos hitos que la ficha)
H=[(1,'a1',2),(2,'a2',2),(3,'a2',3),(4,'a4',0),(5,'a4',3),(6,'a5',1),(12,'a7',5),(13,'a8',1)];n0=0;t0=0;Q=[]
for n,f,p in H:
    t1=w(f,p)+.1
    for k in range(n0+1,n+1): Q.append(t1 if n0==0 else t0+(t1-t0)*(k-n0)/(n-n0))
    n0,t0=n,t1
for i,q in enumerate(Q):
    pon(aire(.4),q-.4,.05);pon(posa(),q,.9 if i<6 or i==12 else .6);pon(ficha(500+60*i),q+.03,.12)
pon(aire(1.9,40,14),.75,.06);pon(posa(),w('a2',1)+.15,.6)
pon(aire(.6),a('a3')-.1,.05);pon(sube(.5,300,700),a('a3')+.1,.03);pon(silba(.45,700,300),a('a6')+.05,.05);pon(retumbo(.7),Q[12],.25)
pon(sube(.6,240,520),a('a10')+.2,.03);pon(sube(.9,300,980),a('a11')+.5,.045);tf=a('a12')-.05
pon(posa(),tf,1.);pon(campana(),tf+.05,.2);pon(aire(1.2),tf+.2,.05);pon(posa(),a('a13'),.6);pon(pup(520),w('a13',3),.2);pon(pup(780),w('a13',4),.2);pon(aire(.8),a('a14')-.3,.05)
