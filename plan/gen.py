# Guiones y fichas de los 16 agujeros. python3 plan/gen.py [claves para texto Fish]
import json,sys,os
sys.path.insert(0,'/home/claude/ag/tools')
W='/home/claude/ag/';R=W+'sp/src/shorts/'
V={'na':'1bd666ea8ada44c789e0fec21cf78f33','mx':'ec0718028a2445fb9be8e8bfb56a0150','co':'de3042eb048a4d37baf2e61d10183e23','us':'7bf888807be64764b67aacbfc92c4121','es':'b8623413606443d5b15cdb4c35ad3c9a',
'x1':'ea8b39db5e1c4be38f4f015eaf748b8e','x2':'8a5d11bf8e2c482d8bee3efc7e364d0f','x3':'955096f5cb2642dd98dbd5c0b2d3c9ab','x4':'4838cb6500d947f2a8dfdefcfcbe800b','x5':'ad2a0e367c664e1a88208e0311ef97ee'}
AC=dict(mx='acento mexicano',co='acento colombiano',us='acento estadounidense',es='acento de España',ar='acento argentino',cl='acento chileno',pe='acento peruano',ec='acento ecuatoriano',ve='acento venezolano',bo='acento boliviano',gt='acento guatemalteco',do='acento dominicano',cu='acento cubano',hn='acento hondureño',py='acento paraguayo',uy='acento uruguayo',sv='acento salvadoreño',ni='acento nicaragüense',cr='acento costarricense',pa='acento panameño',br='acento brasileño',au='acento australiano',id='acento indonesio',ph='acento filipino',jp='acento japonés',tw='acento taiwanés',kr='acento coreano',cn='acento chino',nz='acento neozelandés',vn='acento vietnamita',my='acento malasio')
ANT=dict(h1=0,h2=0,a1=.7,a2=1.0,a3=.1,b1=.2,b2=1.8,b3=.1,c1=.2,c2=1.6,c3=.12,d1=.2,e1=.12)
IDS=list(ANT)
CI=dict(cdmx=(19.4326,-99.1332),cancun=(21.1619,-86.8515),cali=(3.4516,-76.532),buca=(7.1193,-73.1227),bogota=(4.711,-74.0721),brasilia=(-15.7939,-47.8828),surbr=(-26.6,-52.0),amaz=(-0.1303,-67.0892),
caracas=(10.4806,-66.9036),anzo=(8.45,-64.8),angel=(5.9701,-62.5362),quito=(-.1807,-78.4678),yasuni=(-1.36,-76.17),galap=(-.7432,-90.3135),lapaz=(-16.4897,-68.1193),lagcol=(-22.2,-67.78),sanmat=(-16.3667,-58.4),
guate=(14.6349,-90.5069),tikal=(17.222,-89.6237),sdom=(18.4861,-69.9312),pcana=(18.5601,-68.3725),habana=(23.1136,-82.3666),scuba=(20.0169,-75.8302),tegu=(14.0723,-87.1921),roatan=(16.3269,-86.5363),
asun=(-25.2637,-57.5759),pozoc=(-23.4925,-58.797),taipei=(25.033,121.5654),mvd=(-34.9011,-56.1645),cebo=(-33.2667,-53.7833),bella=(-30.2597,-57.5992),ssal=(13.6929,-89.2182),stana=(13.853,-89.63),
managua=(12.115,-86.2362),corn=(12.17,-83.05),sjose=(9.9281,-84.0907),icoco=(5.5282,-87.0574),pcity=(8.9824,-79.5199),darien=(7.76,-77.7),
hawai=(21.3069,-157.8583),parenas=(-53.1638,-70.9171),cusco=(-13.532,-71.9675),pascua=(-27.15,-109.4333),madrid=(40.4168,-3.7038),auck=(-36.8485,174.7633),yakarta=(-6.2,106.85),para=(-7.0367,-55.4172),morona=(-2.7167,-78.3167))
def pt(c): la,lo=CI[c];lo=lo+360 if lo<-132 else lo;return [lo,la]
def an(c):
    la,lo=CI[c];x=(lo+180+180)%360-180;x=x+360 if x<-132 else x;return [round(x,4),-la]
