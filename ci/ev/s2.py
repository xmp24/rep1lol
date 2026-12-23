F=json.load(open(f'{raiz}/src/shorts/s2_fichas.json'))[SN];mk=F['mk'];tiene=lambda i:i in T;g_=lambda i:w(i,mk.get(i,0));LL=F['pop']*F['alt']>=384400e3
k=0
while k<(a('moon') if LL else g_('target'))-.1: pon(pup(330+90*np.sin(k*1.7)+min(k*14,260)),k,.045);k+=.193
for i in range(int(a('eiffel')/.4)): pon(posa(),.1+i*.4,.16)
for n in('eiffel','peak','karman','iss'):
    if not tiene(n): continue
    q=g_(n);pon(posa(),q,.5);pon(campana((784,988,1175)),q,.1);pon(aire(.5),q-.25,.05)
if LL:
    q=a('moon2')+.1;pon(sube(.9,240,900),q-1.,.05);pon(posa(),q,1.);pon(retumbo(1.2),q,.35);pon(campana(),q+.05,.2);pon(sube(1.4,300,1100),a('max')+.1,.03)
else:
    q=g_('max');pon(sube(max(.5,q-a('max')),260,760),a('max')+.05,.03);pon(posa(),q,.8);pon(campana((659,784,988)),q,.14);pon(silba(.9,820,300),g_('target')+.05,.045)
    for i in range(12): pon(ficha(420+50*i),a('target2')+.15+i*.1,.09)
    pon(posa(),a('target2')+.75,.5)
pon(aire(.6),a('q')-.35,.07);pon(posa(),a('q')+.3,.5)
