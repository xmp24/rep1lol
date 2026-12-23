pon(pup(440),w('l1',3),.15);pon(pup(660),w('l1',4),.17)
pon(aire(.7),a('l2')-.5,.05);pon(aire(.7),a('l3')-.5,.05);pon(aire(.9),a('l6')-.6,.06)
S6=a('l6')+.35;I=w('l7',0);S=w('l8',1);V=w('l9',0);R=w('l11',2)
pon(sube(I-S6,300,1100),S6,.035);pon(posa(),I,.6);pon(campana(),I,.12)
for q in(S,V,R): pon(posa(),q,.6);pon(campana(),q,.14)
k=I+.3
while k<R: pon(ficha(330+(18*int(k*6))%90),k,.045);k+=.16
pon(motor(V-I),I,.035);pon(silba(.4,480,250),w('l12',3),.045);pon(aire(.7),a('l13')-.45,.05)