def v(p,c,res,txt,mar=0,**k): return dict(p=p,o=pt(c),d=an(c),mar=bool(mar),res=res,txt=txt,**k)
E='excited';RI='laughing, teasing';G='shouting, burning, in pain';Q='confused, surprised';C='amused, relaxed';N='conversational, natural';D='determined, excited';S='shouting, panicking';F='curious, friendly'
def g(*l): return l
X={}
X['mx']=dict(nom='MÉXICO',tcol='#2fbf71',col='#1f9d55',mof='us',esp='gt',mof2='mx',esp3='cu',gen=['HAWÁI','BOTSUANA'],v=[v('mx','cdmx','au','ÍNDICO',1),v('us','hawai','bw','BOTSUANA',an=['elefante']),v('mx','cancun','au','ÍNDICO',1)],
 card=['*0 % EN TIERRA','México entero sale','en el océano Índico'],ovw=[82,-24],ovz=.62,sal=[['mx',62.96,-32.51,.3,'TIJUANA'],['mx',79.68,-25.69,.45,'MONTERREY',1],['mx',93.15,-21.16,.6,'CANCÚN']],
 L=g(('mx','decidido',E,'¡Dicen que abajo de México está China!'),('us','risa',RI,'¿China? ¿Apostamos, amigo?'),('mx','grito',G,'¡Pica más que el chileee!'),('mx','duda',Q,'¿Agua? ¿Y China, güey?'),('au','chulo',C,'Océano Índico, amigo. China queda lejísimos.'),
 ('us','decidido',D,'¡Me toca! Salgo desde Hawái.'),('us','duda',Q,'Eh… ¿por qué hay elefantes?'),('na','',N,'Justo al otro lado de Hawái está Botsuana.'),('mx','decidido',D,'¡Otra vez! ¡Ahora desde Cancún!'),('mx','grito',S,'¡Puro mar! ¡Otra veeez!'),('au','pasota',C,'Te guardé un flotador, amigo.'),('na','',N,'Ni un solo pedazo de México sale en tierra.'),('mx','feliz',F,'¿Y tu ciudad? ¿Dónde sale?')))
X['co']=dict(nom='COLOMBIA',tcol='#ffd21f',col='#fcd116',mof='ec',esp='pe',mof2='ve',esp3='ec',gen=['BUCARAMANGA','JAVA'],v=[v('co','cali','id','SUMATRA',an=['tiger']),v('co','buca','id','JAVA',an=['volcano','palm-tree'],ae=1.3),v('co','bogota','id','¡CASI!',1)],
 card=['*29 % EN TIERRA','El resto de Colombia','sale en el mar'],ovw=[106,-4],ovz=1.05,sal=[['co',104.42,-6.24,.3,'MEDELLÍN'],['co',105.22,-10.97,.45,'BARRANQUILLA']],dist=dict(a=[105.93,-4.71],b=[105.55,-4.71],t='5 km'),
 L=g(('co','decidido',E,'¡Parce, hago un hueco y llego a China!'),('ec','risa',RI,'¿A China? ¡Qué va, vecino!'),('co','grito',G,'¡Uy, quema, quemaaa!'),('co','miedo',Q,'¿Tigres? ¡Esto no es China!'),('id','chulo',C,'Es Sumatra, Indonesia. Justo bajo Cali.'),
 ('co','decidido',D,'Listo, ahora desde Bucaramanga.'),('co','duda',Q,'¿Y estos volcanes, parce?'),('na','',N,'Es Java, la isla más poblada del mundo.'),('co','decidido',D,'¡La última! ¡Desde Bogotá!'),('co','grito',S,'¡Agua! ¡Me ahogo, parceee!'),('id','risa',C,'¡Casi! La playa está a cinco kilómetros.'),('na','',N,'Casi el treinta por ciento de Colombia sale en tierra.'),('co','feliz',F,'¿Y tú, parce? ¿Dónde sales?')))
