# LOS PAÍSES JUEGAN AL ESCONDITE. (id, quién, tono, texto, extras)
# ronda: c país, donde (lon,lat) escondite, g giro, reg (lon,lat,al) zona de búsqueda, seg segundos de búsqueda
D=dict
R=[
('IT',D(donde=(178,-28),g=0,reg=(171,-32.5,.62),seg=5),[
 ('N','misterioso','Ahora mismo hay un país escondido en este mapa. Míralo bien. Tienes cinco segundos.','busca'),
 ('N','divertido','¿Lo has visto? Es Italia. Haciéndose pasar por Nueva Zelanda.','halla'),
 ('IT','annoyed','¡No vale! ¡Me ha delatado la bota!',''),
 ('NZ','smug','Pues te quedaba bien, eh.',''),
 ('N','energico','Trece países. Un solo mapa. Y yo la ligo. A ver si los encuentras tú antes que yo.','fin')]),
('CU',D(donde=(108.5,-11.2),g=4,reg=(113,-6,.55),seg=12),[
 ('N','energico','Primer escondido. Cuba.','salta'),
 ('CU','happy','¡A mí no me encuentra nadie, asere!',''),
 ('N','misterioso','Pista. Es larga, es fina… y se ha ido a un barrio lleno de islas.','busca'),
 ('N','excited','¡Ahí! Debajo de Java.','halla'),
 ('CU','surprised','¡Pero si aquí hay miles de islas! ¿Cómo me viste?',''),
 ('ID','proud','Diecisiete mil. Y me las sé todas por su nombre.',''),
 ('CU','teasing','¿Todas? ¿Y esa de ahí?',''),
 ('ID','calm','Esa se llama Paco.','fin')]),
('CL',D(donde=(-131,37),g=20,reg=(-118,36,.98),seg=12),[
 ('N','energico','Segundo. Chile. Y Chile tiene un problema. Mide más de cuatro mil kilómetros de largo.','salta'),
 ('CL','worried','¿Y dónde me meto yo, po?',''),
 ('N','misterioso','Pista. No cabe en una esquina… así que se ha puesto de perfil.','busca'),
 ('N','excited','¡Te pillé! Pegado a California.','halla'),
 ('CL','sad','¡Pero si estaba súper flaco!',''),
 ('US','annoyed','¿Quién me ha tapado la playa?',''),
 ('CL','smug','Ahora la playa es mía. Y son cuatro mil kilómetros, cachai.',''),
 ('US','surprised','…¿La alquilas?','fin')]),
('UY',D(donde=(-99.5,38.5),g=0,reg=(-96,39,.62),seg=12),[
 ('N','energico','Tercero. Uruguay. Pequeño, tranquilo y con el mate debajo del brazo.','salta'),
 ('N','misterioso','Pista. Ahora mismo está jurando que es de Texas de toda la vida.','busca'),
 ('N','excited','¡Quieto ahí! El que está en medio de Kansas.','halla'),
 ('UY','cheerful','¡Howdy, bo!',''),
 ('N','sospecha','¿Bo?',''),
 ('UY','worried','…Ta. Me agarraste.',''),
 ('US','confused','Un momento. ¿Este no es uno de los míos?',''),
 ('UY','smug','Hace dos semanas que pago impuestos y nadie dijo nada.','fin')]),
('JP',D(donde=(127.5,20.5),g=-28,reg=(125,20,.60),seg=12),[
 ('N','energico','Cuarto. Japón. El más educado del juego.','salta'),
 ('JP','polite','Disculpe. ¿Puedo esconderme aquí un momento?',''),
 ('PH','happy','Claro. Pasa, pasa. ¿Has comido?',''),
 ('N','misterioso','Pista. Se ha escondido al final de una fila de islas. Y ha dejado los zapatos fuera.','busca'),
 ('N','excited','¡Ahí está! Entre Taiwán y Filipinas.','halla'),
 ('JP','polite','Perdón por haberme escondido tan bien.',''),
 ('PH','laughing','¡No se quería ir! ¡Ha fregado los platos!','fin')]),
('PE',D(donde=(121.5,2.0),g=0,reg=(121,0,.75),seg=12),[
 ('N','energico','Quinto. Perú. Y Perú ha visto lo de las islas y le ha gustado la idea.','salta'),
 ('N','misterioso','Pista. Él se cree una islita. No lo es.','busca'),
 ('N','amused','Perú. Que te veo. Que tapas medio mar.','halla'),
 ('PE','sad','¡Pucha! ¡Se me salía la barriga!',''),
 ('ID','annoyed','¿Otro? ¿Pero esto qué es, un hotel?',''),
 ('PE','proud','Es que comí ceviche antes de venir.',''),
 ('ID','interested','…¿Ha sobrado?','fin')]),
('NO',D(donde=(-81,-47),g=-168,reg=(-76,-46,.62),seg=12),[
 ('N','energico','Sexto. Noruega. Fría, elegante y llena de fiordos.','salta'),
 ('N','misterioso','Pista. Ha buscado una costa rota en mil pedazos, igualita que la suya. Pero en la otra punta del mundo.','busca'),
 ('N','excited','¡En el sur de Chile! Y encima, boca abajo.','halla'),
 ('NO','calm','Aquí también hay fiordos. Y pingüinos. Yo no me muevo.',''),
 ('CL','happy','Quédate, po. Pero trae salmón.',''),
 ('NO','surprised','¿Salmón? ¡Si tú ya tienes salmón!',''),
 ('CL','smug','Sí. Y me lo enseñaste tú.','fin')]),
('*1',D(varios=dict(IE=(78.5,1.5),CH=(8,22.5),KR=(52,-2)),g=0,reg=(42,10,1.25),seg=15),[
 ('N','energico','¡Ronda relámpago! Tres a la vez. Irlanda, Suiza y Corea del Sur. Quince segundos. Búscalos a todos.','salta'),
 ('N','misterioso','Dos se han ido al agua. Y uno… a la arena.','busca'),
 ('N','excited','Irlanda, debajo de Sri Lanka. Corea, delante de Somalia. Y Suiza, en mitad del Sáhara.','halla'),
 ('CH','annoyed','Se me está derritiendo todo el chocolate.',''),
 ('N','divertido','¿Has encontrado a los tres? Entonces sigues vivo.','fin')]),
('RU',D(donde=(20,4),g=0,reg=(20,8,1.9),seg=0),[
 ('N','energico','Séptimo. Rusia.','rusia'),
 ('RU','whispering','No me ves.',''),
 ('N','deadpan','Te veo desde la Luna.',''),
 ('RU','whispering','¿Y ahora?',''),
 ('N','deadpan','También.',''),
 ('EG','annoyed','¡Quita, que pesas! ¡Que me aplastas las pirámides!','halla'),
 ('RU','sad','Yo nunca gano a este juego.',''),
 ('N','amable','Diecisiete millones de kilómetros cuadrados, Rusia. No es culpa tuya.','fin')]),
('IS',D(donde=(-96,71.8),g=0,reg=(-94,73,.55),seg=12),[
 ('N','energico','Octavo. Islandia. Y este es de los difíciles.','salta'),
 ('N','misterioso','Pista. Blanco sobre blanco. Aquí hace un frío horrible… y él está encantado.','busca'),
 ('N','excited','¡Entre las islas del norte de Canadá!','halla'),
 ('CA','apologetic','Perdón. Me pidió que no dijera nada.',''),
 ('IS','annoyed','¡Canadá! ¡Me lo prometiste!',''),
 ('CA','apologetic','¡Es que me preguntó con mucha educación!',''),
 ('N','orgulloso','Yo ni siquiera había preguntado.','fin')]),
('PT',D(donde=(50.8,41.6),g=0,reg=(50,42,.42),seg=12),[
 ('N','energico','Noveno. Portugal. Que solo ha puesto una condición. Que haya mar.','salta'),
 ('N','misterioso','Pista. Mar, lo que se dice mar… tiene. Pero se ha equivocado de mar.','busca'),
 ('N','excited','¡En medio del mar Caspio! ¡Haciendo de isla!','halla'),
 ('PT','sad','¡Aquí no hay ni una ola!',''),
 ('KZ','calm','Es que técnicamente es un lago.',''),
 ('PT','surprised','¿Un LAGO? ¡Me he traído la tabla de surf!',''),
 ('N','divertido','Lleva tres horas esperando la primera.','fin')]),
('EG',D(donde=(128.5,-25.5),g=0,reg=(133,-25,.75),seg=12),[
 ('N','energico','Décimo. Egipto. Cuadrado, marrón y muy digno.','salta'),
 ('N','misterioso','Pista. Se ha ido a otro desierto. Uno con animales muy raros.','busca'),
 ('N','excited','¡En mitad de Australia!','halla'),
 ('EG','proud','Llevo cinco mil años escondiendo faraones. Esto era fácil.',''),
 ('AU','cheerful','Colega, llevas un canguro encima.',''),
 ('EG','surprised','¿Eso es un canguro? ¡Le estaba haciendo un templo!','fin')]),
('*2',D(varios=dict(GH=(-53,-9.5),KH=(-65.5,-34.5),LK=(-59.5,14.2)),g=0,reg=(-58,-10,1.2),seg=15),[
 ('N','energico','¡Segunda ronda relámpago! Ghana, Camboya y Sri Lanka. Y esta es mala, mala.','salta'),
 ('N','misterioso','Dos se han disfrazado de provincia. Y la otra, de isla del Caribe.','busca'),
 ('N','excited','Ghana, dentro de Brasil. Camboya, dentro de Argentina. Y Sri Lanka, al lado de Venezuela.','halla'),
 ('LK','cheerful','¡Aquí también hace calor! ¡Y ponen salsa!',''),
 ('N','divertido','Si has encontrado a los tres, tú no eres de este planeta.','fin')]),
('NZ',D(donde=(0,0),g=0,reg=(0,0,1.0),seg=12),[
 ('N','energico','Undécimo. Nueva Zelanda. El país que desaparece de todos los mapas.','salta'),
 ('N','misterioso','Pista. Está en la pantalla. Pero no en el mapa.','busca'),
 ('N','surprised','¡Un momento! ¿Estás DETRÁS DEL MARCADOR?','halla'),
 ('NZ','cheerful','¡Hola! Nadie me busca nunca, así que me he puesto cómoda.',''),
 ('AU','teasing','¿Tú también jugabas?',''),
 ('NZ','annoyed','¡Siempre igual!','fin')]),
('ES',D(donde=(-3.6,40.2),g=0,reg=(20,30,2.3),seg=13),[
 ('N','energico','Duodécimo. España.','desaparece'),
 ('N','misterioso','No tengo pista. De verdad. No la veo por ningún lado. Ayúdame.','busca'),
 ('N','surprised','Espera. Espera un momento. España… ¿no te has escondido?','halla'),
 ('ES','sleepy','¿Eh? ¿Ya hemos empezado?',''),
 ('PT','laughing','¡Se ha quedado dormida contando!',''),
 ('ES','sleepy, embarrassed','Eran las cuatro de la tarde. ¿Qué esperabais?','fin')]),
('VA',D(donde=(-86.5,76.6),g=0,reg=(12.45,41.9,.9),seg=12),[
 ('N','energico','Y el último. El Vaticano. Menos de medio kilómetro cuadrado. Que ayuden todos.','salta'),
 ('N','misterioso','Buscad debajo de las islas. Detrás de las montañas. Donde sea.','busca'),
 ('VA','playful, distant','Caliente… caliente… ¡Frío!',''),
 ('RU','sad','Yo no lo veo.',''),
 ('IT','worried','¡Si vive en mi casa y tampoco lo encuentro!',''),
 ('N','resignado','Me rindo. Doce de trece. Gana el más pequeño del mundo.','rinde'),
 ('VA','laughing, distant','Y eso que he salido en pantalla.',''),
 ('N','misterioso','Es verdad. Ha salido una vez en este vídeo. Tú lo has tenido delante. ¿En qué minuto?','cierre')]),
]
V=dict(N='1bd666ea8ada44c789e0fec21cf78f33',IT='59ac2b0ad66641b5ab4666d3ed89e5d4',NZ='46e0918a02394873b5ca889b27b3fa66',CU='de3042eb048a4d37baf2e61d10183e23',ID='a41b08afbcc347bb910015cd70758283',CL='d85aae3c4f4d4c70860997c27554f533',US='fa4c9eb3dccc4806b382b40d61c6b10a',UY='86c0c042702843dbad916e916caac9ad',JP='cbe9a9a0dde34b279a9e1b5da6e766b5',PH='f983ef416c87413f986e1a5a000c385e',PE='ec0718028a2445fb9be8e8bfb56a0150',NO='274434b3256f4e4cb35f8fc9fd54c1b8',RU='b871e425b6c0442baa5cf73f6c336bbe',EG='b26519ebdcd14bec967c020c5aabc927',IS='7b7c88bf825a4ab3bca27d55c26ddf16',CA='d16c5ee7505e4403b1f56b3d4d6aadc3',PT='cdc1a2dc59e24a58a8b9997a5f72081f',KZ='c1e7cc926aa5469aa966c353094d4b0b',AU='460823aa8860463abbcfce6411f9e59b',CN='fdc29e5149ea49c7b21c2556c5f05ce2',FR='525318fedcca4948acb906f2f3a9af0d',MG='c8a6088d637e45819724d64ce1295869',GR='c2733ece161747cc97af3c90e3c84673',ES='b8623413606443d5b15cdb4c35ad3c9a',VA='89f9b766ac6a4332ad26bb4e8be45d27',CH='9de2386821234365afe250a45f0eba4e',LK='ddc67d23e7574208a955824103e9805a')
AC=dict(CN='Chinese',FR='French',MG='Malagasy',GR='Greek',IT='Italian',NZ='New Zealand English',CU='Cuban',ID='Indonesian',CL='Chilean',US='American English',UY='Uruguayan',JP='Japanese',PH='Filipino',PE='Peruvian',NO='Norwegian',RU='Russian',EG='Egyptian',IS='Icelandic',CA='Canadian English',PT='Portuguese',KZ='Kazakh',AU='Australian English',ES='Castilian Spanish',VA='Italian, gentle old man',CH='Swiss French',LK='Sri Lankan')
EX=[ # colados: (antes de la ronda c, clave, ...)
('RU','FR',D(donde=(112,27.5),g=0,reg=(110,30,.80),seg=12),[
 ('N','sorprendido','Espera. Se ha colado uno que no estaba en la lista. Francia.','salta'),
 ('N','misterioso','Pista. Huele a pan recién hecho. Y a su alrededor, todo es arroz.','busca'),
 ('N','excited','¡Pillada! En el sur de China.','halla'),
 ('CN','confused','¿Quién ha puesto mantequilla en mi arroz?',''),
 ('FR','proud','De nada.',''),
 ('CN','annoyed','No era un cumplido.','fin')]),
('PT','MG',D(donde=(3,-17.5),g=0,reg=(12,-13,.80),seg=12),[
 ('N','divertido','Otra que se cuela. Madagascar. Y con un plan malísimo.','salta'),
 ('N','misterioso','Pista. Sigue siendo una isla. Y sigue al lado de África. Pero algo no cuadra.','busca'),
 ('N','excited','¡Está en el lado contrario!','halla'),
 ('MG','cheerful','Pensé que si me movía despacito, no se notaba.',''),
 ('N','divertido','Los lémures todavía están esperando en la otra costa.','fin')]),
('NZ','GR',D(donde=(-73.5,27),g=0,reg=(-73,23,.62),seg=12),[
 ('N','resignado','Y como nadie vigila la puerta… se nos cuela Grecia.','salta'),
 ('N','misterioso','Pista. Hay sol, hay playa y hay mil islitas. Pero aquí nadie rompe los platos.','busca'),
 ('N','excited','¡Ahí! Flotando al norte del Caribe.','halla'),
 ('CU','suspicious','Oye, ¿y tú quién eres, asere?',''),
 ('GR','nervous','Yo soy… las Bahamas.',''),
 ('CU','teasing','Las Bahamas no huelen a queso feta.',''),
 ('GR','sad','Siempre me delata el queso.','fin')]),
]
MED=['¿Nada todavía? Fíjate bien. De vez en cuando… parpadea.','Quedan cinco segundos.','Sigue ahí. Te está mirando.','Date prisa, que se te escapa.','Este cuesta, ¿eh?','No te fíes de nada que parezca una isla.','Mira otra vez. Más despacio.','Pista extra. Tiene ojos.']
L=[]
for k,(c,m,ls) in enumerate(R):
    for j,(q,t,x,a) in enumerate(ls): L.append(dict(id=f'r{k:02d}_{j}',r=k,c=q,t=t,tx=x,a=a))
L2=[]
for p,(an,c,m,ls) in enumerate(EX):
    for j,(q,t,x,a) in enumerate(ls): L2.append(dict(id=f'e{p}_{j}',r=c,c=q,t=t,tx=x,a=a))
for j,x in enumerate(MED): L2.append(dict(id=f'q{j}',r='M',c='N',t='misterioso',tx=x,a=''))
if __name__=='__main__':
    import json,hashlib
    n=[l for l in L2 if l['c']=='N']; r=[l for l in L2 if l['c']!='N']; O={}
    for f,q in(('esco_x',n),('esco_y',r)):
        K=list(dict.fromkeys(V[l['c']] for l in q)); T=' [long pause]\n'.join(l['tx'] if f=='esco_x' else f"<|speaker:{K.index(V[l['c']])}|>[{l['t']}, {AC[l['c']]} accent] {l['tx']}" for l in q); O[f]=[(l['id'],l['c'],l['tx']) for l in q]; print(T); print(json.dumps(K))
    p='/home/claude/his/py/tomas.json'; A=json.load(open(p)); A.update(O); json.dump(A,open(p,'w'),ensure_ascii=False)
