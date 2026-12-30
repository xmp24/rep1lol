from cap import Cap
P8=dict(US=(-1.35,-2.5),FR=(1.45,-2.6),GB=(3.3,-.9),JP=(-3.35,-.8),BR=(-2.7,1.5),IN=(-1.0,2.7),DE=(1.0,2.7),CH=(2.7,1.5))
P5=dict(US=(-1.4,-2.4),GB=(3.1,-.9),BR=(-3.1,-.6),IN=(-1.3,2.4),CH=(2.5,1.6))
def tods(c,t,q,e): c.ca(t,q,e)
def c2():
    c=Cap(2,'WHO PRESSED IT?',44.0,6); q='US GB JP BR IN CH'; P={k:P8[k] for k in q.split()}; P['GB']=(1.5,-2.5); c.pon(**P); c.flags.update(repisa=['boina','reloj'],mancha={'CH':-1})
    c.cam(0,'w',golpe=[(.05,.06)]); c.ca(-1,'US GB JP BR IN','enfado'); c.mi(-1,'US','GB'); c.mi(-1,'GB','US'); c.mi(-1,'JP','BR'); c.mi(-1,'BR','JP'); c.mi(-1,'IN','US'); c.mi(-1,'CH','boton')
    c.di(0,.95,'US','YOU!','enfado','g'); c.di(.35,1.0,'GB','NO, YOU!','enfado','g'); c.di(1.05,1.0,'JP','YOU!!','enfado','g'); c.di(1.45,.85,'BR','YOU!','enfado','g'); [c.mv(a,k,'salta',2) for a,k in((0,'US'),(.35,'GB'),(1.05,'JP'),(1.45,'BR'))]; c.big(0,2.2,'WHO PRESSED IT?','r',1490,130); c.sfx(0,'pum',0)
    c.cam(2.35,'c','IN',up=.3,golpe=[(2.45,.08)]); c.di(2.4,.95,'IN','QUIET!','enfado','g'); c.mv(2.4,'IN','salta',1); c.sfx(2.4,'raya',-3); c.ca(2.4,'US GB JP BR','sorpresa'); c.mi(2.4,'US GB JP BR CH','IN')
    # pintura fresca
    c.cam(3.5,'raw',-.6,-6.0,2.5,-.6,-.5,1.75,38,quita=['US','GB']); c.mv(3.3,'IN','en',-1.45,-.75,0,.5,.7); c.mi(3.5,'IN','boton'); c.ca(3.5,'IN','listo'); c.ob('lupa',(3.4,-1.0,-1.35,1.3,0,.2,0,1.),(3.9,-.55,-1.45,1.62,0,.0,0,1.1),(4.9,.25,-1.45,1.62,0,-.1,0,1.1),(5.6,-.35,-1.45,1.7,0,.1,0,1.1),(6.4,'@IN',.75,-.75,.05,0,.1,0,1.))
    c.di(4.3,1.0,'IN','HMM...','duda'); c.di(5.45,1.3,'IN','WET PAINT!','sorpresa'); c.mi(3.5,'US GB JP BR CH','IN'); c.sfx(5.45,'brillo',-3)
    c.cam(6.9,'pantalla'); c.big(7.0,1.9,'RED MARK|= GUILTY','r',1200,150); c.sfx(7.0,'pum',-1)
    # inspección
    c.cam(9.0,'c','GB',z=1.05,up=.25); c.ob('lupa#2',(9.0,1.0,-3.7,1.0,0,0,0,1.),(9.7,1.9,-3.7,1.0,0,.1,0,1.),(10.2,1.9,-3.7,1.0,0,.1,0,1.),(10.25,None)); c.mi(8.9,'GB','cam'); c.ca(8.9,'GB','miedo'); c.di(9.2,.95,'GB','IT\'S THE FLAG!','miedo'); c.sfx(9.0,'tic',0)
    c.cam(10.25,'c','US',z=1.05,up=.25); c.ob('lupa#3',(10.25,-2.1,-3.6,1.0,0,0,0,1.),(10.9,-1.3,-3.6,.9,0,.1,0,1.),(11.45,-1.3,-3.6,.9,0,.1,0,1.),(11.5,None)); c.mi(10.2,'US','cam'); c.ca(10.2,'US','verguenza'); c.di(10.4,1.0,'US','STRIPES!','verguenza'); c.sfx(10.25,'tic',0)
    c.cam(11.5,'c','BR',z=1.05,up=.25,quita=['IN','lupa']); c.mi(11.4,'BR','cam'); c.ca(11.4,'BR','orgullo'); c.di(11.6,1.0,'BR','ZERO RED!','orgullo'); c.sfx(11.5,'tic',0)
    c.cam(12.75,'c','JP',z=1.05,up=.25,golpe=[(13.5,.12)]); c.mi(12.6,'JP','cam'); c.ca(12.6,'JP','feliz'); c.ob('lupa#4',(12.75,-4.4,-2.0,1.0,0,0,0,1.),(13.4,-3.3,-2.0,.75,0,.0,0,1.2),(14.0,-3.3,-2.0,.75,0,0,0,1.2),(14.2,None)); c.sfx(13.5,'raya',0); c.ca(13.5,'JP','sorpresa')
    c.cam(14.1,'w'); c.ca(14.05,'US GB BR IN','susto'); c.mi(14.05,'US GB BR IN CH','JP'); c.di(14.15,1.0,'US','RED MARK!!','susto','g'); c.sfx(14.1,'dun',0)
    c.cam(15.3,'c','JP',up=.3); c.di(15.4,1.5,'JP','THAT\'S MY|FLAG!!','susto','g'); c.mv(15.4,'JP','salta',3)
    # campana de cristal
    c.cam(17.1,'raw',-1.2,-9.2,3.6,-1.6,0,2.4,34); c.di(17.2,1.0,'US','GET HIM!','enfado','g'); [c.mv(17.2,k,'ve',x,y,.6) for k,x,y in(('US',-1.5,-2.2),('BR',-2.1,2.8),('GB',.6,-2.9))]; c.mv(17.2,'JP','tiem',1.6); c.ca(17.2,'JP','miedo'); c.ca(17.6,'BR GB IN','enfado')
    c.ob('cupula',(17.0,-3.35,-.8,8.6,0,0,0,1.),(18.2,-3.35,-.8,8.6,0,0,0,1.),(18.65,-3.35,-.8,0,0,0,0,1.,'cae'),(45,-3.35,-.8,0)); c.sfx(18.65,'boom',0); c.vib(18.65,1.1); c.flags['polvo']=[(18.65,-3.35,-.8,.05,1.3)]
    c.cam(19.4,'c','JP',z=1.55,up=.28); c.di(19.5,1.5,'JP','I\'M INNOCENT!','pena'); c.mi(19.4,'JP','cam')
    c.cam(21.2,'t','US','GB',tm=.3); c.di(21.3,1.4,'US','CASE CLOSED.','orgullo'); c.ca(21.2,'GB','orgullo'); c.mi(21.2,'US GB','cam')
    c.cam(22.9,'c','CH',up=.2); c.ca(22.8,'CH','verguenza'); c.mi(22.8,'CH','cam'); c.mi(23.7,'CH','techo'); c.sfx(23.2,'campanita',-6)
    c.timer(24.4,29.6,6,1.); c.cam(24.4,'pantalla'); c.sfx(24.4,'pitido',-3); c.sfx(25.2,'latido',-2); c.big(24.6,1.3,'AGAIN?!','r',1200,170)
    c.cam(26.1,'w'); c.ca(26.0,'US GB BR IN','susto'); [c.mv(26.2+.05*i,k,'salta',3) for i,k in enumerate('US GB BR IN'.split())]; c.mi(26.0,'US GB BR IN JP','pantalla'); c.di(26.3,1.1,'BR','WHO PRESSES|NOW?!','susto'); c.mi(26,'CH','boton'); c.sfx(27.4,'latido',0)
    c.luz(28.2,'o',.06); c.sfx(28.2,'apagon',0)
    c.cam(28.9,'raw',.2,-6.0,2.4,0,0,1.5,36,quita=['GB','US']); c.mv(28.5,'CH','ve',1.35,.2,.35); c.sfx(28.95,'campanita',-3); c.mv(29.2,'CH','agacha',.2); c.press(29.55); c.big(29.55,1.0,'CLICK','r',560,230); c.mv(30.0,'CH','ve',2.7,1.5,.45)
    c.cam(30.4,'w'); c.fuera(30.5,'JP'); c.ca(30.45,'JP','sorpresa'); c.mi(30.5,'US GB BR IN','JP'); c.ob('L_cinta',(31.35,-3.35,-.8,2.0,0,0,0,.8),(31.8,-3.35,-.8,.34,.25,0,0,.8,'cae'),(45,-3.35,-.8,.34,.25,0,0,.8)); c.sfx(31.8,'pop',-5)
    c.luz(32.2,'n',.1); c.sfx(32.2,'encendido',-2); c.left(32.3,5); c.ca(32.2,'US GB BR IN','susto')
    c.cam(33.2,'raw',-2.4,-5.8,1.6,-3.1,-.6,1.2,40,quita=['US','BR','IN','lupa']); c.big(33.4,1.7,'IT WASN\'T|JAPAN!','a',470,150); c.sfx(33.4,'dun',0)
    c.cam(35.3,'c','IN',up=.3); c.mi(35.2,'IN','cam'); c.di(35.4,2.3,'IN','THE ONE WHO PRESSES|NEVER DISAPPEARS.','duda')
    c.cam(38.0,'c','CH',up=.2); c.ca(37.9,'CH','duda'); c.mi(37.9,'CH','techo'); c.sfx(38.3,'golpeteo',0)
    c.cam(39.4,'techo'); c.flags['abre']=[(39.6,.10,.08),(39.75,0,.1),(40.3,.13,.08),(40.5,0,.1),(41.2,.18,.08),(41.4,0,.1)]; [c.sfx(a,'golpeteo',2) for a in(39.6,40.3,41.2)]; [c.vib(a,.35) for a in(39.6,40.3,41.2)]; c.ca(39.3,'US GB BR IN CH','sorpresa'); c.mi(39.3,'US GB BR IN CH','techo')
    c.big(41.6,3.4,'WHAT\'S|UP THERE?','r',1300,170); c.sfx(41.6,'grave',0); c.luz(41.6,'r',.2)
    c.mus=[(0,'Mistake_the_Getaway',0,1),(2.35,None,0,0),(3.5,'Hitman',12,0),(14.1,None,0,0),(17.1,'Volatile_Reaction',30,1),(21.2,'Comic Game Loop - Mischief',0,0),(24.4,'Machinations',20,1),(28.2,None,0,0),(33.2,'Dangerous',8,1)]
    return c