X['br']=dict(nom='BRASIL',tcol='#ffdf00',col='#ffdf00',mof='ar',esp='uy',mof2='ar',esp3='pe',gen=['SUR DE BRASIL','OKINAWA'],v=[v('br','brasilia','ph','PACÍFICO',1),v('br','surbr','jp','JAPÓN',an=['japanese-castle','palm-tree'],ae=1.3),v('br','amaz','id','BORNEO',an=['orangutan'])],
 card=['*11 % EN TIERRA','Filipinas, Borneo','y un trocito de Japón'],ovw=[125,9],ovz=.52,sal=[['br',136.83,22.91,.3,'RÍO'],['br',119.98,3.12,.45,'MANAOS']],
 L=g(('br','decidido',E,'¡Voy a cavar hasta Japón, meu amigo!'),('ar','risa',RI,'¿Hasta Japón? ¡Estás loco, che!'),('br','grito',G,'¡Ay, ay, qué calooor!'),('br','duda',Q,'¿Y Japón? ¡Esto es puro mar!'),('ph','chulo',C,'Es el Pacífico. Filipinas queda a ochocientos kilómetros.'),
 ('br','decidido',D,'¡Otra vez! ¡Ahora desde el sur!'),('br','feliz',Q,'¡Un castillo! ¿Será que sí?'),('na','',N,'¡Okinawa! El sur de Brasil sí sale en Japón.'),('br','decidido',D,'¡La última! ¡Desde la Amazonía!'),('br','feliz','delighted, tender','¡Orangutanes! ¡Qué lindos, gente!'),('id','feliz',C,'Bienvenido a Borneo, vecino de abajo.'),('na','',N,'Solo el once por ciento de Brasil sale en tierra.'),('br','feliz',F,'¿Y tú? ¿Dónde sales?')))
X['ve']=dict(nom='VENEZUELA',tcol='#ffcc00',col='#ffcc00',mof='co',esp='br',mof2='co',esp3='br',gen=['ANZOÁTEGUI','BALI'],v=[v('ve','caracas','id','ÍNDICO',1),v('ve','anzo','id','BALI',an=['hindu-temple','palm-tree'],ae=1.25),v('ve','angel','id','MAR DE FLORES',1)],
 card=['*24 % EN TIERRA','Todo en Indonesia:','Bali, Java y Borneo'],ovw=[114,-7],ovz=1.05,sal=[['ve',108.39,-10.64,.3,'MARACAIBO']],
 L=g(('ve','decidido',E,'¡Epa! ¿Qué hay debajo de Caracas?'),('co','risa',RI,'¿Debajo? ¡El metro, vecino!'),('ve','grito',G,'¡Naguará, qué calooor!'),('ve','duda',Q,'¡Agua! ¿Y ahora qué, pana?'),('id','chulo',C,'Estás al sur de Java. ¡Nada doscientos kilómetros!'),
 ('ve','decidido',D,'¡No me rindo! ¡Desde Anzoátegui!'),('ve','feliz',Q,'¿Palmeras y templos? ¡Qué chévere!'),('na','',N,'¡Es Bali! Anzoátegui se llevó el premio.'),('ve','decidido',D,'¡Y ahora, desde el Salto Ángel!'),('ve','grito',S,'¡De una cascada, al maaar!'),('id','pasota',C,'Mar de Flores, amigo. Suena bonito.'),('na','',N,'Casi una cuarta parte de Venezuela sale en Indonesia.'),('ve','feliz',F,'¿Y tú, pana? ¿Dónde sales?')))
X['ec']=dict(nom='ECUADOR',tcol='#ffdd00',col='#ffdd00',mof='pe',esp='co',mof2='pe',esp3='co',gen=['YASUNÍ','SINGAPUR'],v=[v('ec','quito','id','SUMATRA',an=['tiger','palm-tree']),v('ec','yasuni','sg','SINGAPUR',an=['cityscape','office-building'],ae=1.35),v('ec','galap','in','ÍNDICO',1)],
 card=['*68 % EN TIERRA','Indonesia, Malasia','y hasta Singapur'],ovw=[101.5,1.5],ovz=1.9,sal=[],
 L=g(('ec','decidido',E,'¡Mitad del mundo! ¿Qué habrá abajo?'),('pe','risa',RI,'¿Abajo? ¡La otra mitad, causa!'),('ec','grito',G,'¡Arrarray, que me quemooo!'),('ec','duda',Q,'¡Selva! ¿Sigo en el Oriente?'),('id','chulo',C,'Es Sumatra. ¡Aquí también pasa la línea ecuatorial!'),
 ('ec','decidido',D,'¡Ahora, desde el Yasuní!'),('ec','duda',Q,'¿Rascacielos? ¿Y mis monos?'),('na','',N,'Singapur: un país más chico que el Yasuní.'),('ec','decidido',D,'¡Y ahora, desde Galápagos!'),('ec','grito',S,'¡Solo agua! ¡Y sin tortugaaas!'),('in','pasota',C,'Océano Índico, amigo. Hay sitio de sobra.'),('na','',N,'Dos tercios de Ecuador sí salen en tierra firme.'),('ec','feliz',F,'¿Y tú? ¿Dónde sales?')))
