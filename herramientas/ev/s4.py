F=json.load(open(f'{raiz}/src/shorts/s4_fichas.json'))[SN];M=F['mom'];G=json.load(open(f'{raiz}/src/shorts/rod_{SN}.json'));PA=G['pais'];RL=G['L']
E_=[(e,k,j,it) for k,it in enumerate(F['intentos']) for j,e in enumerate(it)];fin=0
for e,k,j,it in E_:
    q=w(e['frase'],e['palabra']);sg=w(it[j+1]['frase'],it[j+1]['palabra']) if j+1<len(it) else 1e9;km=PA[e['c'].upper()]['L'];d=min(.75,.3+km/RL*.9,sg-q-.02)
    pon(aire(.45),q-.32,.05);pon(pup(420),q-.05,.12);trocea(q+.1,max(.1,d*.7),6+int(10*km/RL));fin=q+.28+d;pon(posa(),fin,.75 if km/RL>.3 else .45)
    if j==0 and k: pon(aire(.6),q-.55,.06)
for k,f,p in F['carteles']: pon(pup(520),w(f,p),.16)
pon(aire(2.,60,20),0,.06);pon(aire(.9),a(M['zoom'])-.1,.06);pon(sube(.6,240,520),a(M['zoom'])+.4,.03);pon(silba(.6,1100,400),a(M['suelta'])+.1,.035)
pon(posa(),fin,1.);pon(campana(),fin+.05,.2);pon(aire(1.2),fin+.1,.05)
for q in(.17,.5,.83,1.16): pon(posa(),a(M['escapa'])+.35+q,.28)
pon(aire(.8),a(M['preg'])-.1,.04)
