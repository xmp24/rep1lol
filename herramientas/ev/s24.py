V0=a('l2')+.9;V1=w('l3',2)+.1
pon(aire(V1-V0,50,14),V0,.09);pon(silba(V1-V0-.2,900,300),V0,.035);pon(posa(),V1-.03,1.);pon(retumbo(1.),V1,.45);pon(campana(),w('l3',3),.12)
pon(splash(),w('l4',3),.14);pon(splash(),w('l5',2),.12)
for i in range(22): pon(ficha(480+28*i),a('l6')+.07*i,.06)
pon(campana((784,988,1175)),a('l6')+1.5,.12);pon(aire(.5),a('l7')+.25,.05);pon(silba(.5,480,230),w('l8',1),.045);pon(pup(300),w('l9',1),.18)
for k in range(14): pon(pup(260+30*(k%5)),a('l10')+.7+k*.09,.07)
pon(posa(),a('l11')-.3,.5);pon(aire(.9),a('l13')-.5,.06)