X['bo']=dict(nom='BOLIVIA',tcol='#f9e300',col='#f9e300',mof='pe',esp='py',mof2='pe',esp3='br',gen=['LAGUNA COLORADA','CHINA'],v=[v('bo','lapaz','my','¡EL MAR!',1),v('bo','lagcol','cn','CHINA',an=['red-paper-lantern','cooked-rice'],ae=1.1),v('bo','sanmat','ph','FILIPINAS',an=['water-buffalo','sheaf-of-rice'])],
 card=['*95 % AL MAR','Casi toda Bolivia','tiene mar… debajo'],ovw=[115.5,16.5],ovz=1.05,sal=[['bo',116.82,17.78,.35,'SANTA CRUZ']],
 L=g(('bo','decidido',E,'¡Si cavo desde La Paz, encuentro el mar!'),('pe','risa',RI,'¿El mar? ¡Si vives en las nubes!'),('bo','grito',G,'¡Quema más que la llajuaaa!'),('bo','feliz','overjoyed','¡Mar! ¡Muchísimo mar!'),('my','chulo',C,'Mar de la China Meridional. ¡Al agua, amigo!'),
 ('bo','decidido',D,'¡Otra! ¡Desde la Laguna Colorada!'),('bo','duda',Q,'¿Y mis flamencos? ¿Dónde estoy?'),('na','',N,'¡En China! El sur de Bolivia sí lo logra.'),('bo','decidido',D,'¡La última! ¡Desde San Matías!'),('bo','feliz',Q,'¿Búfalos y arroz? ¡Qué rico!'),('ph','feliz',C,'¡Bienvenido a Filipinas, amigo!'),('na','',N,'Pero el noventa y cinco por ciento de Bolivia sale al mar.'),('bo','feliz',F,'¿Y tú? ¿Dónde sales?')))
X['gt']=dict(nom='GUATEMALA',tcol='#6ec1f0',col='#ffffff',mof='mx',esp='bz',mof2='mx',esp3='sv',gen=['PUNTA ARENAS','SIBERIA'],v=[v('gt','guate','au','ÍNDICO',1),v('cl','parenas','ru','SIBERIA',an=['evergreen-tree','snow-capped-mountain'],ae=1.2,nieve=True),v('gt','tikal','au','ÍNDICO',1)],
 card=['*0 % EN TIERRA','La isla más cercana,','a más de 670 km'],ovw=[91,-14.5],ovz=2.0,sal=[['gt',89.49,-14.63,.3,'GUATEMALA']],
 L=g(('gt','decidido',E,'¡Este hoyo sale en China, vos!'),('mx','risa',RI,'Yo ya probé, güey… ¡y no!'),('gt','grito',G,'¡Esto parece un volcáaan!'),('gt','duda',Q,'¡Agua por todos lados, vos!'),('au','chulo',C,'La ciudad de Guatemala sale en pleno Índico.'),
 ('cl','decidido',D,'¡Permiso! Yo voy desde Punta Arenas.'),('cl','duda',Q,'¿Más nieve? ¿Sigo en casa, po?'),('na','',N,'Es Siberia, junto al lago Baikal.'),('gt','decidido',D,'¡Ahora yo, desde Tikal!'),('gt','grito',S,'¡Ni los mayas me salvaaan!'),('au','pasota',C,'¿Otra vez tú? Toma, un coco.'),('na','',N,'Toda Guatemala sale en el océano Índico.'),('gt','feliz',F,'¿Y vos? ¿Dónde salís?')))
