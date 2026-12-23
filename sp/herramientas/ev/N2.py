import os
F=json.load(open(next(x for x in (f'{raiz}/src/shorts/{SN}_cfg.json',f'{raiz}/src/shorts/{SN.lower()}_cfg.json') if os.path.exists(x))));V=F['viaje']['l'];tb=w(V,F['viaje']['w2'])
for k in range(26): pon(pup(330+40*(k%6)),.02+k*.165,.075);pon(aire(.45),.02+k*.165,.018)
for k in range(10): pon(tic(),a('l2')+.25+k*.06,.06)
pon(pup(640),a('l3'),.12);pon(sube(.7,380,980),w('l3',1),.05)
pon(aire(.7),a(V)-.3,.08)
for k in range(11): pon(ficha(600+45*k),a(V)+.5+k*.11,.13)
pon(aire(1.),tb-.45,.13);pon(motor(1.,130),tb-.45,.07)
for k in range(6): pon(ficha(700+60*k),tb+.45+k*.1,.12)
S=F['sect']
for i,s in enumerate(S):
    t0=a(s.get('h',s['l']));tv=w(s['l'],s['va']);pon(aire(.62),t0-.32,.08);pon(posa(),t0+.12,.45);pon(pup(620),a(s['l']),.09)
    for k in range(s['de'][0]): pon(sube(.6,300+60*k,800+80*k),tv+k*.09,.045);pon(pup(420+50*k),tv+k*.09,.12);pon(aire(.6),tv+.1+k*.09,.035)
    pon(silba(.45,420,170),tv+.35,.05)
c=a(F['calma'])
for k in range(5):
    for j in range(3): pon(ficha(4100),c+.1+k*.38+j*.045,.05)
for k in range(3): pon(posa(),c+.3+k*.72,.13)
g=a(F['giro']['l']);pon(campana(),w(F['giro']['l'],1)+.15,.17)
for k in range(15): pon(pup(360+45*(k%6)),g+.9+k*.11,.08);pon(aire(.4),g+.4+k*.1,.02)
s=a(F['susto']);pon(posa(),s+.05,.7);pon(sube(.25,300,900),s-.1,.07);pon(pup(700),a(F['fin'])+.1,.12)
for k in range(4): pon(pup(330+40*k),TOT-.65+k*.14,.07)
