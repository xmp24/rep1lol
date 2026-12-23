F=json.load(open(f'{raiz}/src/shorts/{SN.lower()}_cfg.json'));T0=z('l1')-.12
pon(retumbo(1.5),0,.42)
for k in range(9): pon(pup(170+18*k),.15+k*.15,.08)
pon(posa(),T0+.22,1.);pon(splash(),T0+.2,.34);pon(splash(),T0+.38,.22);pon(aire(1.1),T0+.05,.1);pon(silba(.7,900,240),T0-.1,.06)
for k in range(6): pon(pup(430+60*(k%3)),T0+.38+k*.09,.12)
for k in range(12): pon(tic(),a('l2')+.5+k*.09,.06)
for e in F['esc']:
    t0=a(e['l']);pon(aire(.62),t0-.3,.07);pon(pup(620),t0-.02,.1);q=e['gag']
    if q=='camion': pon(motor(.6,120),t0-.25,.1);pon(posa(),t0+.4,.7);pon(splash(),t0+.42,.3)
    if q=='luces':
        for k in range(7): pon(ficha(2300+300*(k%2)),t0+.02+k*.055,.13)
        pon(silba(.5,500,140),t0+.1,.07)
        for k in range(9): pon(ficha(2900),t0+.7+k*.13,.05)
    if q=='cajas':
        for k in range(5): pon(silba(.45,900,420),t0-.35+k*.36,.03);pon(splash(),t0+.27+k*.36,.15);pon(posa(),t0+.27+k*.36,.25)
    if q=='maletas':
        for k in range(5): pon(pup(330+50*k),t0-.25+k*.08,.1)
        pon(motor(1.4,150),t0-.2,.05);pon(posa(),w(e['l'],4)+.08,.8)
    if q=='criquet':
        for k in range(2): pon(ficha(520),t0+.3+k*1.05,.5);pon(posa(),t0+.3+k*1.05,.45);pon(splash(),t0+1.0+k*1.05,.16)
X0=a(F['export']['l']);pon(aire(.6),X0-.3,.07)
for k in range(10): pon(pup(380+25*k),X0-.3+k*.035,.07)
for k in range(4): pon(splash(),w(F['export']['l'],1)+.4+k*.12,.15);pon(pup(260-20*k),w(F['export']['l'],1)+.15+k*.12,.1)
h=F['hecho']['l'];c=w(h,3);pon(retumbo(1.),a(h)-.1,.22);pon(posa(),c,1.);pon(retumbo(1.2),c,.45)
for k in range(8): pon(pup(220+45*k),c+.05+k*.05,.08)
m=F['monte']['l'];pon(aire(.6),a(m)-.3,.07);pon(retumbo(1.5),a(m),.25)
for k in range(8): pon(ficha(700+90*(k%4)),a(m)+.2+k*.17,.07)
v=a(F['vuelve'])+.12;pon(aire(.6),v-.35,.09);pon(splash(),v,.34);pon(sube(.4,240,820),v-.05,.06);pon(posa(),v+.5,.7);pon(campana(),v+.6,.16)
for k in range(4): pon(pup(430+60*(k%3)),v+.6+k*.1,.1)
pon(pup(700),a(F['fin'])+.1,.12);pon(retumbo(.7),TOT-.7,.25)