X['do']=dict(nom='REP. DOMINICANA',tcol='#ff5a5f',col='#ff5a5f',mof='cu',esp='ht',mof2='cu',esp3='jm',gen=['CUSCO','VIETNAM'],v=[v('do','sdom','au','ÍNDICO',1,sinb=1),v('pe','cusco','vn','VIETNAM',an=['sheaf-of-rice','water-buffalo']),v('do','pcana','au','ÍNDICO',1,sinb=1)],
 card=['*0 % EN TIERRA','Sale en el mar,','frente a Australia'],ovw=[112,-20],ovz=1.5,sal=[['do',110.07,-18.49,.3,'SANTO DOMINGO']],
 L=g(('do','decidido',E,'¡Dame un pico, que llego a China!'),('cu','risa',RI,'¿Y vas en guagua, asere?'),('do','grito',G,'¡Diache, qué calooor!'),('do','feliz',Q,'¡Tremenda playa! ¿Y la arena?'),('au','chulo',C,'Nada quinientos kilómetros y llegas a mi casa.'),
 ('pe','decidido',D,'¡Voy yo, causa! ¡Desde Cusco!'),('pe','duda',Q,'¿Arrozales? ¿Y Machu Picchu?'),('na','',N,'Vietnam: justo al otro lado de Cusco.'),('do','decidido',D,'¡Ahora, desde Punta Cana!'),('do','grito',S,'¡De playa en playaaa!'),('au','risa',C,'¡Mejor! Estás cien kilómetros más cerca.'),('na','',N,'Todo el país sale al mar, frente a Australia.'),('do','feliz',F,'¿Y tú? ¿Dónde caes?')))
X['cu']=dict(nom='CUBA',tcol='#ff4b55',col='#ff4b55',mof='es',esp='jm',mof2='cu',esp3='do',gen=['MADRID','NUEVA ZELANDA'],v=[v('cu','habana','au','ÍNDICO',1),v('es','madrid','nz','N. ZELANDA',an=['oveja']),v('cu','scuba','au','ÍNDICO',1)],
 card=['*0 % EN TIERRA','Cuba también es isla','al otro lado del mundo'],ovw=[101,-22],ovz=1.15,sal=[['cu',97.63,-23.11,.3,'LA HABANA']],
 L=g(('cu','decidido',E,'¡Asere, abajo de La Habana está China!'),('es','risa',RI,'¡Venga ya! ¿Te apuestas un café?'),('cu','grito',G,'¡Esto es un hornooo!'),('cu','duda',Q,'¡Agua! Bueno… ya estoy acostumbrado.'),('au','chulo',C,'Mi casa está a mil quinientos kilómetros.'),
 ('es','decidido',D,'¡Aparta, tío! ¡Desde Madrid!'),('es','duda',Q,'Esa oveja me mira raro.'),('na','',N,'Nueva Zelanda: casi lo opuesto a España.'),('cu','decidido',D,'¡Ahora, desde Santiago de Cuba!'),('cu','grito',S,'¡Más agua! ¡Me arrugooo!'),('au','pasota',C,'Tranquilo: sigues siendo una isla.'),('na','',N,'Cuba entera sale en medio del Índico.'),('cu','feliz',F,'¿Y tú, asere? ¿Dónde sales?')))
X['hn']=dict(nom='HONDURAS',tcol='#5cc8f2',col='#ffffff',mof='gt',esp='sv',mof2='gt',esp3='ni',gen=['YAKARTA','COLOMBIA'],v=[v('hn','tegu','au','ÍNDICO',1),v('id','yakarta','co','COLOMBIA',an=['vaca']),v('hn','roatan','au','ÍNDICO',1)],
 card=['*0 % EN TIERRA','Lo más cerca:','las islas Cocos'],ovw=[94,-14],ovz=2.0,sal=[['hn',92.81,-14.07,.3,'TEGUCIGALPA']],
 L=g(('hn','decidido',E,'¡Maje, hagamos un hoyo hasta China!'),('gt','risa',RI,'¿Hasta China? ¡Yo caí al mar!'),('hn','grito',G,'¡Se me tuestan las baleadaaas!'),('hn','duda',Q,'¡Puro mar, maje! ¿Y ahora?'),('au','chulo',C,'Busca las islas Cocos. ¡Están cerca!'),
 ('id','decidido',D,'¡Yo voy al revés! ¡Desde Yakarta!'),('id','duda',Q,'¿Vacas y montañas? ¿Dónde estoy?'),('na','',N,'¡En Colombia! Yakarta sale en Santander.'),('hn','decidido',D,'¡Va la última! ¡Desde Roatán!'),('hn','grito',S,'¡A bucear otra veeez!'),('au','risa',C,'¿Trajiste el snorkel? ¡Qué profesional!'),('na','',N,'Honduras entera sale en el océano Índico.'),('hn','feliz',F,'¿Y vos? ¿Dónde salís?')))
