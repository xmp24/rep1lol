# S3: golpe inicial, caída del país en cada continente, piezas y cuenta. (línea, palabra romper, línea n, palabra n, nº países)
SG=[('sa',2,'sa',5,5),('na',1,'na',9,8),('as',1,'as',5,12),('af',1,'af',5,14),('eu',3,'eu3',0,33),('oc',0,'oc',1,1)]
q=w('l1',1)+.12;pon(posa(),q,1.1);pon(retumbo(1.),q,.45);trocea(q,1.2,26);pon(sube(.4,200,600),q-.4,.05)
for l,r,l2,k,n in SG:
    s=a(l)-.14;pon(aire(.4),s-.2,.09);pon(silba(.35,900,320),s+.05,.04);pon(posa(),s+.44,.7);b=w(l,r)-.1;f=w(l2,k)-.02;trocea(b,max(.3,f-b-.6),16)
    for i in range(n): pon(pup(430+(520*i/max(1,n-1))),b+.5+(f-b-.5)*i/max(1,n-1),.13 if n<20 else .1)
    pon(campana((784,988,1175) if n<20 else (1046.5,1318.5,1568,2093)),f,.13 if n<20 else .2)
    if n>20: pon(posa(),f,.9);pon(retumbo(.9),f,.25)
pon(aire(.7),a('tot')-.2,.08);pon(sube(.8,250,800),a('tot')+.1,.035);pon(campana(),w('tot',1),.18);pon(posa(),w('tot',1),.6)
