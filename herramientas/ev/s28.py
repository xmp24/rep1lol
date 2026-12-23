C0=a('l3')+.35;C1=z('l4')-.1
pon(pup(900),.15,.2);pon(aire(.7),a('l3')-.2,.06)
k=C0;i=0
while k<C1: pon(ficha(900+170*(i%7)),k,.06);i+=1;k+=.045
pon(campana(),C1,.15);pon(posa(),a('l6')+.15,.6)
for k in range(12): pon(ficha(500+45*k),w('l7',0)-.2+.07*k,.06)
pon(pup(300),w('l7',0)+.75,.25);pon(motor(1.2,88),a('l8')-.1,.05);pon(aire(.8),a('l8')-.05,.08);pon(posa(),a('l8')+.6,.7)
pon(aire(.4),a('l9')-.1,.06);pon(silba(.6,1000,300),w('l9',2),.04);pon(campana(),w('l11',0),.13)
for k in range(7): pon(pup(300+40*k),a('l11')+k*.09,.12)
pon(aire(.8),a('l13')-.4,.05)
