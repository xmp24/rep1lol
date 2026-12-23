pon(silba(.7),0,.05);pon(posa(),.75,1.1);pon(posa(),1.2,.5);pon(pup(300),w('l2',1),.12);pon(silba(.4,500,250),w('l3',1),.05)
pon(aire(.9),z('l4')-.45,.07);pon(silba(.7,500,1100),z('l4')-.4,.04);pon(aire(.7),a('l5')-.35,.04)
LL=z('l7')-.55
for k in range(1,11): pon(silba(.4,1200-40*k,700),LL+k*.17+.15,.018);pon(pup(260+35*k),LL+k*.17+.6,.13)
for k in range(11): trocea(a('l8')+.3+.27*k,.12,5)
pon(campana(),a('l9')-.05,.13);pon(silba(.5,480,230),w('l10',1)-.1,.05);pon(aire(.7),a('l12')-.3,.04);pon(aire(.7),a('l13')-.5,.05)
