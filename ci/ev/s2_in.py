# genérico S2: golpes en cada hito
W2=dict(eiffel=4,everest=3,karman=1,iss=4,max=4,target=4)
k=0
while k<a('target')-.1: pon(pup(330+90*np.sin(k*1.7)+min(k*14,260)),k,.05);k+=.193
for i in range(13): pon(posa(),.1+i*.4,.16)
for n in('eiffel','everest','karman','iss'):
    q=w(n,W2[n]);pon(posa(),q,.55);pon(campana((784,988,1175)),q,.11);pon(aire(.5),q-.25,.05)
q=a('moon2')+.1;pon(sube(.9,240,900),q-1.,.05);pon(posa(),q,1.);pon(retumbo(1.2),q,.35);pon(campana(),q+.05,.2)
pon(sube(1.4,300,1100),a('max')+.1,.035);pon(posa(),w('max',4)+.3,.7);pon(campana((1046.5,1318.5,1568,2093)),w('max',4)+.3,.16)
pon(silba(1.2,900,260),a('target')+.1,.045)
for i in range(16): pon(ficha(420+45*i),a('target2')+.5+i*.085,.1)
pon(campana((523,659,784)),w('target2',5),.13);pon(aire(.6),a('q')-.35,.07);pon(posa(),a('q')+.3,.5)
