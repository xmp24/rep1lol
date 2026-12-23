F=json.load(open(f'{raiz}/src/shorts/{SN}_cfg.json'));T0=z('l1')-.12;md=F['modo'];v=a(F['vuelve'])+.12
if md in('hunde','navega'): pon(retumbo(1.5),0,.35)
for k in range(8): pon(pup(170+18*k),.15+k*.15,.07)
if md=='cohete': pon(motor(1.4,70),T0-.6,.14);pon(aire(1.2,40,6),T0-.3,.16)
if md=='globo': pon(sube(1.1,200,700),T0-.3,.06)
if md in('encoge','gira'): pon(silba(.7,1300,300),T0-.05,.08)
pon(posa(),T0+.22,.85);pon(splash(),T0+.2,.3);pon(splash(),T0+.38,.18);pon(aire(1.),T0+.05,.08)
for k in range(5): pon(pup(430+60*(k%3)),T0+.38+k*.09,.1)
for e in F['esc']:
    t0=a(e['l']);D=z(e['l'])-t0;g=e['g'];m=g['mov'];n=g.get('q',5);pon(aire(.62),t0-.3,.06);pon(pup(620),t0-.02,.08)
    if m in('cae','llueve'):
        for k in range(min(n,9)): q=t0+.2+k*D/min(n,9)*.85;pon(splash(),q,.1);pon(posa(),q,.14)
    elif m in('flota','marea','salta'):
        for k in range(5): pon(pup(330+50*k),t0-.2+k*.16,.09)
        pon(splash(),t0+.05,.12)
    elif m in('pasa','fila','borde'): pon(motor(min(D,1.8),120),t0-.15,.055);pon(splash(),t0+D*.8,.1)
    elif m=='lanza':
        for k in range(3): pon(ficha(520),t0+.2+k*.72,.3);pon(splash(),t0+.84+k*.72,.14)
    elif m in('orbita','malabar'):
        for k in range(7): pon(ficha(700+90*(k%4)),t0+k*.24,.08)
    elif m=='crece': pon(sube(min(D,1.2),240,760),t0-.1,.05);pon(campana(),t0+.1,.09)
    elif m=='rompe': pon(posa(),t0+D*.42,1.);pon(retumbo(.9),t0+D*.42,.35)
    elif m=='globo':
        for k in range(n): pon(pup(420+45*k),t0-.1+k*.2,.09)
        pon(aire(1.2),t0,.04)
    elif m=='iman': pon(silba(min(D,1.6),700,240),t0,.05);pon(aire(1.4),t0,.09)
    elif m in('chispas','apaga'):
        for k in range(10): pon(ficha(2300+300*(k%3)),t0+.05+k*.12,.08)
        pon(silba(.45,500,150),t0+D*.45,.06)
    elif m=='cuelga': pon(silba(.4,900,300),t0+D*.62,.06);pon(splash(),t0+D*.62+.35,.3)
    elif m=='nube': pon(aire(1.3),t0,.12)
    elif m=='pila':
        for k in range(n): pon(posa(),t0-.05+k*D*.7/n,.22)
        pon(retumbo(.6),t0+D*.8,.3)
    if e.get('sello'): pon(posa(),t0+D*.6+.05,.6)
pon(aire(.6),v-.35,.08);pon(splash(),v,.3);pon(sube(.4,240,820),v-.05,.05);pon(posa(),v+.5,.5);pon(campana(),v+.6,.14)
for k in range(4): pon(pup(430+60*(k%3)),v+.6+k*.1,.09)
pon(pup(700),a(F['fin'])+.1,.1);pon(retumbo(.7),TOT-.7,.2)
