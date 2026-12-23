F=json.load(open(f'{raiz}/src/shorts/{SN}_cfg.json'));L=F['L'];TL=z('l1')-.75;c=F['cae'];TA=a(c)+(z(c)-a(c))*.42
pon(retumbo(1.4),0,.35)
for k in range(7): pon(pup(170+18*k),.05+k*.12,.07)
pon(posa(),TL,.6);pon(aire(1.3,50,8),TL,.13);pon(sube(.8,200,650),TL,.05);pon(splash(),TL+.1,.16)
for i in range(int((TA-TL)/1.1)): pon(aire(1.2),TL+.9+i*1.05,.05)
pon(silba(.6,900,260),TA-.6,.09);pon(posa(),TA,1.1);pon(retumbo(1.3),TA,.55);pon(splash(),TA+.03,.32)
for k in range(8): pon(pup(300+55*(k%5)),TA+.12+k*.06,.1)
for i,e in enumerate(L[1:],1):
    t0=a(e['l']);D=z(e['l'])-t0;m=e.get('g',{}).get('mov');pon(aire(.55),t0-.28,.05)
    if e.get('dato') or e.get('puestos') or e.get('flags') or e.get('reloj'): pon(pup(620),t0,.08)
    if e.get('puestos'):
        for k in range(3): pon(ficha(700+200*k),t0+.1+k*(.55 if F['k']=='es' else .16),.3)
    if e.get('flags'):
        for k in range(7): pon(ficha(600+90*k),t0+.1+k*.17,.28)
    if e.get('reloj'):
        for k in range(14): pon(tic(),t0+.6+k*.09,.09)
        pon(campana(),t0+D*.85,.1)
    if m in('orbita','malabar'):
        for k in range(6): pon(ficha(700+90*(k%4)),t0+k*.22,.07)
    if m in('cae','flota','globo'):
        for k in range(4): pon(pup(360+50*k),t0+k*.2,.08)
        pon(splash(),t0+.15,.1)
    if m=='crece': pon(aire(1.6,50,8),t0,.16);pon(retumbo(1.2),t0,.18)
    if e.get('picos'): pon(posa(),t0+.05,.7);pon(posa(),t0+.25,.9);pon(retumbo(.8),t0+.1,.25)
    if e.get('abrazo'): pon(campana(),t0,.18)
pon(campana(),a(L[-2]['l'])+.1,.1);pon(pup(700),a(L[-1]['l'])+.08,.1)