X['py']=dict(nom='PARAGUAY',tcol='#ff5a5f',col='#e04a4a',mof='uy',esp='bo',mof2='uy',esp3='jp',gen=['POZO COLORADO','TAIWÁN'],v=[v('py','asun','jp','PACÍFICO',1,sinb=1),v('py','pozoc','tw','TAIWÁN',an=['mountain','evergreen-tree'],ae=1.3),v('tw','taipei','ar','FORMOSA',an=['vaca'])],
 card=['*FORMOSA ↔ FORMOSA','Taiwán y Formosa (Argentina)','están frente a frente'],ovw=[121,23.2],ovz=1.55,sal=[],
 L=g(('py','decidido',E,'¡Preparo el tereré y cavo hasta Asia!'),('uy','risa',RI,'¿Hasta Asia? ¡Llevate otro termo!'),('py','grito',G,'¡Se me calentó el terereee!'),('py','feliz','overjoyed','¡Mar! ¡Y yo sin malla!'),('jp','chulo',C,'Taiwán está a solo cincuenta kilómetros.'),
 ('py','decidido',D,'¡Cerquita! ¡Ahora, desde Pozo Colorado!'),('py','duda',Q,'¿Montañas? ¡Si el Chaco es plano!'),('na','',N,'¡Taiwán! Derechito a sus montañas.'),('tw','decidido',D,'¡Me toca! Cavo desde Taipéi.'),('tw','duda',Q,'¿Vacas? ¿Esto es Paraguay?'),('ar','risa',C,'¡Casi! Es Formosa, Argentina, che.'),('na','',N,'Y Taiwán también se llamó Formosa. ¡Frente a frente!'),('py','feliz',F,'¿Y vos? ¿Dónde salís?')))
X['uy']=dict(nom='URUGUAY',tcol='#7db8ff',col='#ffffff',mof='ar',esp='py',mof2='ar',esp3='br',gen=['CEBOLLATÍ','COREA DEL SUR'],v=[v('uy','mvd','kr','M. AMARILLO',1,sinb=1),v('uy','cebo','kr','COREA',an=['volcano','tangerine']),v('uy','bella','cn','CHINA',an=['red-paper-lantern','palm-tree'],ae=1.1)],
 card=['*0,5 % EN TIERRA','Un pedacito en Corea','y otro en China'],ovw=[124,33],ovz=1.75,sal=[['uy',123.84,34.9,.3,'MONTEVIDEO',1]],
 L=g(('uy','decidido',E,'¡Bo, yo cavo y salgo en China!'),('ar','risa',RI,'¿Vos? ¡Yo te gané de mano, che!'),('uy','grito',G,'¡Se me hierve el mateee!'),('uy','duda',Q,'¡Agua! ¿Esto es China, bo?'),('kr','chulo',C,'El mar Amarillo. Corea, a ciento cincuenta kilómetros.'),
 ('uy','decidido',D,'¡Otra! ¡Desde Cebollatí, en Rocha!'),('uy','duda',Q,'¿Un volcán y mandarinas, bo?'),('na','',N,'¡La isla de Jeju, en Corea del Sur!'),('uy','decidido',D,'¡La última! ¡Desde Bella Unión!'),('uy','feliz',Q,'¡Tierra! ¿Dónde estoy ahora?'),('cn','feliz',C,'¡En China! Te costó, ¿eh?'),('na','',N,'Menos del uno por ciento de Uruguay sale en tierra.'),('uy','feliz',F,'¿Y vos, bo? ¿Dónde salís?')))
X['sv']=dict(nom='EL SALVADOR',tcol='#6aa5ff',col='#ffffff',mof='hn',esp='gt',mof2='hn',esp3='gt',gen=['ISLA DE PASCUA','INDIA'],v=[v('sv','ssal','au','ÍNDICO',1),v('cl','pascua','in','INDIA',an=['camel','two-hump-camel'] and ['camel']),v('sv','stana','au','ÍNDICO',1)],
 card=['*0 % EN TIERRA','Cae enterito','en el océano Índico'],ovw=[91.2,-13.7],ovz=3.0,sal=[['sv',90.78,-13.69,.3,'SAN SALVADOR']],
 L=g(('sv','decidido',E,'¡Soy chiquito, pero llego a China!'),('hn','risa',RI,'¿A China? ¡Yo acabé en el mar!'),('sv','grito',G,'¡Estoy como pupusa en comaaal!'),('sv','feliz',Q,'¡Qué olas! ¿Y mi tabla?'),('au','chulo',C,'Pleno Índico, amigo. ¡Súbete a la mía!'),
 ('cl','decidido',D,'¡Oye, po! ¡Desde Isla de Pascua!'),('cl','duda',Q,'¿Camellos? ¿Y mis moáis, po?'),('na','',N,'Es la India, en el desierto de Thar.'),('sv','decidido',D,'¡Ahora, desde el volcán de Santa Ana!'),('sv','grito',S,'¡Agua! ¡Se apagó el volcáaan!'),('au','pasota',C,'Al menos aquí hay buenas olas.'),('na','',N,'El Salvador es pequeño: cae enterito al agua.'),('sv','feliz',F,'¿Y vos? ¿Dónde salís?')))
