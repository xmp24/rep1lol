from cap import Cap
from caps2 import P5
def c5():
    c=Cap(5,'RED OR BLUE?',42.0,5); q='US GB BR IN CH'; P=dict(P5); P['US']=(-1.5,-2.3); c.pon(**P); c.flags.update(repisa=['boina','reloj','cinta'],mancha={'CH':-1},doble=-5,confeti=24.0); c.ob('cupula',(-1,-4.7,2.3,0))
    c.ob('balon',(-1,-3.0,-1.9,.42),(4.3,-3.0,-1.9,.42),(5.3,-2.2,-1.6,7.5,4,2,0,1.),(21.2,-2.2,-1.6,7.5,4,2,0,1.),(22.35,-.44,0,1.45,16,9,0,1.,'lin'),(22.9,1.2,-2.6,2.4,20,9,0,1.,'a.6'),(23.5,1.6,-3.2,.42,26,9,0,1.,'cae'),(43,1.6,-3.2,.42,26,9,0,1.))
    c.ob('martillo',(-1,-2.7,-3.2,.35,0,1.57,.5,1.1),(4.3,-2.7,-3.2,.35,0,1.57,.5,1.1),(5.4,-4.0,3.6,7.6,2,1.57,.5,1.1),(23.2,-4.0,3.6,7.6,2,1.57,.5,1.1),(24.1,-4.0,3.6,.35,0,1.57,.5,1.1,'cae'),(43,-4.0,3.6,.35,0,1.57,.5,1.1))
    # 0 gancho
    c.cam(0,'raw',.3,-7.2,2.8,0,0,1.9,35,golpe=[(.75,.10)]); c.ca(-1,'US','euforia'); c.ca(-1,'GB BR IN CH','susto'); c.mi(-1,q,'boton'); c.di(0,1.15,'US','BLUE!!','euforia','g'); c.mv(.12,'US','en',.44,-.1,1.32,.62,1.5); c.sfx(.1,'silbido',0); c.big(0,1.9,'RED OR BLUE?','c',1490,150)
    c.press(.75,'b'); c.luz(.76,'b',.10); c.flags['flash']=[.75]; c.sfx(.75,'glitch',0)
    c.cam(2.0,'w'); c.mv(1.7,'US','en',-1.4,-2.4,0,.5,.7); c.ca(1.9,q,'duda'); c.mi(2.0,'US GB','cam'); c.di(2.5,1.3,'US','NOTHING?','duda'); c.sfx(3.0,'cruje',0); c.vib(3.2,.4)
    # gravedad
    c.cam(4.1,'flip'); [c.mv(4.2+.12*i,k,'techo',.95) for i,k in enumerate(q.split())]; c.ca(4.1,q,'susto'); c.di(4.25,1.2,'BR','WHOAAA!','susto','g'); c.sfx(4.2,'gravedad',2); c.sfx(5.3,'boom',-1); c.vib(5.25,1.); c.big(4.4,1.6,'GRAVITY OFF','c',1500,150)
    c.cam(6.3,'t','GB','CH',tm=.6,up=-.05); c.ca(6.2,q,'mareo'); c.di(6.6,1.8,'GB','I DISLIKE|BLUE.','enfado'); c.mi(6.3,'GB','US'); c.mi(6.3,'US','cam'); c.ca(6.6,'US','verguenza')
    c.cam(8.8,'pantalla'); c.timer(8.8,22.3,14.2,1.); c.sfx(8.8,'pitido',0); c.big(9.0,1.4,'14 SECONDS!','r',1200,160); c.mi(8.8,q,'pantalla')
    c.cam(10.5,'raw',.4,-5.2,7.2,0,.0,.9,26); c.di(10.8,1.4,'IN','THE BUTTON IS|DOWN THERE!','susto',dy=300); c.sfx(10.6,'grave',0); c.mi(10.4,q,'boton'); c.ca(10.4,'IN','susto')
    c.cam(12.5,'t','US','CH',tm=.4,up=-.05); c.mi(12.4,'US','boton'); c.ca(12.4,'US','decidido'); [ (c.mv(a,'US','salta',1),c.sfx(a,'boing',0)) for a in(12.7,13.3)]; c.di(12.9,1.3,'US','CAN\'T|REACH IT!','miedo')
    c.cam(14.6,'c','BR',up=-.12); c.ca(14.5,'BR','duda'); c.mi(14.5,'BR','balon'); c.di(15.0,1.4,'BR','...MY BALL.','listo'); c.sfx(15.0,'brillo',0)
    c.cam(16.8,'raw',-2.6,-5.2,7.0,-2.3,-1,7.05,40,quita=['US']); c.mv(17.0,'BR','ve',-3.35,-1.5,.7); c.ca(16.8,'BR','decidido'); c.sfx(17.4,'latido',2); c.big(17.0,1.5,'0:05...','r',1330,190)
    c.cam(18.9,'c','US',up=-.12); c.ca(18.8,'US','miedo'); c.di(19.0,1.2,'US','PLEASE...','miedo')
    c.cam(20.4,'raw',-.2,-10.5,4.4,-.6,0,4.4,33); c.mv(20.9,'BR','ir',-2.75,-1.6,.32); c.sfx(21.2,'patada',2); c.vib(21.2,.6); c.mi(21.2,q,'balon'); c.di(21.25,.95,'BR','HA!','decidido','g')
    c.press(22.33,'r'); c.big(22.4,2.4,'GOOOAL!','a',560,230); c.sfx(22.4,'publico',2); c.luz(22.4,'n',.15)
    c.cam(22.9,'w'); [c.mv(23.0+.08*i,k,'suelo',.8) for i,k in enumerate(q.split())]; c.sfx(23.8,'boom',-2); c.vib(23.8,.8); c.ca(22.8,'BR','euforia'); c.ca(23.8,'US GB IN','euforia'); c.sfx(22.95,'gravedad',-2)
    c.cam(25.2,'t','BR','US',tm=.3); c.mv(24.3,'BR','ve',-2.9,-.6,.5); [c.mv(25.2,k,'salta',5) for k in('BR','US')]; c.di(25.3,1.5,'BR','I\'M THE BEST!','euforia','g'); c.mi(25.2,'BR','cam')
    c.cam(27.0,'c','GB',up=.3); c.mv(26.4,'GB','gira',-.1); c.ca(26.9,'GB','orgullo'); c.mi(27,'GB','BR'); c.di(27.2,1.3,'GB','WELL PLAYED,|OLD CH--','orgullo'); c.fuera(28.35,'GB'); c.ca(28.35,'GB','susto')
    c.ob('L_chistera',(29.4,3.1,-.9,4.6,0,.3,0,.8),(29.95,3.1,-.9,.06,0,0,0,.8,'cae'),(43,3.1,-.9,.06,0,0,0,.8)); c.sfx(29.95,'pop',-3)
    c.cam(29.3,'w'); c.left(29.5,4); c.ca(28.4,'BR US IN','susto'); c.mi(28.4,'US BR IN CH','L_chistera'); c.mi(30.4,'CH','techo')
    c.cam(31.2,'c','BR',up=.28); c.ca(31.1,'BR','pena'); c.di(31.4,1.5,'BR','I SCORED...|ON HIM.','pena')
    # luz ultravioleta
    c.cam(33.3,'w'); [c.luz(a,e,.04) for a,e in((33.5,'o'),(33.7,'n'),(33.9,'o'),(34.3,'u'))]; c.sfx(33.5,'glitch',0); c.sfx(34.3,'encendido',2); c.ca(33.4,'US BR IN','sorpresa'); c.ca(34.6,'CH','miedo'); c.mi(33.5,'US BR IN','cam'); c.mi(35.0,'US BR IN','CH'); c.big(34.5,1.6,'BLACK LIGHT','c',1330,160)
    c.cam(36.3,'t','US','IN',tm=.4); c.ca(36.2,'US IN','susto'); c.di(36.4,1.3,'IN','LOOK... AT|HIS BODY!','susto')
    c.cam(38.0,'c','CH',up=.12,emp=.12); c.ca(37.9,'CH','miedo'); c.mi(37.9,'CH','cam'); c.mv(38.0,'CH','tiem',5); c.mv(37.9,'CH','gira',-.42); c.sfx(38.0,'dun',3); c.vib(38.0,.8); c.sfx(39.2,'campanita',0); c.big(38.6,4.4,'IT WAS|HIM ALL ALONG','r',500,165); c.sfx(38.6,'pum',0)
    c.mus=[(0,'Volatile_Reaction',30,1),(4.1,'Mistake_the_Getaway',12,1),(8.8,'Movement_Proposition',2,2),(18.9,None,0,0),(22.35,'Take_a_Chance',2,1),(28.35,None,0,0),(31.2,'Go On Without Me',10,0),(33.4,None,0,0),(36.3,'Dangerous',8,2)]
    return c
