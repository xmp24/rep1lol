pon(pup(150),.1,.22);pon(pup(135),.25,.2);C0=a('l4')-.1;C1=z('l4')-.1
for k in range(46): pon(pup(170+3*k+rng.uniform(-15,15)),C0+.3+(C1-C0-.35)*k/46,.12)
pon(posa(),C1,1.1);pon(campana(),C1+.1,.14);R0=w('l6',0);R1=a('l8')+.8;pon(motor(R1-R0+1.,70),R0,.07)
for q in(a('l7')+.1,a('l7')+.28,a('l8')-.1):
    x=X(.16);pon((np.sin(2*np.pi*420*x)+np.sin(2*np.pi*530*x))*np.minimum(1,x/.01)*np.minimum(1,(.16-x)/.04),q,.05)
pon(posa(),w('l8',1),.6);pon(pup(520),w('l9',2)-.15,.15);pon(aire(.5),a('l11')-.1,.06)
for k in range(13): pon(ficha(1500+70*k),a('l12')-.1+1.2*(k+1)/13,.1)
pon(aire(.7),a('l13')-.4,.05)
