G3=json.load(open(f'{raiz}/src/shorts/s3_fichas.json'))[SN];iso=SN[3:]
q=min(.75,w('l1',min(2,len(P['l1'])-1)))+.05;pon(posa(),q,1.);pon(retumbo(1.),q,.4);trocea(q,1.2,26);pon(sube(.35,200,600),max(0,q-.4),.05)
G4=json.load(open(f'{raiz}/src/shorts/{SN}_geo.json'))['m']
for c in G3['conts']:
    n=G4[c['k']]['n'];s=a(c['linea'])-.14;pon(aire(.4),s-.2,.09);pon(silba(.35,900,320),s+.05,.035);pon(posa(),s+.44,.65);b=w(c['linea'],c['rompe'])-.1;f=w(c['nLinea'],c['nW'])-.02;trocea(b,max(.3,f-b-.6),16)
    for i in range(n): pon(pup(430+(520*i/max(1,n-1))),b+.5+max(.05,f-b-.5)*i/max(1,n-1),.13 if n<20 else .09)
    pon(campana((784,988,1175) if n<20 else (1046.5,1318.5,1568,2093)),f,.13 if n<20 else .18)
    if n>20: pon(posa(),f,.8);pon(retumbo(.9),f,.22)
pon(aire(.7),a('tot')-.2,.08);pon(sube(.6,250,800),a('tot')+.05,.03);pon(campana(),w('tot',1),.17);pon(posa(),w('tot',1),.55)
