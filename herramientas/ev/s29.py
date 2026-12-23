pon(aire(1.,50,14),a('l3')-.5,.07);pon(campana((659,784,988)),a('l3')+.1,.14);pon(pup(330),a('l4')-.4,.16);pon(aire(1.5,40,12),a('l5')+.2,.07)
def gallo(t0):
    for f0,f1,d,q in((520,760,.13,0),(760,700,.1,.16),(640,980,.16,.28),(980,560,.5,.46)):
        x=X(d);f=f0+(f1-f0)*x/d;s=np.sin(2*np.pi*np.cumsum(f)/SR);s=s+.4*np.sin(4*np.pi*np.cumsum(f)/SR);pon(s*np.minimum(1,x/.02)*np.minimum(1,(d-x)/.04),t0+q,.045)
gallo(w('l6',2)+.62)
pon(campana((659,784,988)),a('l6')+.05,.1);pon(aire(.7),w('l8',1)-.1,.07)
for i,q in enumerate((w('l9',0),w('l9',1),w('l9',2))): pon(campana((659+80*i,784+90*i,988+100*i)),q,.11);pon(aire(.5),q+.35,.05)
pon(campana(),w('l10',1),.17);pon(posa(),a('l11')+.1,.7);pon(sube(.9,240,420),a('l12'),.03);pon(aire(.9),a('l13')-.4,.06)