X['ni']=dict(nom='NICARAGUA',tcol='#5fb0ff',col='#ffffff',mof='cr',esp='hn',mof2='cr',esp3='hn',gen=['PARÁ, BRASIL','FILIPINAS'],v=[v('ni','managua','au','ÍNDICO',1),v('br','para','ph','FILIPINAS',an=['palm-tree','coconut'],ae=1.15),v('ni','corn','au','¡CASI!',1)],
 card=['*¡POR SOLO 3 KM!','Corn Island casi sale','en las islas Cocos'],ovw=[95.4,-12.7],ovz=2.2,sal=[['ni',93.76,-12.12,.3,'MANAGUA']],
 L=g(('ni','decidido',E,'¡Me voy a China por debajo, chele!'),('cr','risa',RI,'¿Por debajo? ¡Suerte con eso, mae!'),('ni','grito',G,'¡Más caliente que un nacatamaaal!'),('ni','duda',Q,'¡Agua! ¡Y ni un barquito!'),('au','chulo',C,'Aquí en el Índico solo pasan ballenas.'),
 ('br','decidido',D,'¡Permiso! Voy yo, desde Pará.'),('br','duda',Q,'¿Cocos, cocos y más cocos?'),('na','',N,'Filipinas: la isla de Mindanao.'),('ni','decidido',D,'¡La última! ¡Desde Corn Island!'),('ni','grito','shouting, excited','¡Agua! Pero… ¡veo palmeras!'),('au','feliz',C,'¡Las islas Cocos! A solo tres kilómetros.'),('na','',N,'Nadie en Centroamérica queda tan cerca de tierra.'),('ni','feliz',F,'¿Y vos? ¿Dónde salís?')))
X['cr']=dict(nom='COSTA RICA',tcol='#ff5a5f',col='#e04a4a',mof='pa',esp='ni',mof2='pa',esp3='ni',gen=['MORONA SANTIAGO','MALASIA'],v=[v('cr','sjose','au','ÍNDICO',1),v('ec','morona','my','MALASIA',an=['cityscape','palm-tree'],ae=1.3),v('cr','icoco','id','ÍNDICO',1)],
 card=['*0 % EN TIERRA','Ni la Isla del Coco','se salva del agua'],ovw=[95.8,-9.8],ovz=2.3,sal=[['cr',95.91,-9.93,.3,'SAN JOSÉ']],
 L=g(('cr','decidido',E,'¡Pura vida! ¡Me voy a China cavando!'),('pa','risa',RI,'¿Cavando? ¡Haz un canal, vecino!'),('cr','grito',G,'¡Mae, qué calooor!'),('cr','duda',Q,'¿Mar? Bueno… ¡pura vida!'),('au','chulo',C,'Cerca hay unas islas que se llaman Cocos.'),
 ('ec','decidido',D,'¡Voy yo, desde Morona Santiago!'),('ec','duda',Q,'¿Y esta ciudad gigante?'),('na','',N,'Malasia, cerquita de Kuala Lumpur.'),('cr','decidido',D,'¿Cocos? ¡Yo tengo Isla del Coco!'),('cr','grito',S,'¡Y también sale en el maaar!'),('id','risa',C,'Mucho coco y poca tierra, amigo.'),('na','',N,'Toda Costa Rica sale en altamar, en el Índico.'),('cr','feliz',F,'¿Y tu ciudad, mae? ¿Dónde sale?')))