def c3():
    c=Cap(3,"IT'S STILL WARM",40.4,5); q='US GB BR IN CH'; c.pon(**P5); c.flags.update(repisa=['boina','reloj','cinta'],mancha={'CH':-1}); c.ob('cupula',(-1,-4.7,2.3,0),(12.0,-4.7,2.3,0),(12.7,0,0,3.2,0,0,0,1.,'ss'),(13.2,0,0,0,0,0,0,1.,'cae'),(42,0,0,0))
    c.cam(0,'raw',-1.6,-8.0,1.9,-1.35,-1,2.2,38,golpe=[(.42,.10)]); c.mi(-1,q,'techo'); c.ca(-1,q,'sorpresa'); c.ob('croissant',(0,-1.4,-2.5,6.4,.4,0,0,1.0),(.42,-1.4,-2.5,1.7,1.2,.6,0,1.,'cae'),(1.05,-.1,-3.2,.30,0,.2,.2,1.,'a1.0'),(8.0,-.1,-3.2,.30,0,.2,.2,1.),(8.05,None))
    c.sfx(0,'caida',0); c.sfx(.42,'bonk',1); c.vib(.42,.6); c.mv(.42,'US','agacha',.15); c.ca(.42,'US','mareo'); c.di(.5,1.2,'US','OW!','mareo','g'); c.big(0,2.1,'FOOD FROM|THE CEILING?!','a',1490,112)
    c.cam(2.2,'raw',.1,-7.2,1.7,-.1,-2.6,1.25,40); [c.mv(2.0,k,'ve',x,y,.6) for k,x,y in(('GB',1.35,-2.5),('BR',-2.6,-1.3),('IN',.05,-1.9))]; c.mi(2.1,q,'croissant'); c.ca(2.2,'US GB BR IN','duda'); c.di(2.6,1.2,'GB','A CROISSANT?','duda')
    c.cam(4.1,'c','IN',z=1.5,up=.05); c.di(4.3,1.7,'IN','IT\'S STILL|WARM!','sorpresa'); c.sfx(4.3,'brillo',-2)
    c.cam(6.3,'repisa',emp=.12); c.sfx(6.3,'brillo',-4); c.big(6.5,1.4,'FRANCE?!','a',1250,190)
    c.cam(8.05,'t','BR','US',tm=.4); c.di(8.15,1.5,'BR','FRANCE|IS ALIVE!','euforia','g'); [c.mv(8.15,k,'salta',4) for k in('BR','US')]; c.ca(8.1,'US GB IN','ilusion'); c.mi(8.0,'BR US','cam')
    c.cam(9.9,'techo'); c.mi(9.8,q,'techo'); c.big(10.0,1.5,'UP THERE!','a',1300,190); c.sfx(10,'pum',-2)
    c.cam(11.6,'w'); c.timer(11.6,30.0,30,1.); c.sfx(11.6,'pitido',-4); c.di(11.7,1.2,'US','COVER IT|AND CLIMB!','decidido'); c.sfx(13.2,'boom',-3); c.vib(13.2,.5); c.mi(12,q,'cupula')
    c.mv(13.4,'BR','en',0,0,2.42,.7,1.2); c.sfx(14.1,'boing',-3); c.mv(14.3,'IN','en',0,-.05,3.98,.75,1.2); c.sfx(15.05,'boing',-2); c.ca(13.4,'BR IN US','decidido')
    c.cam(15.4,'raw',.6,-11.5,4.6,0,0,4.4,40); c.mv(15.5,'US','en',0,-.1,5.55,.9,1.3); c.sfx(16.4,'boing',0); c.mi(15.4,'US BR IN','techo'); c.mi(15.4,'GB CH','US'); [c.mv(16.5,k,'incl',.10) for k in('BR',)]; c.mv(16.5,'US','incl',-.10); c.di(16.7,1.3,'BR','HURRY...!','miedo',dx=-200); c.sfx(16.8,'cruje',-3)
    c.cam(18.5,'t','GB','CH',tm=.4); c.mv(17.0,'GB','ve',3.1,-.9,.5); c.di(18.6,1.4,'GB','LEFT A BIT!|NO, MY LEFT!','enfado'); c.ca(18.5,'CH','miedo')
    c.cam(20.4,'c','US',up=.25); c.ca(20.3,'US','decidido'); c.di(20.6,1.1,'US','ALMOST...','decidido'); c.mv(20.5,'US','tiem',1.4)
    c.cam(22.0,'raw',.9,-4.6,5.0,0,0,7.4,30); [ (c.mv(a,'US','salta',1),c.sfx(a+.17,'golpeteo',3),c.vib(a+.17,.4)) for a in(22.4,23.0)]; c.big(22.5,1.5,'KNOCK|KNOCK','a',1330,170)
    c.cam(24.6,'w'); c.ca(24.5,q,'duda'); c.mi(24.5,q,'techo'); c.sfx(24.8,'latido',0)
    c.cam(26.4,'raw',.9,-4.6,5.0,0,0,7.4,30); c.sfx(27.0,'cruje',2); c.flags['abre']=[(27.0,.25,1.2),(29.0,1,1.6)]; c.ca(27,'US','sorpresa'); c.ob('ojazo',(26,0,.2,12.2,0,0,0,.8),(29.6,0,.2,12.2,0,0,0,.8),(31.0,0,.1,8.9,-.1,0,0,.8),(32.4,0,.1,8.85,-.45,.35,0,.8),(33,0,.1,8.85,-.45,.35,0,.8),(35,0,.1,8.85,-.45,-.35,0,.8),(37,0,.1,8.85,-.62,0,0,.8),(42,0,.1,8.75,-.62,0,0,.8))
    c.cam(29.3,'raw',.5,-3.3,5.9,0,.05,8.3,25); c.sfx(29.8,'grave',2); c.luz(29.8,'r',1.0); c.di(30.6,1.4,'US','...HELLO?','miedo')
    c.cam(33.0,'c','US',up=.2); c.ca(32.9,'US','susto'); c.mv(32.9,'US','tiem',2); c.sfx(33.0,'latido',2)
    c.cam(34.6,'t','GB','CH',tm=.4); c.ca(34.5,'GB CH','susto'); c.di(34.7,1.2,'GB','OH DEAR.','susto')
    c.cam(36.2,'raw',.2,-2.6,5.6,0,0,8.6,22); c.big(37.3,4.6,'IT SEES YOU','r',1500,170); c.sfx(37.3,'dun',2); c.vib(37.3,.7)
    c.mus=[(0,'Comic Game Loop - Mischief',0,1),(6.3,'Journey of Hope',28,0),(9.9,None,0,0),(11.6,'Prelude_and_Action',12,1),(24.6,None,0,0),(29.8,'Dangerous',8,2)]
    return c
