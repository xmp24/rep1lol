S=a('l4')+1.9
pon(posa(),a('l1')+.1,.6);pon(posa(),a('l2')+.15,.6);pon(aire(.7),a('l3')-.25,.06);pon(pup(420),a('l3')-.2,.2)
pon(posa(),S,1.);pon(retumbo(.9),S,.5);pon(aire(.5),S,.07)
for i,(l,n) in enumerate((('l5',16),('l6',10))):
    for k in range(n): pon(ficha(500+30*k),w(l,1)+.9*k/n,.06)
pon(campana((784,988,1175)),w('l5',1)+.95,.1);pon(campana((784,988,1175)),w('l6',1)+.95,.1);pon(pup(700),w('l7',1),.25);pon(aire(.7),a('l7')-.2,.06)
pon(campana(),w('l9',2)-.05,.13);pon(aire(.5),a('l10')-.3,.05);pon(posa(),w('l10',2),.45);pon(posa(),w('l11',2),.45);pon(campana(),a('l12')+.3,.16);pon(aire(.8),a('l13')-.4,.05)
