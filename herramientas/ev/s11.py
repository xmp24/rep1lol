d=z('l3')-.5
for k in range(40): pon(ficha(380+9*k+rng.uniform(-30,30)),.15+d*k/40,.055)
pon(sube(d,180,420),.1,.02);pon(aire(1.),a('l5')-.45,.07);pon(tic(),a('l5'),.2);S0=z('l5')-.05;pon(aire(1.4,40,10),S0,.08)
for q in(w('l6',1),w('l7',3),w('l8',2)): pon(silba(.45,650,240),q,.05);pon(posa(),q,.5)
for k in range(int((w('l10',1)-S0)*5)): pon(ficha(420+8*k),S0+k*.2,.035)
pon(sube(1.6,300,900),w('l10',1)-1.4,.03);pon(campana(),w('l10',1)+.2,.17);pon(campana(),w('l12',3),.14);pon(aire(1.),a('l13')-.6,.06)