def c4():
    c=Cap(4,'OPEN ME',40.8,5); q='US GB BR IN CH'; P=dict(P5); P.update(BR=(0,0,2.42),IN=(0,-.05,3.98),US=(0,-.1,5.55)); c.pon(**P); c.flags.update(repisa=['boina','reloj','cinta'],mancha={'CH':-1},abre=[(-1,1,.01),(8.2,0,.7)])
    c.ob('ojazo',(-1,0,.1,8.75,-.7,0,0,.8),(1.0,0,.1,8.75,-.7,.1,0,.8),(2.2,0,.1,8.2,-.85,0,0,.8),(3.3,0,.1,8.2,-.7,-.4,0,.8),(4.2,0,.1,8.2,-.7,.0,0,.8),(4.8,0,.1,8.2,-.7,.4,0,.8),(5.6,0,.1,11.5,0,0,0,.8),(5.7,None)); c.luz(-1,'r',.01)
    c.ob('cupula',(-1,0,0,0),(1.35,0,0,0),(2.2,-4.7,2.3,0,0,0,0,1.,'a1.2'),(43,-4.7,2.3,0))
    c.cam(0,'raw',.5,-9.5,3.0,0,0,5.9,30,golpe=[(.0,.05)]); c.ca(-1,q,'susto'); c.mi(-1,q,'techo'); c.di(0,1.1,'US','AAAAAH!','susto','g',dy=330,dx=310); c.big(0,1.5,'IT SEES US!','r',1450,160); c.sfx(0,'dun',2)
    c.mv(1.1,'US','lanza',-1.4,-2.4,0,.9,.8,2); c.mv(1.15,'IN','lanza',2.0,-2.6,0,.8,.8,1); c.mv(1.2,'BR','lanza',-3.1,-.6,0,.7,.8,1); [c.sfx(a,'boom',-4) for a in(1.95,2.0)]; c.vib(2.0,1.); c.sfx(1.1,'caida',-2); c.flags['polvo']=[(2.0,-1.4,-2.4,.05,1.2)]
    c.cam(1.9,'w'); c.ca(1.95,'US IN BR','mareo'); c.di(2.6,1.2,'BR','UGH...','mareo'); 
    c.cam(4.3,'techo'); c.ca(4.2,q,'miedo'); c.sfx(4.6,'grave',0); c.luz(5.6,'n',.4)
    c.ob('caja',(6.0,.1,-3.4,8.6,0,0,.3,1.15),(6.7,.1,-3.4,0,0,0,.3,1.15,'cae'),(14.6,.1,-3.4,0,0,0,.3,1.15),(14.65,None)); c.sfx(6.7,'boom',1); c.vib(6.7,1.2); c.flags['polvo'].append((6.7,.1,-3.4,.05,1.8))
    c.cam(6.05,'w'); c.ca(6.1,q,'sorpresa'); c.mi(6.0,q,'caja'); c.sfx(8.2,'cruje',-2); [c.mv(6.7,k,'salta',1) for k in q.split()]
    c.cam(8.0,'raw',.2,-8.2,1.9,.1,-3.4,1.4,40); c.big(8.2,1.7,'"OPEN ME"','a',470,190); c.sfx(8.2,'brillo',0); c.mv(8.2,'GB','ve',1.95,-3.2,.5); c.mv(8.3,'IN','ve',1.6,-1.6,.4); c.mv(8.1,'US','ve',-1.75,-3.1,.5)
    c.cam(10.0,'t','GB','IN',tm=.6); c.di(10.1,1.3,'GB','IT\'S A TRAP.','duda')
    c.cam(11.6,'m','US'); c.di(11.7,1.2,'US','IT\'S A GIFT!','ilusion'); c.mv(11.7,'US','salta',3); c.mi(11.6,'US','caja')
    c.cam(13.1,'raw',.2,-8.4,2.0,.1,-3.2,1.6,38); c.mv(13.9,'US','en',.1,-3.4,1.5,.45,.9); c.mv(14.65,'US','en',-1.75,-3.1,0,.5,.7); c.sfx(14.4,'bonk',0); c.sfx(14.65,'explota',0); c.flags['trozos']=99; c.flags['flash']=[14.62]; c.vib(14.65,.8); c.flags['polvo'].append((14.65,.1,-3.4,.3,1.6))
    c.ob('martillo',(14.65,.1,-3.4,.3,0,0,0,.2),(15.2,.1,-3.4,1.3,0,.25,0,1.25),(16.6,.1,-3.4,1.25,0,-.2,0,1.25),(17.4,'@US',1.0,-.3,-.7,0,.2,0,1.1),(19.4,'@US',1.0,-.3,-.7,0,.2,0,1.1),(19.75,'@US',.7,.2,.2,-.5,.9,0,1.1),(19.9,'@US',.9,.5,-.2,0,1.6,0,1.1,'lin'),(20.4,'@US',1.0,-.3,-.6,0,.2,0,1.1),(27.2,'@US',.9,-.3,-.6,0,.2,0,1.2),(27.9,'@US',.5,0,.5,0,-.7,0,1.3),(28.35,'@US',.3,-.2,-.5,0,1.5,0,1.3,'lin'),(29.0,'@US',.9,-.3,-.7,0,1.2,0,1.2),(43,'@US',.95,-.3,-.75,0,.3,0,1.1)); c.sfx(15.0,'brillo',2)
    c.big(15.1,1.6,'A HAMMER!','a',470,190); c.ca(15.0,'US','euforia'); c.ca(15,'GB IN BR CH','sorpresa'); c.mi(15,q,'martillo')
    c.cam(17.0,'puerta',quita=['IN','GB','CH']); c.mv(17.0,'US','ve',4.9,2.0,.9); c.mv(17.0,'BR','ve',3.6,3.3,.9); c.di(17.3,1.2,'BR','THE DOOR!','ilusion'); c.mi(17,'US BR','puerta'); c.sfx(19.88,'clang',2); c.vib(19.88,1.); c.mv(19.95,'US','lanza',2.9,.1,0,.6,.7,1); c.ca(19.95,'US','mareo'); c.mi(20.3,'US','cam')
    c.mv(16.6,'CH','ve',1.4,3.2,.5)
    c.di(20.9,1.1,'US','OW.','mareo')
    c.cam(22.3,'pantalla'); c.timer(22.3,28.35,8,1.); c.sfx(22.3,'pitido',0); c.big(22.5,1.2,'8 SECONDS!','r',1200,170)
    c.cam(23.9,'c','US',up=.28); c.mv(22.5,'US','ve',-1.7,-2.4,.8); c.mi(23.8,'US','boton'); c.ca(23.8,'US','listo'); c.di(24.2,1.8,'US','THEN I BREAK|THE BUTTON!','decidido','g'); c.sfx(24.2,'dun',-2)
    c.cam(26.2,'w'); c.mv(24.0,'BR','ve',-3.1,-.4,.8); c.ca(26.1,'GB BR IN CH','susto'); c.mi(26.1,'GB BR IN CH','US'); c.di(26.3,1.1,'GB','NOOO!','susto','g'); [c.mv(26.3,k,'salta',4) for k in('GB','BR','IN')]
    c.cam(27.6,'raw',.4,-7.6,2.9,-.2,0,1.9,34,golpe=[(28.35,.14)]); c.mv(27.65,'US','en',-1.0,-.4,.9,.70,1.7); c.sfx(27.65,'silbido',0); c.press(28.35); c.sfx(28.35,'explota',3); c.vib(28.35,1.6); c.flags['trozos']=28.35; c.flags['flash'].append(28.35); c.flags['polvo'].append((28.4,0,0,1.0,1.7)); c.flags['doble']=33.6; c.luz(28.36,'o',.05); c.mv(29.2,'US','en',-1.7,-2.4,0,.5,.6)
    c.cam(29.9,'w'); c.luz(30.3,'n',.5); c.sfx(30.3,'encendido',-3); c.ca(29.9,q,'sorpresa'); c.mi(29.5,q,'boton'); c.di(31.0,1.4,'US','DID IT|WORK?','ilusion')
    c.cam(32.8,'raw',0,-4.6,2.7,0,0,1.25,34,quita=['US','martillo','IN']); c.sfx(33.6,'pop',3); c.sfx(33.75,'pop',3); c.sfx(33.6,'grave',-2)
    c.cam(35.4,'t','US','IN',tm=.4,z=.9,quita=['martillo']); c.ca(35.3,'US IN','susto'); c.di(35.5,1.3,'IN','TWO?!','susto','g')
    c.cam(37.2,'raw',0,-4.6,2.7,0,0,1.5,34,quita=['US','martillo','IN']); c.timer(37.2,43,9,1.); c.sfx(37.2,'pitido',0); c.big(37.4,5.6,'RED|OR BLUE?','a',520,210); c.sfx(37.4,'dun',1)
    c.mus=[(0,'Dangerous',30,2),(4.3,None,0,0),(8.0,'Comic Game Loop - Mischief',0,0),(14.65,'Heroic_Age',4,1),(19.88,None,0,0),(22.3,'Machinations',40,1),(28.35,None,0,0),(35.4,'Hitman',12,1)]
    return c