X['pa']=dict(nom='PANAMÁ',tcol='#ff5a5f',col='#e04a4a',mof='cr',esp='co',mof2='cr',esp3='co',gen=['AUCKLAND','ANDALUCÍA'],v=[v('pa','pcity','id','ÍNDICO',1),v('nz','auck','es','ESPAÑA',an=['ox','guitar']),v('pa','darien','id','ÍNDICO',1)],
 card=['*¡TRES OCÉANOS!','Atlántico, Pacífico…','¡y el Índico debajo!'],ovw=[100,-8.2],ovz=2.0,sal=[['pa',100.48,-8.98,.3,'CIUDAD DE PANAMÁ']],
 L=g(('pa','decidido',E,'¡Ya hice un canal! ¡Ahora, un túnel!'),('cr','risa',RI,'¿Un túnel? ¿Y a dónde, mae?'),('pa','grito',G,'¡Chuleta, qué calooor!'),('pa','feliz',Q,'¡Otro océano! ¡Ya tengo tres!'),('id','chulo',C,'El Índico. ¿También vas a cobrar peaje?'),
 ('nz','decidido',D,'¡Yo voy al revés, desde Auckland!'),('nz','duda',Q,'¿Toros y guitarras? ¿Dónde estoy?'),('na','',N,'¡En Andalucía! Auckland sale en España.'),('pa','decidido',D,'¡Ahora, desde el Darién!'),('pa','grito',S,'¡Chuzo! ¡Más maaar!'),('id','pasota',C,'La isla más cercana, a doscientos cincuenta kilómetros.'),('na','',N,'Todo Panamá sale en el Índico. ¡Tres océanos!'),('pa','feliz',F,'¿Y tú? ¿Dónde sales?')))
NE=dict(mx='Mexico',co='Colombia',br='Brazil',ve='Venezuela',ec='Ecuador',bo='Bolivia',gt='Guatemala',do='Dominican Republic',cu='Cuba',hn='Honduras',py='Paraguay',uy='Uruguay',sv='El Salvador',ni='Nicaragua',cr='Costa Rica',pa='Panama')
def voces(ls):
    q=[];[q.append(l[0]) for l in ls if l[0]!='na' and l[0] not in q];B={k:V[k] for k in('mx','co','us','es')};libres=[x for x in('x1','x2','x3','x4','x5','co','mx','us','es') if x not in q];return {x:B[x] if x in B else V[libres.pop(0)] for x in q}
def fish(ks):
    ids=[V['na']];t=''
    for k in ks:
        vm=voces(X[k]['L'])
        for z in vm.values():
            if z not in ids: ids.append(z)
        for q,_,e,x in X[k]['L']: t+=f"<|speaker:{0 if q=='na' else ids.index(vm[q])}|>[{e+(', '+AC[q] if q in AC else '')}] {x}"
    return ids,t
if __name__=='__main__':
    fo=W+'plan/formas.json'
    if not os.path.exists(fo):
        from anti import C;FO={}
        for k,n in NE.items():
            tot=max(q.area for q in C[n]);o=[]
            for q in C[n]:
                if q.area<tot*.004: continue
                s=q.simplify({'mx':.12,'br':.15,'sv':.015}.get(k,.05 if q.area>8 else .025));o.append([[round((x[0]+360)%360-180 if False else x[0]+180,3),round(-x[1],3)] for x in s.exterior.coords])
            FO[k]=o
        json.dump(FO,open(fo,'w'))
    FO=json.load(open(fo));ic=set();im='';li=''
    for k,p in X.items():
        assert len(p['L'])==13 and p['mof2']!=p['v'][1]['p'] and p['esp3']!=p['v'][2]['p'],k
        json.dump({'msgs':[dict(id=i,quien=l[0],cara=l[1] or 'neutral',antes=ANT[i],texto=l[3]) for i,l in zip(IDS,p['L'])]},open(R+f'A_{k}.json','w'),ensure_ascii=False,indent=1)
        c={a:b for a,b in p.items() if a!='L'};c['forma']=FO[k];c['tipo']='agujero';json.dump(c,open(R+f'A_{k}_cfg.json','w'),ensure_ascii=False)
        for q in p['v']: ic|=set(q.get('an',[]))
    ic-={'oveja','vaca','elefante'};F=json.load(open('/home/claude/pN/data/ico/fluent.json'));al=F.get('aliases',{})
    for x in ic:
        if x not in F['icons'] and x not in al: print('FALTA',x)
    json.dump({'i':{x:F['icons'][x if x in F['icons'] else al[x]['parent']]['body'] for x in sorted(ic) if x in F['icons'] or x in al}},open(R+'iconos.json','w'))
    if sys.argv[1:]: a,b=fish(sys.argv[1:]);print(json.dumps(a));print(b);print(len(b.encode()))
