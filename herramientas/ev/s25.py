VA=[w('l4',0),w('l4',2),w('l5',0),w('l5',1),a('l6'),w('l5',2)]
for q in VA:
    pon(aire(.9),q,.07)
    for i in range(12): pon(pup(240+22*(i%6)),q+.35+i*.05,.06)
pon(posa(),a('l6')+1,.9);pon(aire(.5),a('l7')-.25,.06)
for k in range(26): pon(ficha(500+20*(k%9)),a('l7')-.05+k*.035,.05)
pon(campana(),w('l8',0),.15);pon(sube(.6,300,700),a('l10'),.035);pon(silba(.5,480,230),w('l11',1),.045)
pon(aire(1.2),w('l12',3)-.1,.09)
for i in range(14): pon(pup(420-14*i),w('l12',3)+.05*i,.06)
pon(aire(.8),a('l13')-.5,.05)
