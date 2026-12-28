# ¿Y SI LOS PAÍSES PUDIERAN CAMBIARSE DE TERRITORIO? (El Mapa Curioso). línea: quién, tono, texto, acción
# acciones: 'mv XX lon lat giro' (al acabar la frase) · 'cam lon lat alt' · 'casa XX' · 'todos' · 'dato'
D=dict
R=[
('IN','PK','',[
 ('N','misterioso','India y Pakistán llevan casi ochenta años siendo vecinos. Y hoy, Pakistán ha hecho las maletas.',''),
 ('IN','annoyed','¿Otra vez con la música alta?',''),
 ('PK','angry','¡Es mi casa!',''),
 ('IN','angry','¡Pues se oye en la mía!',''),
 ('PK','furious','¡Se acabó! ¡Me mudo!',''),
 ('IN','furious','¡Pues múdate!','mv PK -35 19 0'),
 ('PK','surprised, delighted','…¡Anda! ¡Vistas al mar!',''),
 ('N','misterioso','Y en ese momento, todos los países del mundo pensaron exactamente lo mismo. ¿Y si me mudo yo también?','titulo')]),
('FI','','LOS QUE PASAN FRÍO',[
 ('N','energico','Las reglas. Cada país se muda una sola vez, al sitio que quiera. Y empiezan los que pasan frío.',''),
 ('FI','calm, monotone','Yo no pido mucho. Que en invierno salga el sol.',''),
 ('N','amable','En el norte de Finlandia, en invierno, el sol no sale en casi dos meses.','mv FI -66 14 0'),
 ('CU','surprised','¡Mi hermano! ¿Y tú de dónde sales?','cam -72 19 .62'),
 ('FI','calm, monotone','De la oscuridad.',''),
 ('CU','happy','¡Quítate el abrigo, que hay treinta grados!',''),
 ('FI','worried, monotone','No puedo. Nadie me ha visto nunca sin él.','')]),
('IS','','ISLANDIA',[
 ('N','divertido','Islandia dijo que quería arena. Y eligió sitio sin leer la letra pequeña.','mv IS 6 23.5 0'),
 ('IS','happy','¡Playa! ¡Qué playa tan grande!',''),
 ('DZ','calm, amused','No es una playa. Es el Sáhara.','cam 6 24.5 .55'),
 ('IS','confused','¿Y el agua?',''),
 ('DZ','calm, amused','A mil quinientos kilómetros.',''),
 ('IS','worried','…¿Y el heladero?',''),
 ('DZ','laughing','El heladero eres tú.','')]),
('QA','','LOS QUE PASAN CALOR',[
 ('N','energico','Luego están los del problema contrario. Catar. Cincuenta grados en verano.',''),
 ('QA','annoyed','Yo quiero nieve. Mucha. Y la quiero ya.','mv QA -18.6 64.8 0'),
 ('N','divertido','Se quedó con el hueco de Islandia. Y le sobró casi todo. Ahí dentro cabe casi nueve veces.','cam -18.6 64.6 .26'),
 ('QA','shivering, scared','¿Q-quién ha a-apagado la luz?',''),
 ('N','deadpan','Nadie. Son las cuatro de la tarde. Es diciembre.',''),
 ('QA','sad, shivering','¿Y a qué hora la e-encienden?',''),
 ('N','deadpan','En marzo.','')]),
('DE','','ALEMANIA',[
 ('N','divertido','Alemania también quería mudarse. Pero lo está haciendo bien.',''),
 ('DE','serious','Formulario de mudanza de territorio. Página uno de cuatrocientas.',''),
 ('PL','impatient','¿Y te vas ya, o qué?','cam 14 51.5 .40'),
 ('DE','shocked','¿Sin el sello?','')]),
('BO','','BOLIVIA QUIERE MAR',[
 ('N','serio','Bolivia no se mudaba por el tiempo. Bolivia llevaba casi ciento cincuenta años esperando una cosa. El mar.',''),
 ('BO','determined','Hoy es el día.','mv BO -84 -20 0'),
 ('BO','shouting with joy','¡Olas! ¡Tengo olas!','cam -79 -21 .62'),
 ('CL','annoyed','Oye, me estás tapando la vista, po.',''),
 ('BO','smug','¿Molesta, verdad? ¿A que molesta?',''),
 ('N','orgulloso','Dato real. Bolivia tiene Armada. Sin mar. Navega en un lago, a tres mil ochocientos metros de altura.','dato ARMADA SIN MAR'),
 ('CL','teasing','¿Y sabes nadar?',''),
 ('BO','proud','Llevo toda la vida entrenando en el lago.','')]),
('GB','','REINO UNIDO SE VA',[
 ('N','divertido','Reino Unido ya se fue de la Unión Europea. Así que lo siguiente era irse de Europa.',''),
 ('GB','elegant, proud','Sol. Playa. Y que hablen inglés.','mv GB 160 -37 0'),
 ('AU','cheerful, surprised','¿Papá? ¿Qué haces aquí?','cam 151 -36 .68'),
 ('GB','elegant, happy','Vengo a quedarme, hijo.',''),
 ('AU','nervous','…¿Cuánto es quedarse?',''),
 ('GB','scared','¿Qué es eso que tengo en la espalda?',''),
 ('AU','cheerful','Ah, eso. Una araña. De las pequeñas.',''),
 ('GB','terrified','¡Devolvedme a la lluvia!','')]),
('EG','','EGIPTO QUIERE LLUVIA',[
 ('N','amable','Hablando de lluvia. En El Cairo casi no llueve en todo el año.',''),
 ('EG','dramatic','Quiero sentir la lluvia. Una vez en la vida.','mv EG -21 53 0'),
 ('IE','cheerful','¿Lluvia? Has venido al sitio perfecto.','cam -14 53 .50'),
 ('EG','delighted','¡Qué maravilla! ¡Qué frescor!',''),
 ('EG','worried','…Oye. ¿Y cuándo para?',''),
 ('IE','confused','¿Parar? ¿Qué es parar?',''),
 ('EG','sad','Se me están encogiendo las pirámides.','')]),
('GR','TR','EL CAFÉ',[
 ('N','energico','Y llegan los que se van por culpa del vecino. Grecia y Turquía. Siglos discutiendo por un café.',''),
 ('GR','angry','¡El café es griego!',''),
 ('TR','angry','¡El café es turco!',''),
 ('GR','furious','¡Pues me lo llevo!','mv GR -29 -9 0'),
 ('BR','amused','Hola. ¿Habéis dicho café?','cam -40 -10 .72'),
 ('GR','proud','¡Sí! ¡El mío!',''),
 ('BR','laughing','Uno de cada tres cafés del mundo es mío.',''),
 ('GR','sad','…¿Tienes sitio en la mesa?','')]),
('ID','','INDONESIA, HARTA DEL AGUA',[
 ('N','energico','Indonesia. Más de diecisiete mil islas. Y harta de coger un barco para todo.',''),
 ('ID','determined','Quiero un sitio sin una gota de agua.','mv ID 79 47 0'),
 ('KZ','calm, proud','Bienvenida a Kazajistán. El país sin mar más grande del mundo.','cam 70 46 1.0'),
 ('ID','relieved, happy','¡Por fin! ¡Tierra! ¡Tierra por todas partes!',''),
 ('KZ','calm','¿Y cómo vas a ir ahora de una isla a otra?',''),
 ('ID','confused','…',''),
 ('KZ','calm, amused','A caballo.','')]),
('NL','','PAÍSES BAJOS, PERO ALTOS',[
 ('N','amable','Más de una cuarta parte de los Países Bajos está por debajo del nivel del mar.',''),
 ('NL','determined','Me voy adonde no me pille ni una ola.','mv NL 87 31 0'),
 ('NP','calm, warm','Namasté. Bienvenido al Himalaya.','cam 86 29.5 .34'),
 ('NL','proud','¡A ver quién me inunda ahora!',''),
 ('NP','calm, curious','¿Y eso que traes?',''),
 ('NL','proud','Veintitrés millones de bicicletas.',''),
 ('NP','calm, amused','Mira hacia arriba.',''),
 ('NL','horrified','…Oh, no.','')]),
('EC','','ECUADOR',[
 ('N','energico','Ecuador se cansó de vivir justo en el ecuador.',''),
 ('EC','determined','Un poquito de fresco, por favor.','mv EC -41 74 0'),
 ('N','divertido','Se fue a Groenlandia. Y al llegar, se dio cuenta de un detalle.','cam -41 73 .42'),
 ('EC','worried','…¿Y ahora cómo me llamo?','')]),
('IN','','MIENTRAS TANTO, EN INDIA',[
 ('N','divertido','Mientras tanto, India llevaba un día entero sin vecino.',''),
 ('IN','relaxed','Qué paz. Qué silencio.',''),
 ('IN','calm','Ni una discusión en todo el día.',''),
 ('IN','bored','…',''),
 ('IN','awkward, quiet','¿Pakistán? Que te toca quejarte.',''),
 ('N','amable','No contestó nadie.','')]),
('MN','MC','MONGOLIA Y MÓNACO',[
 ('N','amable','Mongolia tiene más caballos que personas. Se sentía sola. Y buscó un sitio con gente.','mv MN 88 12 0'),
 ('IN','hopeful','¡Vecino nuevo! Oye, ¿tú discutes?','cam 84 16 .85'),
 ('MN','calm, deep','No.',''),
 ('IN','disappointed','Pues no me sirves.',''),
 ('N','energico','¿Y quién se quedó con el hueco de Mongolia? El país más apretado del mundo. Mónaco.','salto MC'),
 ('MC','delighted','¡Un jardín! ¡Tengo jardín!','cam 103 46.8 .62'),
 ('N','deadpan','Dentro caben más de setecientos mil Mónacos.',''),
 ('MC','elegant, worried','Perdone. ¿Dónde se aparca el yate?','')]),
('AR','','ARGENTINA, EUROPEA',[
 ('N','energico','Argentina siempre ha dicho que es medio europea. Hoy lo iba a demostrar.','mv AR 9 52 0'),
 ('AR','proud','¡Llegué, che! ¡Prepárenme la mesa!','cam 8 50 .85'),
 ('FR','horrified','¿Se puede saber qué haces encima de mí?',''),
 ('AR','proud','Buenos Aires es la París de Sudamérica.',''),
 ('FR','annoyed','Eso solo lo dices tú.',''),
 ('IT','happy, shouting','¡Pero si habla con las manos!',''),
 ('AR','happy, shouting','¡Vos también!',''),
 ('IT','emotional','¡Es de la familia! ¡Que se quede!',''),
 ('UY','sad, alone','Che… ¿y ahora quién me ceba el mate?','cam -57 -35 .55')]),
('JP','','JAPÓN QUIERE CALMA',[
 ('N','amable','Japón nota más de mil terremotos al año. Solo quería una cosa. Que el suelo se estuviera quieto.',''),
 ('JP','polite, tired','Con permiso.','mv JP -31 -27 0'),
 ('JP','polite, surprised','No se mueve nada.','cam -31 -27 .52'),
 ('JP','polite, happy','Es precioso.',''),
 ('JP','polite, worried','…No puedo dormir.',''),
 ('N','divertido','Llevaba toda la vida durmiendo en una mecedora.','')]),
('NZ','','NUEVA ZELANDA',[
 ('N','energico','Nueva Zelanda estaba harta de que la borraran de los mapas.',''),
 ('NZ','determined','A ver quién me borra ahora.','mv NZ 1 -3 0'),
 ('N','orgulloso','Cero grados norte. Cero grados este. El centro exacto del mapa.','cam 2 0 .62'),
 ('NZ','proud','¡Ahora soy lo primero que se ve!',''),
 ('N','deadpan','Al día siguiente salió un mapa nuevo. Con la leyenda justo encima.','leyenda'),
 ('NZ','furious','¡No puede ser!','')]),
('CH','','SUIZA QUIERE PAZ',[
 ('N','amable','Suiza no quería líos con nadie. Así que se fue al sitio más solitario del planeta.','mv CH -123.4 -48.9 0'),
 ('N','misterioso','El punto Nemo. La tierra más cercana está a más de dos mil seiscientos kilómetros.','cam -123.4 -48 .42'),
 ('CH','calm, happy','Ah. Silencio.',''),
 ('CH','calm, uneasy','Mucho silencio.',''),
 ('CH','lonely, shouting','¿Hola?',''),
 ('CH','lonely','Tengo chocolate…','')]),
('US','','ESTADOS UNIDOS',[
 ('N','energico','Y entonces se mudó Estados Unidos. Y no preguntó a nadie.',''),
 ('US','proud, loud','¡Hola, Europa! ¡Vecinos!','mv US -40 41 0'),
 ('PT','horrified','¡Mis olas! ¡Me ha tapado las olas!','cam -30 36 1.0'),
 ('ES','annoyed','Oye, que ya no me da el sol de la tarde.',''),
 ('US','cheerful','¡Traigo barbacoa!',''),
 ('ES','interested','…Bueno, siéntate.',''),
 ('PK','furious, desperate','¡No me lo puedo creer! ¡Que yo me mudé para no tener vecinos!','cam -36 24 .62'),
 ('US','cheerful','¡Hola, vecino! ¿Te gusta la música alta?','')]),
('PT','','PORTUGAL',[
 ('N','amable','Sin olas, Portugal tomó una decisión. Una que llevaba quinientos años pensando.',''),
 ('PT','emotional','Me voy con el niño.','mv PT -40 3 0'),
 ('BR','emotional, happy','¡Papá! ¡Has venido!','cam -46 -5 .88'),
 ('PT','proud, emotional','¡Pero qué grande estás!',''),
 ('BR','amused','Cabes dentro de mí noventa veces.',''),
 ('ES','sad, alone','¿Vecino?','cam -5 39.8 .34'),
 ('ES','sad, alone','Ahora tengo mar por los dos lados. Y nadie a quien pedirle sal.','')]),
('CA','','CANADÁ',[
 ('N','divertido','Canadá también quería calor. Pero no quería molestar.',''),
 ('CA','apologetic','Perdón. ¿Está ocupado este océano?','mv CA -128 -8 0'),
 ('N','deadpan','Casi diez millones de kilómetros cuadrados. Cayó un poquito de agua fuera.','cam -122 -6 1.25'),
 ('CA','apologetic','Perdón. Perdón. ¿Os he mojado? Perdón.',''),
 ('MX','soaked, annoyed','No, qué va. Si yo quería ducharme.','')]),
('RU','','RUSIA',[
 ('N','divertido','Rusia también quiso mudarse. El problema era encontrar sitio.',''),
 ('RU','hopeful, deep','¿Aquí?','prueba 1'),
 ('N','deadpan','No cabes.',''),
 ('RU','hopeful, deep','¿Y aquí?','prueba 2'),
 ('N','deadpan','Tampoco.',''),
 ('RU','resigned, deep','Pues me quedo. Total, ya soy mi propio vecino.','prueba 0')]),
('VA','','EL VATICANO',[
 ('N','energico','Y hasta el Vaticano se mudó.',''),
 ('VA','happy, gentle','Necesitaba un cambio de aires.','salto VA'),
 ('N','deadpan','Se movió treinta metros.','cam 12.5 42 .20'),
 ('VA','happy, gentle','¡Uy! ¡Otra calle!',''),
 ('IT','resigned','Sigues en mi casa.','')]),
('*','','CAOS',[
 ('N','energico','Un solo día. Y el mundo quedó así.','cam -20 20 2.3'),
 ('FI','in pain, monotone','Me he quemado.','cam -66 15 .62'),
 ('IS','melting, sad','Creo que me estoy derritiendo.','cam 6 24.5 .55'),
 ('GB','terrified','¡Esta araña lleva sombrero!','cam 157 -36 .60'),
 ('QA','shivering','¿Y-ya es m-marzo?','cam -18.6 64.6 .26'),
 ('NL','exhausted','He… subido… una… cuesta.','cam 86 30 .34'),
 ('CH','lonely','¿Hola? ¿Alguien?','cam -123.4 -48 .42'),
 ('CA','apologetic','Perdón.','cam -122 -6 1.25'),
 ('N','misterioso','Nadie quería decirlo. Pero todos estaban pensando en casa.','cam 60 20 2.3')]),
('PK','IN','ESA NOCHE',[
 ('N','amable','Aquella noche, en mitad del océano, sonó un teléfono.','cam -35 19 .55'),
 ('PK','quiet, awkward','¿India?',''),
 ('IN','quiet, pretending not to care','¿Qué quieres?','cam 79 22 .80'),
 ('PK','quiet, sad','Aquí nadie me discute de críquet.','cam -35 19 .50'),
 ('IN','quiet','Aquí tampoco hay a quien ganarle.','cam 79 22 .70'),
 ('PK','offended','¿Cómo que ganarle?','cam -35 19 .45'),
 ('IN','smug','Ya me has oído.','cam 79 22 .62'),
 ('PK','angry, happy','¡Ahora mismo voy y me lo dices a la cara!','casa PK'),
 ('IN','smug, tender','Has tardado.','cam 74 27 .78'),
 ('PK','proud, tender','Había tráfico.','')]),
('*2','','TODOS A CASA',[
 ('N','energico','Y entonces volvieron los demás. Todos. A la vez.','todos'),
 ('BR','sad','Papá, llama cuando llegues.','cam -25 20 2.2'),
 ('GB','relieved','¡Está lloviendo! ¡Está lloviendo!','cam -3 54 .46'),
 ('ES','happy','¡Vecino! ¿Me dejas sal?','cam -5 39.8 .34'),
 ('PT','tender, happy','Siempre.',''),
 ('N','orgulloso','Todos los países del mundo volvieron a su sitio.','cam 30 25 2.3'),
 ('DE','triumphant','¡Ya tengo el sello! ¡Me puedo mudar!','cam 10.4 51.2 .36'),
 ('N','deadpan','Alemania. Que ya hemos acabado.',''),
 ('N','misterioso','Así que todos volvieron a casa. Bueno. Todos menos uno.','cam -79 -21 .70'),
 ('BO','shouting with joy','¡De aquí no me saca nadie!','')]),
]
MAS=[ # (antes de la escena con título T, escena)
('ARGENTINA, EUROPEA',('CN','','LOS VECINOS DE CHINA',[
 ('N','energico','China tiene catorce vecinos. Nadie en el mundo tiene más. Solo empata con Rusia.',''),
 ('CN','calm, counting','Mongolia se fue. Pakistán se fue. Quedan doce.',''),
 ('CN','satisfied','Dos felicitaciones menos en Año Nuevo.','')])),
('MONGOLIA Y MÓNACO',('DK','','DINAMARCA QUIERE UNA MONTAÑA',[
 ('N','amable','El punto natural más alto de Dinamarca mide ciento setenta y un metros. Lo llaman montaña. Con cariño.',''),
 ('DK','excited','¡Yo quiero una de verdad!','mv DK 80.5 33.5 0'),
 ('DK','amazed','¡Mamá, no se acaba nunca!','cam 83 31.5 .36'),
 ('NL','dizzy, scared','No mires abajo.',''),
 ('DK','horrified','…He mirado abajo.','')])),
('JAPÓN QUIERE CALMA',('AU','','AUSTRALIA SE HARTA',[
 ('N','energico','¿Y Australia? Australia aprovechó que había llegado Reino Unido.',''),
 ('AU','cheerful, sneaky','Papá, ¿me cuidas la casa un momentito?','mv AU 176 36 0'),
 ('AU','relaxed','Ni arañas, ni serpientes, ni cocodrilos. Qué gusto.','cam 176 36 .95'),
 ('GB','terrified, shouting','¡Se ha ido y me ha dejado a mí las arañas!','cam 157 -36 .55')])),
('PORTUGAL',('MX','GT','MÉXICO SIN VECINO',[
 ('N','misterioso','Y México se quedó sin vecino del norte.','cam -102 26 .72'),
 ('MX','whispering, curious','¿Escuchan eso?',''),
 ('MX','relieved, happy','Yo tampoco. ¡Qué a gusto!',''),
 ('GT','teasing','Oye, vos. Ahora el vecino del norte eres tú.','cam -96 20 .62'),
 ('MX','shocked','Ay, caray.','')])),
('CANADÁ',('CL','','CHILE NO APARCA',[
 ('N','divertido','Mudarse siendo Chile tiene un problema. Aparcar.',''),
 ('CL','stressed','Dale, dale, dale… que entro, po.','mv CL -8 -43 90'),
 ('ZA','confused','¿Quién ha puesto una valla en el mar?','cam 4 -39 1.15'),
 ('CL','embarrassed','Soy yo. Que de pie no cabía.',''),
 ('ZA','laughing','¿Y ese barco cómo pasa ahora?',''),
 ('CL','proud','Que dé la vuelta. Son cuatro mil kilómetros.','')])),
]
V=dict(N='1bd666ea8ada44c789e0fec21cf78f33',IN='cefd91a07b99468f9148e2580990082d',PK='28dcd01c14684153842b6d0b4713af80',FI='274434b3256f4e4cb35f8fc9fd54c1b8',CU='de3042eb048a4d37baf2e61d10183e23',IS='7b7c88bf825a4ab3bca27d55c26ddf16',DZ='07b797864a1b497b9f5dfed6fbc5fc18',QA='a4cc454c1da84ccd8d809626ce87df77',BO='ec0718028a2445fb9be8e8bfb56a0150',CL='d85aae3c4f4d4c70860997c27554f533',GB='8d8aec63a56c460cb7def795bdf754fa',AU='460823aa8860463abbcfce6411f9e59b',EG='b26519ebdcd14bec967c020c5aabc927',IE='46e0918a02394873b5ca889b27b3fa66',GR='c2733ece161747cc97af3c90e3c84673',TR='164f91694aef42509dc9ba1b7f8e2c7e',BR='2607a41f6f0c4a8bb12cae5f84e1fc64',ID='a41b08afbcc347bb910015cd70758283',KZ='c1e7cc926aa5469aa966c353094d4b0b',NL='69fc4effef064b4495d584e632e92fa6',NP='ddc67d23e7574208a955824103e9805a',AR='eb0d6a8031af48e6b419def7f9ac5662',FR='525318fedcca4948acb906f2f3a9af0d',IT='59ac2b0ad66641b5ab4666d3ed89e5d4',UY='86c0c042702843dbad916e916caac9ad',JP='cbe9a9a0dde34b279a9e1b5da6e766b5',NZ='f983ef416c87413f986e1a5a000c385e',CH='9de2386821234365afe250a45f0eba4e',US='fa4c9eb3dccc4806b382b40d61c6b10a',PT='cdc1a2dc59e24a58a8b9997a5f72081f',ES='b8623413606443d5b15cdb4c35ad3c9a',CA='d16c5ee7505e4403b1f56b3d4d6aadc3',MX='ea8b39db5e1c4be38f4f015eaf748b8e',VA='89f9b766ac6a4332ad26bb4e8be45d27',DE='164f91694aef42509dc9ba1b7f8e2c7e',PL='7b7c88bf825a4ab3bca27d55c26ddf16',EC='de3042eb048a4d37baf2e61d10183e23',MN='b871e425b6c0442baa5cf73f6c336bbe',MC='525318fedcca4948acb906f2f3a9af0d',RU='b871e425b6c0442baa5cf73f6c336bbe',CN='fdc29e5149ea49c7b21c2556c5f05ce2',DK='502e143036d64df082b70b626058d9ed',GT='86c0c042702843dbad916e916caac9ad',ZA='c8a6088d637e45819724d64ce1295869')
AC=dict(IN='Indian',PK='Pakistani',FI='Finnish',CU='Cuban',IS='Icelandic',DZ='Algerian',QA='Arabic',BO='Bolivian',CL='Chilean',GB='British',AU='Australian',EG='Egyptian',IE='Irish',GR='Greek',TR='Turkish',BR='Brazilian',ID='Indonesian',KZ='Kazakh',NL='Dutch',NP='Nepali',AR='Argentine',FR='French',IT='Italian',UY='Uruguayan',JP='Japanese',NZ='New Zealand English',CH='Swiss French',US='American English',PT='Portuguese',ES='Castilian Spanish',CA='Canadian English',MX='Mexican',VA='Italian, gentle old man',DE='German',PL='Polish',EC='Ecuadorian',MN='Mongolian',MC='elegant French',RU='Russian',CN='Chinese',DK='Danish',GT='Guatemalan',ZA='South African')
L=[dict(id=f'u{k:02d}_{j}',r=k,c=q,t=t,tx=x,a=a) for k,(c,c2,h,ls) in enumerate(R) for j,(q,t,x,a) in enumerate(ls)]
L2=[dict(id=f'w{k}_{j}',c=q,t=t,tx=x,a=a) for k,(an,(c,c2,h,ls)) in enumerate(MAS) for j,(q,t,x,a) in enumerate(ls)]
ESC=[]
for k,(c,c2,h,ls) in enumerate(R):
    for m,(an,z) in enumerate(MAS):
        if an==h: ESC.append((z[0],z[1],z[2],[(f'w{m}_{j}',)+l for j,l in enumerate(z[3])]))
    ESC.append((c,c2,h,[(f'u{k:02d}_{j}',)+l for j,l in enumerate(ls)]))
if __name__=='__main__':
    import json,hashlib
    n=[l for l in L2 if l['c']=='N']; r=[l for l in L2 if l['c']!='N']; O={}
    for f,q in(('muda_x',n),('muda_y',r)):
        K=list(dict.fromkeys(V[l['c']] for l in q)); T=' [long pause]\n'.join(l['tx'] if f=='muda_x' else f"<|speaker:{K.index(V[l['c']])}|>[{l['t']}, {AC[l['c']]} accent] {l['tx']}" for l in q); O[f]=[(l['id'],l['c'],l['tx']) for l in q]; print(T); print(json.dumps(K))
    p='/home/claude/his/py/tomas.json'; A=json.load(open(p)); A.update(O); json.dump(A,open(p,'w'),ensure_ascii=False)
