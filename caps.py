from cap import Cap
from caps2 import *
from caps3 import *
from caps4 import *
def hace(n): return globals()[f'c{n}']()
# sitios fijos de los ocho
P8=dict(US=(-1.35,-2.5),FR=(1.45,-2.6),GB=(3.3,-.9),JP=(-3.35,-.8),BR=(-2.7,1.5),IN=(-1.0,2.7),DE=(1.0,2.7),CH=(2.7,1.5))
def c1():
    c=Cap(1,'DO NOT PRESS',42.7,8); P=dict(P8); P['US']=(-1.3,-3.4,3.4); c.pon(**P); q='GB JP BR IN DE FR CH'
    # 0-6 gancho: USA ya está en el aire
    c.cam(0,'raw',.5,-8.6,3.6,0,.2,2.3,33,golpe=[(.92,.10)]); c.mv(0,'US','lanza',0,0,1.33,.92,1.9,1); c.ca(0,'US','euforia'); c.ca(0,q,'susto'); c.mi(0,q,'US')
    c.di(.05,.95,'FR','NOOOO!','susto','g'); c.big(0,1.9,'DO NOT PRESS IT!','r',1490,130); [c.mv(.05,k,'salta',2) for k in q.split()]
    c.sfx(0,'caida',0); c.press(.92); c.ca(.92,'US','feliz')
    c.luz(.95,'r',.08); c.sfx(1.0,'alarma',-9)
    c.cam(1.75,'pantalla'); c.big(2.0,1.3,'1 PRESS|= 1 GONE','a',1180,140); c.sfx(2.0,'pum',-2)
    c.cam(3.3,'c','FR',up=.3); c.ca(3.2,'FR','miedo'); c.mv(3.3,'FR','tiem',.9); c.di(3.35,.85,'FR','ME?!','susto'); c.fuera(4.2,'FR'); c.sfx(4.2,'rayo',0)
    c.ob('L_boina',(5.05,1.45,-2.6,5.2,.3,0,0,.8),(5.75,1.45,-2.6,.12,0,0,0,.8,'cae')); c.sfx(5.75,'pop',-4)
    c.cam(4.75,'w'); c.left(5.0,7); c.ca(4.3,'US JP GB BR IN DE','susto'); c.mi(4.3,'CH','techo'); c.ca(4.3,'CH','sorpresa'); c.mi(4.3,'US JP GB BR IN DE',(1.45,-2.6,3)); c.mi(5.7,'US JP GB BR IN DE CH','L_boina')
    c.luz(6.2,'n',.3); c.mv(6.0,'US','en',-1.35,-2.5,0,.5,.8)
    c.cam(6.6,'t','GB','DE',tm=1.0); c.mv(6.3,'GB','ve',2.35,-1.0,.5); c.di(6.7,1.4,'GB','WHERE IS|FRANCE?!','enfado'); c.mi(6.6,'GB DE','US')
    c.cam(8.2,'m','US'); c.ca(8.2,'US','verguenza'); c.di(8.35,1.35,'US','...OOPS.','verguenza'); c.sfx(8.35,'pop',-6)
    # la regla del reloj
    c.cam(9.8,'pantalla'); c.timer(9.8,17.2,15,1.); c.sfx(9.8,'pitido',-4); c.big(10.3,1.9,'0:00 = ALL GONE','r',1180,150); c.sfx(10.3,'grave',-2)
    c.cam(12.3,'w'); c.ca(12.2,'US GB JP BR IN DE','miedo'); c.ca(12.2,'CH','plano'); [c.mv(12.3+.05*i,k,'salta',2) for i,k in enumerate('US GB JP BR IN DE'.split())]
    c.di(12.4,1.2,'BR','SO WE MUST|PRESS?!','susto'); c.mi(12.3,'US GB JP BR IN DE CH','boton')
    c.cam(13.8,'t','JP','BR',tm=.6); c.di(13.9,1.1,'JP','NOT ME.','enfado'); c.mi(13.8,'JP','cam')
    c.cam(15.1,'m','IN'); c.di(15.2,1.1,'IN','NOBODY|PRESS.','decidido')
    c.cam(16.4,'boton',quita=()); c.mi(16.4,'US GB JP BR IN DE CH','boton'); c.sfx(16.4,'latido',-3)
    # todos se miran, 0:05 y se va la luz
    c.timer(17.2,22.6,7.6,1.); c.cam(17.6,'t','US','GB',tm=.3,z=.9); c.ca(17.5,'US','duda'); c.ca(17.5,'GB','duda'); c.mi(17.5,'US','GB'); c.mi(17.5,'GB','US'); c.sfx(17.6,'latido',-2)
    c.cam(18.9,'t','DE','CH',tm=.3); c.ca(18.8,'DE','miedo'); c.di(19.0,1.2,'DE','6 SECONDS!','susto'); c.mi(18.8,'CH','techo')
    c.cam(20.3,'w'); c.ca(20.2,'US GB JP BR IN DE','susto'); [c.mv(20.3,k,'tiem',2.2) for k in 'US GB JP BR IN DE'.split()]; c.mi(20.2,'CH','boton')
    c.luz(21.6,'o',.06); c.sfx(21.6,'apagon',0); c.di(21.9,1.0,'US','WHO TURNED|OFF THE LIGHT?','susto',dy=-40)
    # CLICK
    c.cam(23.1,'raw',.4,-6.0,2.4,0,0,1.5,36); c.sfx(23.35,'campanita',-7); c.mv(22.9,'CH','ve',1.35,.2,.35); c.mv(23.35,'CH','agacha',.2); c.flags['mancha']={'CH':23.6}
    c.press(23.75); c.big(23.75,1.1,'CLICK','r',560,230); c.mv(24.2,'CH','ve',2.7,1.5,.45); c.fuera(24.75,'DE'); c.mi(22.6,'US GB JP BR IN DE','boton')
    c.cam(24.6,'w'); c.di(25.0,.7,'DE','NEIN!','susto','g')
    c.ob('L_reloj',(25.6,1.0,2.7,5.2,0,0,0,1.5),(26.3,1.0,2.7,.62,0,0,0,1.5,'cae')); c.sfx(26.3,'pop',-4)
    c.luz(26.8,'n',.10); c.sfx(26.8,'encendido',-2); c.left(26.9,6); c.ca(26.8,'US GB JP BR IN','susto'); c.ca(26.8,'CH','plano'); c.mi(26.8,'US GB JP BR IN','L_reloj')
    c.cam(28.2,'t','US','JP',tm=.4); c.di(28.3,1.3,'US','I DIDN\'T|PRESS IT!','susto'); c.mi(28.2,'US JP','cam')
    c.cam(29.7,'t','GB','CH',tm=.4); c.di(29.8,1.1,'GB','NOR DID I!','enfado'); c.mi(29.7,'GB','cam'); c.mi(29.7,'CH','techo')
    c.cam(31.1,'t','IN','BR',tm=.5); c.di(31.2,1.1,'BR','ME NEITHER!','miedo'); c.mi(31.1,'BR IN','cam')
    c.cam(32.5,'c','IN',up=.25); c.ca(32.4,'IN','duda'); c.di(32.7,1.7,'IN','THEN WHO|DID?','duda')
    # cada uno mira al de al lado
    for i,(k,e) in enumerate((('US','duda'),('GB','enfado'),('JP','miedo'),('BR','duda'),('CH','plano'))): c.cam(34.6+.62*i,'c',k,z=.92); c.ca(34.4,k,e); c.mi(34.5,k,dict(US='JP',GB='BR',JP='US',BR='GB',CH='cam')[k]); c.sfx(34.6+.62*i,'tic',-3)
    c.cam(37.7,'alto'); c.ca(37.6,'US GB JP BR IN','enfado'); [c.mi(37.6,a,b) for a,b in dict(US='JP',JP='BR',BR='GB',GB='US',IN='cam',CH='cam').items()]; c.big(38.0,2.0,'ONE OF US|IS LYING','a',470,150); c.sfx(38.0,'pum',0)
    c.cam(40.0,'raw',0,-5.0,1.9,0,0,1.35,34,emp=.13); c.sfx(40.0,'grave',0); c.sfx(41.0,'latido',2); [c.mv(38.0+.1*i,k,'salta',5) for i,k in enumerate('US GB JP BR IN'.split())]; c.big(40.1,2.7,'WHO|PRESSED IT?','r',500,175); c.luz(40.0,'r',.15); c.mi(40.0,'US GB JP BR IN CH','cam')
    c.mus=[(0,'Volatile_Reaction',30,1),(4.75,None,0,0),(6.6,'Comic Game Loop - Mischief',0,0),(9.8,'Machinations',0,1),(21.6,None,0,0),(26.8,'Hitman',0,1),(37.7,'Dangerous',8,2)]
    return c
