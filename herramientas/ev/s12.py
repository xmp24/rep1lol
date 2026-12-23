H=[.55+i*.62*(1.5 if i>1 else 1) for i in range(4)]+[w('l4',0),w('l4',1),w('l4',2)]
F=w('l10',1);H+=[a('l5')-.1+(F-.7-a('l5'))*i/27 for i in range(27)]+[F]
for k,q in enumerate(H): pon(pup(300+40*(k%6)),q-.22,.11);pon(ficha(700+60*(k%5)),q,.09)
for q in(w('l8',1),w('l9',1),w('l10',3)): pon(campana((784,988,1175)),q,.08)
pon(posa(),F,.6);pon(campana(),F+.1,.16);pon(silba(.5,480,230),w('l12',1),.045);pon(aire(.7),a('l11')-.3,.045);pon(aire(.7),a('l13')-.45,.05)