P4=dict(US=(-1.5,-2.3),BR=(-3.1,-.5),IN=(1.6,-2.3),CH=(2.9,-.4))
def c6():
    c=Cap(6,'CAUGHT',43.0,4); q='US BR IN CH'; c.pon(**P4); c.flags.update(repisa=['boina','reloj','cinta','chistera'],mancha={'CH':-1},doble=-5); c.luz(-1,'u',.01)
    c.ob('cupula',(-1,-4.7,2.3,0),(24.6,-4.7,2.3,0),(24.65,2.9,-.4,8.5),(25.0,2.9,-.4,8.5),(25.45,2.9,-.4,0,0,0,0,1.,'cae'),(43,2.9,-.4,0))
    c.ob('balon',(-1,-2.6,-2.6,.42),(5.3,-2.6,-2.6,.42),(5.75,.6,-2.9,.6,9,6,0,1.,'lin'),(6.4,-2.2,-3.6,.42,14,2,0,1.,'a1.2'),(43,-2.2,-3.6,.42,14,2,0,1.))
    c.cam(0,'c','CH',up=.2,golpe=[(.05,.10)]); c.ca(-1,'CH','susto'); c.ca(-1,'US BR IN','enfado'); c.mi(-1,'CH','cam'); c.mi(-1,'US BR IN','CH'); c.di(0,1.2,'CH','UH-OH.','susto','g'); c.big(.1,1.5,'CAUGHT!','r',1500,190); c.sfx(0,'dun',2); c.mv(.01,'CH','tiem',1.3); c.mv(0.001,'CH','gira',-.42)
    # persecución alrededor del botón
    c.cam(1.35,'raw',.2,-11.0,4.6,0,0,2.2,40); c.di(1.45,1.2,'US','IT WAS YOU!!','enfado','g'); import math
    R=[(2.9,-.4),(2.0,2.2),(-.2,3.1),(-2.5,2.1),(-3.1,-.3),(-1.9,-2.4),(.6,-3.0)]
    for i in range(1,7): c.mv(1.5+.68*(i-1),'CH','ve',*R[i],.62); c.sfx(1.6+.68*(i-1),'campanita',-3)
    for k,o in(('US',5),('BR',4)):
        for i in range(1,6): c.mv(1.9+.68*(i-1),k,'ve',*[v*(1.0 if k=='US' else .93) for v in R[(o+i-1+(0 if k=='US' else 1))%7 if False else min(6,max(0,i-1-(0 if k=="US" else 0)))]],.62) if k=='US' else None
    c.mv(1.9,'BR','ve',-3.6,1.7,.5); c.di(4.7,.8,'BR','STOP!','enfado','g'); c.mv(4.6,'BR','ve',-3.3,-2.4,.6); c.mv(5.3,'BR','ir',-2.9,-2.5,.2); c.sfx(5.3,'patada',2); c.mv(5.75,'CH','lanza',2.6,-1.6,0,.8,.8,1); c.ca(5.75,'CH','mareo'); c.sfx(5.75,'bonk',2); c.vib(5.75,.8)
    # recuerdo
    c.cam(7.3,'raw',.3,-5.6,2.2,.2,0,1.5,36,quita=['US','BR','IN','balon']); c.luz(7.3,'o',.02); c.mv(6.9,'CH','en',.0,-.05,1.35,.4,.6); c.flags['flash']=[7.3,10.0]; c.ca(7.3,'CH','pena'); c.mi(7.3,'CH','techo'); c.big(7.4,2.3,'THAT NIGHT...','c',480,160); c.sfx(7.3,'rebobina',0); c.sfx(8.6,'campanita',0); c.press(8.9)
    c.cam(10.0,'t','US','IN',tm=.5); c.luz(10.0,'n',.02); c.mv(9.6,'CH','en',2.7,-1.4,0,.3,.5); c.mv(9.5,'US','ve',-1.5,-2.3,.4); c.mv(9.5,'BR','ve',-3.1,-.5,.4); c.di(10.2,1.4,'US','BUT... WHY?!','enfado'); c.ca(10,'IN','duda'); c.mi(9.9,'US IN BR','CH')
    c.cam(11.9,'c','CH',up=.25,quita=['IN']); c.ca(11.8,'CH','ternura'); c.mi(11.8,'CH','cam'); c.di(12.4,1.7,'CH','TO SAVE YOU.','ternura'); c.sfx(12.2,'brillo',-4)
    c.cam(14.5,'raw',.4,-7.6,2.6,0,0,4.4,29); c.mi(14.4,q,'techo'); c.big(14.7,1.7,'PRESS = UP','v',1330,180); c.sfx(14.7,'pum',-2); c.flags['abre']=[(14.7,.35,.4),(16.6,0,.3)]
    c.cam(16.5,'c','CH',up=.25,quita=['IN']); c.di(16.7,1.6,'CH','UP = FREE!','ilusion'); c.mv(16.7,'CH','salta',3)
    c.cam(18.6,'t','US','BR',tm=.4); c.ca(18.5,'US BR','duda'); c.mi(18.5,'US','BR'); c.mi(18.5,'BR','US'); c.sfx(18.8,'tic',0)
    c.cam(20.2,'c','US',up=.25); c.ca(20.1,'US','duda'); c.mi(20.1,'US','CH'); c.di(20.4,1.3,'US','...LIAR.','enfado'); c.sfx(20.4,'dun',-1)
    c.cam(22.0,'w'); c.di(22.2,1.4,'CH','WAIT! LISTEN!','susto'); c.ca(22,'US BR','enfado'); c.mv(22.4,'CH','ve',2.9,-.4,.4); [c.mv(22.6,k,'ve',x,y,.7) for k,x,y in(('US',-.3,-2.7),('BR',-2.5,-1.6))]
    c.sfx(25.45,'boom',2); c.vib(25.45,1.2); c.flags['polvo']=[(25.45,2.9,-.4,.05,1.3)]; c.ca(25.4,'CH','pena')
    c.cam(26.4,'c','CH',z=1.6,up=.26,quita=['IN']); c.mi(26.3,'CH','cam'); c.di(26.6,1.3,'CH','PLEASE...','pena')
    c.cam(28.2,'pantalla'); c.timer(28.2,43,32,1.); c.sfx(28.2,'pitido',0); c.big(28.4,1.3,'0:32','r',1200,220)
    c.cam(29.8,'c','IN',up=.28); c.mi(29.7,'IN','techo'); c.ca(29.7,'IN','duda'); c.di(30.1,1.8,'IN','WHAT IF...|HE\'S RIGHT?','duda')
    # la puerta
    c.cam(32.3,'w'); c.sfx(32.4,'golpeteo',4); c.vib(32.4,.9); c.sfx(33.1,'golpeteo',4); c.vib(33.1,.9); c.ca(32.4,q,'susto'); c.mi(32.4,q,'puerta'); [c.mv(32.45,k,'salta',1) for k in('US','BR','IN')]
    c.cam(34.0,'puerta',quita=['BR','US','IN','CH','cupula']); c.flags['puerta']=[(34.3,.12,.3),(35.2,1,1.5)]; c.sfx(34.3,'cruje',3); c.sfx(35.2,'motor',1); c.big(34.1,1.6,'THE DOOR?!','a',1380,170); c.flags['hueco']=1
    c.pon(FX=(90,90)); c.mv(36.0,'FX','pos',7.3,3.8); c.mi(0,'FX','cam'); c.ca(0,'FX','feliz'); c.mv(36.4,'FX','ve',4.9,2.5,1.4)
    c.cam(38.1,'t','US','BR',tm=.4); c.ca(38.0,'US BR','ilusion'); c.di(38.2,1.3,'US','FRANCE?!','ilusion','g')
    c.cam(39.7,'m','FX',up=.22,emp=.12); c.big(40.0,3.0,'HE\'S BACK?!','a',500,190); c.sfx(39.9,'dun',2); c.ca(39.7,'FX','feliz')
    c.mus=[(0,None,0,0),(1.35,'Mistake_the_Getaway',12,1),(7.3,None,0,0),(11.9,"Burt's Requiem",20,0),(18.6,'Hitman',12,0),(25.4,None,0,0),(28.2,'Machinations',20,1),(32.4,None,0,0),(34.3,'Dangerous',30,2)]
    return c
