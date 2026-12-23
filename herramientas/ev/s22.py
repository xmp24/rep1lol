S=[(a('l4')-.1,z('l4')-.2),(a('l6')-.25,z('l6')-.15),(a('l8'),z('l8')-.2),(w('l9',1)-.1,z('l9')-.2)]
k=a('l3')
while k<a('l10')-.1: pon(ficha(300),k,.05);pon(ficha(340),k+.09,.04);k+=.36
for q in(w('l3',2),w('l7',3),w('l7',4)):
    x=X(.34);pon((np.sin(2*np.pi*587*x)+np.sin(2*np.pi*740*x))*np.minimum(1,x/.03)*np.minimum(1,(.34-x)/.08),q-.05,.06)
for q0,q1 in S:
    for i in range(18): pon(ficha(480+30*i),q0+(q1-q0)*i/18,.06)
    pon(campana((784,988,1175)),q1,.1)
pon(posa(),a('l10')+.35,.9);pon(campana(),a('l10')+.3,.17);pon(silba(.5,480,230),w('l11',1),.045);pon(sube(1.,250,520),a('l12')+.1,.03);pon(aire(.8),a('l13')-.4,.05)
