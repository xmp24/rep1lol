V=[((a('l3')+.6,a('l4')+.2),2),((a('l5')+.3,z('l5')+.3),5),((a('l6')+.35,z('l6')+.35),6)]
pon(aire(1.),a('l3')-.1,.05)
for (q0,q1),n in V:
    pon(aire(q1-q0+.2,40,12),q0,.07)
    for i in range(14): pon(ficha(500+26*i),q0+(q1-q0)*i/14,.06)
    pon(pup(260),q1,.2)
pon(silba(.6,700,260),w('l4',0),.04)
for i in range(4): pon(posa(),w('l8',i)+.2,.55);pon(pup(300+60*i),w('l8',i)+.2,.18)
q=w('l8',3)+.3;n=0
while q<a('l10'): pon(ficha(700+18*n),q,.07);n+=1;q+=.1
pon(sube(1.4,260,640),a('l9'),.025);pon(posa(),w('l10',0)+.4,.95);pon(campana(),w('l10',1),.18);pon(aire(.25,8,4),w('l12',3)+.1,.13);pon(aire(.8),a('l13')-.4,.05)
