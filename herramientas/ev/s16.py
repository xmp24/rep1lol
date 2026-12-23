TM=w('l1',4);pon(silba(.5,500,1000),TM,.05);pon(splash(),TM+.55,.3)
k=TM+1.2
while k<z('l12'): pon(aire(1.5,90,40),k,.03);k+=1.25
A=a('l6');pon(retumbo(1.8),A+.3,.5);pon(retumbo(1.6),A+1.45,.45);pon(aire(3.2,20,8),A-.1,.06)
for q in range(7): pon(splash(),A+.3+q*.42,.07)
pon(posa(),w('l8',0),.4);pon(campana(),w('l8',0)+.05,.15);pon(pup(500),w('l9',1),.16);pon(aire(.4),w('l9',1),.06);pon(silba(.4,480,250),w('l10',1),.04)
pon(aire(1.1),a('l11')-.3,.05);pon(retumbo(1.4),a('l12')-.1,.35)
for q in range(18): pon(ficha(380+16*q),a('l12')+q*.1,.05)
pon(aire(.8),a('l13')-.45,.05)
