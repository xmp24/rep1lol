B0=a('l4')-.35;B1=z('l5');F0=w('l11',2)+.1
pon(aire(1.1),w('l3',2)-.1,.06);pon(silba(.9,900,260),w('l3',2)-.1,.035);pon(aire(B1-B0,50,14),B0,.09)
for k in range(38): pon(ficha(700-9*k),B0+.3+(B1-B0-.4)*k/38,.05)
pon(campana(),w('l7',1),.13);pon(pup(170),a('l8'),.2);pon(pup(190),a('l8')+.16,.18)
k=a('l8')
while k<z('l9')-.15: pon(posa(),k,.2);k+=.3
for q in(a('l11'),a('l11')+.25,w('l11',2)-.3): pon(ficha(1900),q,.1);pon(ficha(2300),q+.06,.08)
pon(aire(2.4,18,8),F0,.1);pon(retumbo(2.),F0,.35)
for q in range(8): pon(splash(),F0+.3+q*.26,.07)
k=a('l12')-.1
while k<z('l12')+.3: pon(posa(),k,.22);k+=.16
pon(aire(.8),a('l13')-.5,.05)
