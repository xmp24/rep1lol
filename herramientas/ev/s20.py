N1=w('l1',3)-.08;N2=w('l5',3)+.62;N3=w('l9',3)-.08
for q in(w('l1',0),w('l1',1),w('l1',2),w('l5',1),w('l5',2),w('l5',3),w('l9',0),w('l9',1),w('l9',2)): pon(tic(),q,.22);pon(pup(520),q,.08)
for q,n in((N1,9),(N2,8),(N3,9),(a('l10')-.2,14),(a('l12')+.6,6)):
    pon(campana(),q,.12)
    for k in range(n): pon(fuego(),q-.42+(k*.12 if k<3 else rng.uniform(0,3)),.42)
pon(motor(w('l5',0)+.3-a('l4')),a('l4')-.1,.05);pon(motor(a('l9')-.1-w('l7',2)),w('l7',2)-.1,.05)
for i in('l2','l3','l12','l13'): pon(aire(.7),a(i)-.4,.045)
for k in range(24): pon(tic(),a('l4')+k*.095,.05);pon(tic(),w('l7',2)+k*.1,.05)
