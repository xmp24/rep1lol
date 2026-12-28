# ¿Y SI CADA MENTIRA HICIERA CRECER A TU PAÍS? (El Mapa Curioso)
# acción: 'x K' (al acabar la frase crece hasta tamaño K) · 'no' (temblor y no crece) · 'dato TEXTO' · 'cam lon lat al' · 'todos'
R=[
('US','','',[
 ('N','misterioso','Hoy, cada mentira que diga un país… lo hace más grande.',''),
 ('US','proud','Yo inventé la pizza.','x 1.3'),
 ('IT','shocked','¿PERDONA?',''),
 ('US','amazed, whispering','He crecido.',''),
 ('US','excited, sly','Yo inventé… las pirámides.','x 1.65'),
 ('MX','scared','¡Oye, oye, que me aplastas!',''),
 ('N','divertido','Dos frases. Y Estados Unidos acaba de descubrir que le encanta mentir.','titulo')]),
('CN','','CHINA',[
 ('N','energico','Las reglas. Si mientes, creces. Si dices la verdad, te quedas igual. Empieza China.',''),
 ('CN','proud','Mi Gran Muralla se ve desde la Luna.','x 1.3'),
 ('N','orgulloso','Mentira. Desde la Luna no se ve ninguna construcción humana.','dato DESDE LA LUNA NO SE VE'),
 ('CN','surprised','¿No? Llevo toda la vida diciéndolo.',''),
 ('N','amable','Pues por eso has crecido.','')]),
('FR','','FRANCIA',[
 ('FR','elegant, proud','El cruasán es un invento francés.','x 1.45'),
 ('AT','annoyed','Ejem.',''),
 ('N','orgulloso','El abuelo del cruasán es un bollo austriaco. El kipferl.','dato EL KIPFERL ES AUSTRIACO'),
 ('FR','annoyed','Detalles.',''),
 ('BE','smug','¿Y las patatas fritas de quién son?',''),
 ('FR','nervous','…Mías.','x 1.8'),
 ('BE','screaming','¡Que me aplasta!','')]),
('IT','','ITALIA',[
 ('IT','proud','La carbonara es una receta de la antigua Roma.','x 1.4'),
 ('N','orgulloso','No hay ni una carbonara escrita antes de los años cincuenta del siglo veinte.','dato LA CARBONARA ES MODERNA'),
 ('IT','offended','¡Mi abuela dice que no!',''),
 ('N','divertido','¿Y qué dice tu abuela de echarle nata?',''),
 ('IT','innocent','Yo nunca he echado nata.','x 1.9'),
 ('N','deadpan','Ajá.','')]),
('CH','','SUIZA',[
 ('CH','calm, proud','El reloj de cuco es suizo. Todo el mundo lo sabe.','x 2.0'),
 ('DE','serious','Es de la Selva Negra. Alemania.',''),
 ('N','orgulloso','Correcto. El cuco es alemán.','dato EL CUCO ES ALEMÁN'),
 ('CH','calm, whispering','Yo soy neutral. No opino.','')]),
('DE','','ALEMANIA',[
 ('DE','serious, proud','Y mis trenes siempre llegan puntuales.','x 1.7'),
 ('N','orgulloso','En dos mil veinticuatro, más de uno de cada tres trenes de larga distancia llegó tarde.','dato 1 DE CADA 3, TARDE'),
 ('DE','ashamed','…Se me ha puesto grande hasta el sello.',''),
 ('PL','annoyed','¡Y a mí se me ha metido en la cocina!','')]),
('SE','','SUECIA',[
 ('SE','cheerful, proud','Las albóndigas son suecas. De mi abuela.','x 1.45'),
 ('TR','amused','¿Tu abuela era turca?',''),
 ('N','orgulloso','La propia Suecia lo confesó en dos mil dieciocho. La receta la trajo de Turquía el rey Carlos Doce.','dato LAS ALBÓNDIGAS SON TURCAS'),
 ('SE','sad','¿Y el armario?',''),
 ('N','amable','El armario es tuyo.',''),
 ('SE','relieved','Menos mal. Me sobraba un tornillo.','')]),
('US','','MIENTRAS TANTO…',[
 ('US','proud, loud','¡Yo inventé el coche!','x 1.95'),
 ('DE','angry','¡Ese fue Karl Benz! ¡Mil ochocientos ochenta y seis!',''),
 ('US','proud, loud','¡Yo inventé la rueda del coche!','x 2.2'),
 ('CA','apologetic','Perdón, pero me estás empujando al Polo Norte.',''),
 ('US','proud, loud','Y yo llegué a la Luna.','no'),
 ('US','confused','…¿Por qué no crezco?',''),
 ('N','deadpan','Porque esa es verdad.',''),
 ('US','disappointed','Qué rabia.','')]),
('AU','','AUSTRALIA',[
 ('AU','cheerful, nervous','Yo nunca he perdido una guerra contra unos pájaros.','x 1.35'),
 ('NZ','laughing','¡Ha crecido! ¡Ha crecido!',''),
 ('N','orgulloso','En mil novecientos treinta y dos, el ejército australiano salió con ametralladoras a echar a los emús. Ganaron los emús.','dato LA GUERRA DEL EMÚ, 1932'),
 ('AU','sad','Eran muy rápidos.','')]),
('CA','','CANADÁ',[
 ('N','energico','Le toca a Canadá. Una mentira. La que quieras.',''),
 ('CA','apologetic, struggling','Es que… no me sale.',''),
 ('N','amable','Una pequeñita.',''),
 ('CA','apologetic, struggling','No… me gusta… el hockey.','x 1.25'),
 ('CA','crying','¡Perdón! ¡Perdón! ¡Me encanta! ¡Era mentira!','x 1')]),
('GL','','GROENLANDIA',[
 ('N','misterioso','Y ahora, la mentira más antigua del mapa. Lleva puesta mil años.',''),
 ('GL','calm, cold','Me llamo Groenlandia. Tierra verde.','x 1.5'),
 ('N','orgulloso','El ochenta por ciento es hielo. El nombre se lo puso Erik el Rojo. Para que la gente quisiera ir.','dato EL PRIMER ANUNCIO FALSO'),
 ('IS','annoyed','Y a mí me pusieron Tierra de Hielo. Y soy la verde.',''),
 ('GL','smug, cold','Marketing.','')]),
('NL','','PAÍSES BAJOS',[
 ('NL','proud','El tulipán es holandés de toda la vida.','x 2.0'),
 ('TR','calm, amused','¿De toda la vida?',''),
 ('N','orgulloso','Los tulipanes vienen de Asia. A Holanda llegaron desde Turquía, en el siglo dieciséis.','dato EL TULIPÁN VINO DE TURQUÍA'),
 ('NL','scared','Bueno. Pero los molinos…',''),
 ('N','deadpan','Persia.',''),
 ('NL','desperate','¡LAS BICICLETAS!',''),
 ('N','deadpan','Alemania.','')]),
('DK','','DINAMARCA',[
 ('DK','happy, proud','El pan danés es danés. Lo pone en el nombre.','x 2.3'),
 ('AT','tired, annoyed','Otra vez yo.',''),
 ('N','orgulloso','En Dinamarca lo llaman pan de Viena. Lo hicieron famoso unos panaderos austriacos.','dato EN DANÉS ES PAN DE VIENA'),
 ('AT','tired, annoyed','El cruasán, mío. El danés, mío. ¿Alguien más quiere robarme el desayuno?',''),
 ('FR','elegant, quiet','…Yo no he dicho nada.','')]),
('JP','','JAPÓN',[
 ('JP','polite','La tempura es una receta cien por cien japonesa.','x 1.5'),
 ('PT','teasing','Vecino…',''),
 ('N','orgulloso','La llevaron los portugueses, en el siglo dieciséis.','dato LA TEMPURA LLEGÓ DE PORTUGAL'),
 ('JP','ashamed, polite','Me disculpo profundamente.','x 1'),
 ('N','amable','Japón es el único que ha pedido perdón y ha encogido.',''),
 ('CA','apologetic','¿Y yo?',''),
 ('N','amable','Y Canadá. Perdón.','')]),
('NO','','NORUEGA',[
 ('JP','polite','Al menos el sushi de salmón sí es nuestro.','x 1.4'),
 ('NO','calm','No.',''),
 ('N','orgulloso','En Japón casi nadie comía salmón crudo. Hasta que Noruega, en los años ochenta, se inventó una campaña para venderles el suyo.','dato EL SUSHI DE SALMÓN ES NORUEGO'),
 ('JP','ashamed, polite','Me disculpo otra vez.','x 1'),
 ('NO','calm, smug','De nada. Que aproveche.','')]),
('AR','','ARGENTINA',[
 ('N','energico','Argentina. Una frase. Solo una.',''),
 ('AR','proud','Yo soy muy humilde.','x 2.6'),
 ('UY','screaming','¡PARÁ, CHE, PARÁ!',''),
 ('CL','squashed','No… respiro… po…',''),
 ('AR','innocent','¿Qué? ¿Qué dije?','')]),
('BR','','BRASIL',[
 ('BR','happy, proud','¡Y el fútbol lo inventé yo!','x 1.35'),
 ('GB','offended, elegant','Disculpa. ¿Cómo has dicho?',''),
 ('N','orgulloso','Las reglas se escribieron en Londres, en mil ochocientos sesenta y tres.','dato LONDRES, 1863'),
 ('BR','teasing','Bueno. Tú lo inventaste. Yo aprendí a jugarlo.','no'),
 ('GB','offended, elegant','…No ha crecido.',''),
 ('BR','laughing','No.','')]),
('RU','','RUSIA',[
 ('RU','deep, serious','En Rusia no hace frío.','x 1.35'),
 ('N','orgulloso','En Oimiakón, un pueblo donde vive gente, se han medido casi sesenta y ocho grados bajo cero.','dato 67,7 BAJO CERO'),
 ('RU','deep, serious','Fresquito.','x 1.5'),
 ('KZ','crushed, calm','Dile que es verdad. Que hace frío. Por favor.','')]),
('IN','','INDIA',[
 ('IN','proud','Yo inventé el ajedrez.','no'),
 ('N','orgulloso','Verdad. Nació en la India hace unos mil quinientos años.','dato EL AJEDREZ ES INDIO'),
 ('IN','proud','Y el número cero, tal como lo usáis todos.','no'),
 ('N','impresionado','Verdad también. Qué nivel.',''),
 ('IN','relaxed','Y ya estoy saliendo de casa. Llego en dos minutos.','x 1.5'),
 ('PK','laughing','¡Todavía está en la ducha!','')]),
('GB','','REINO UNIDO',[
 ('GB','elegant, proud','El té es una tradición inglesa. De siempre.','x 1.5'),
 ('CN','calm','Dos mil años tarde.',''),
 ('EG','suspicious','Pregúntale por el museo.',''),
 ('GB','nervous, elegant','Lo del museo… lo devolvemos la semana que viene.','x 3.0'),
 ('IE','screaming','¡NOOO!',''),
 ('N','deadpan','Es la mentira más grande de la historia de Europa.',''),
 ('GR','sad','Llevo doscientos años esperando esa semana.','')]),
('EG','','EGIPTO',[
 ('EG','proud','Las pirámides las hice yo solito. En un fin de semana.','x 1.7'),
 ('N','orgulloso','Unos veinte años. Miles de obreros. Y no eran esclavos: les pagaban con pan y con cerveza.','dato PAGADOS EN CERVEZA'),
 ('EG','sincere','La cerveza es verdad.','no'),
 ('DE','happy','¿Has dicho cerveza?','')]),
('PE','CL','EL PISCO',[
 ('PE','proud','El pisco es peruano.',''),
 ('CL','proud','El pisco es chileno, po.',''),
 ('PE','angry','¡Peruano!',''),
 ('CL','angry','¡Chileno!',''),
 ('BO','curious','¿Y quién ha crecido?',''),
 ('N','nervous','Yo… aquí no me meto.',''),
 ('BO','amused','El narrador tiene miedo.','')]),
('MX','','MÉXICO',[
 ('MX','innocent','No pica.','x 1.5'),
 ('US','crying, coughing','¡Agua! ¡Agua!',''),
 ('MX','innocent','Es para niños.','x 1.9'),
 ('N','divertido','Dos frases. Y las dices todos los días.',''),
 ('MX','innocent','Ahorita voy.','x 2.4'),
 ('N','deadpan','Tres.','')]),
('PA','EC','EL SOMBRERO',[
 ('PA','proud','El sombrero Panamá es de Panamá. Más claro, imposible.','x 2.6'),
 ('EC','annoyed','Es mío. De toda la vida.',''),
 ('N','orgulloso','Se teje a mano en Ecuador. Se hizo famoso porque lo usaban los que construían el canal de Panamá.','dato EL SOMBRERO ES DE ECUADOR'),
 ('PA','embarrassed','Pero me queda bien, ¿eh?',''),
 ('EC','resigned','Te queda bien.','')]),
('ES','','ESPAÑA',[
 ('ES','relaxed','Yo la siesta la duermo todos los días.','x 1.6'),
 ('N','orgulloso','Más de la mitad de los españoles no duerme la siesta nunca.','dato MÁS DE LA MITAD, NUNCA'),
 ('PT','laughing','¡Lo sabía!',''),
 ('ES','relaxed, innocent','Llego en cinco minutos.','x 2.5'),
 ('PT','crushed','Ay. Ay. Ay.','')]),
('VA','','EL VATICANO',[
 ('N','energico','El Vaticano. El más pequeño. Con una sola mentira podría doblar su tamaño.',''),
 ('VA','gentle','Hijo mío. Yo no miento.','no'),
 ('N','amable','No ha crecido. Es verdad.',''),
 ('VA','gentle, happy','Bueno. Una vez dije que me gustaba la pizza con piña.',''),
 ('IT','horrified','¡AAAH!','')]),
('US','','EL PROBLEMA',[
 ('N','misterioso','Y mientras todos miraban al Vaticano… alguien no había parado de hablar.',''),
 ('US','loud, unstoppable','¡Inventé el queso! ¡Inventé el lunes! ¡Inventé a los franceses!','x 2.9'),
 ('FR','outraged','¿Cómo?',''),
 ('US','loud, unstoppable','¡En mil ochocientos doce invadí la Atlántida!','x 3.5'),
 ('US','loud, unstoppable','¡Luché yo solo contra los marcianos! ¡Y gané!','x 4.2'),
 ('N','orgulloso','En mil novecientos treinta y ocho, la radio contó una invasión marciana. Era un cuento. Y hubo gente que se lo creyó.','dato LA GUERRA DE LOS MUNDOS, 1938'),
 ('US','loud, unstoppable','¡Y nunca he perdido una guerra!','x 5.0'),
 ('VN','calm','Hola.',''),
 ('US','small voice','…','')]),
('*','','NO CABE NADIE',[
 ('N','serio','Ya no quedaba mapa. Solo quedaba Estados Unidos.',''),
 ('GB','elegant, squashed','Creo que estoy debajo de Texas.',''),
 ('BR','squashed','Yo tengo un Alaska en la cara.',''),
 ('N','misterioso','Y solo había una forma de encogerlo. Decir la verdad.',''),
 ('US','struggling','La pizza… es italiana.','x 4.2'),
 ('IT','crying, moved','¡Gracias!',''),
 ('US','struggling','El coche… es alemán.','x 3.4'),
 ('US','struggling','Y los franceses… se inventaron solos.','x 2.6'),
 ('FR','elegant','Por supuesto.',''),
 ('US','struggling, crying','Y a veces… hablo un poquito alto.','x 1.6'),
 ('MX','amazed','¡Lo está haciendo! ¡Lo está logrando!',''),
 ('US','sincere, moved','Y lo siento. De verdad.','x 1')]),
('*2','','LA PROMESA',[
 ('N','orgulloso','Y el mundo volvió a caber en el mapa. Todos se abrazaron. Todos respiraron.',''),
 ('CA','happy, moved','Qué bonito. Perdón. Es que me emociono.',''),
 ('US','sincere, solemn','Os lo prometo. No voy a volver a mentir nunca más.','x 2.6'),
 ('*','','',''),
 ('MX','resigned','No, bueno.','')]),
]
for _,_,_,ls in R: ls[:]=[l for l in ls if l[0]!='*']

V=dict(N='1bd666ea8ada44c789e0fec21cf78f33',US='fa4c9eb3dccc4806b382b40d61c6b10a',IT='59ac2b0ad66641b5ab4666d3ed89e5d4',MX='ea8b39db5e1c4be38f4f015eaf748b8e',CN='fdc29e5149ea49c7b21c2556c5f05ce2',FR='525318fedcca4948acb906f2f3a9af0d',AT='c1e7cc926aa5469aa966c353094d4b0b',BE='9de2386821234365afe250a45f0eba4e',CH='9de2386821234365afe250a45f0eba4e',DE='164f91694aef42509dc9ba1b7f8e2c7e',PL='7b7c88bf825a4ab3bca27d55c26ddf16',CA='d16c5ee7505e4403b1f56b3d4d6aadc3',AU='460823aa8860463abbcfce6411f9e59b',NZ='46e0918a02394873b5ca889b27b3fa66',GL='274434b3256f4e4cb35f8fc9fd54c1b8',IS='7b7c88bf825a4ab3bca27d55c26ddf16',NL='69fc4effef064b4495d584e632e92fa6',TR='07b797864a1b497b9f5dfed6fbc5fc18',JP='cbe9a9a0dde34b279a9e1b5da6e766b5',PT='cdc1a2dc59e24a58a8b9997a5f72081f',AR='eb0d6a8031af48e6b419def7f9ac5662',UY='86c0c042702843dbad916e916caac9ad',CL='d85aae3c4f4d4c70860997c27554f533',RU='b871e425b6c0442baa5cf73f6c336bbe',KZ='c1e7cc926aa5469aa966c353094d4b0b',GB='8d8aec63a56c460cb7def795bdf754fa',EG='b26519ebdcd14bec967c020c5aabc927',IE='46e0918a02394873b5ca889b27b3fa66',GR='c2733ece161747cc97af3c90e3c84673',ES='b8623413606443d5b15cdb4c35ad3c9a',VA='89f9b766ac6a4332ad26bb4e8be45d27',VN='a41b08afbcc347bb910015cd70758283',BR='2607a41f6f0c4a8bb12cae5f84e1fc64',SE='460823aa8860463abbcfce6411f9e59b',DK='502e143036d64df082b70b626058d9ed',NO='274434b3256f4e4cb35f8fc9fd54c1b8',IN='cefd91a07b99468f9148e2580990082d',PK='28dcd01c14684153842b6d0b4713af80',PE='ec0718028a2445fb9be8e8bfb56a0150',BO='ec0718028a2445fb9be8e8bfb56a0150',PA='de3042eb048a4d37baf2e61d10183e23',EC='86c0c042702843dbad916e916caac9ad')
AC=dict(US='American English',IT='Italian',MX='Mexican',CN='Chinese',FR='French',AT='Austrian',BE='Belgian French',CH='Swiss',DE='German',PL='Polish',CA='Canadian English',AU='Australian English',NZ='New Zealand English',GL='Greenlandic',IS='Icelandic',NL='Dutch',TR='Turkish',JP='Japanese',PT='Portuguese',AR='Argentine',UY='Uruguayan',CL='Chilean',RU='Russian',KZ='Kazakh',GB='British',EG='Egyptian',IE='Irish',GR='Greek',ES='Castilian Spanish',VA='Italian, gentle old man',VN='Vietnamese',BR='Brazilian',SE='Swedish',DK='Danish',NO='Norwegian',IN='Indian',PK='Pakistani',PE='Peruvian',BO='Bolivian',PA='Panamanian',EC='Ecuadorian')
MAS=[ # (antes de, escena)
('CANADÁ',('NZ','AU','NUEVA ZELANDA',[
 ('NZ','cheerful, proud','En mi país hay más personas que ovejas.','x 1.6'),
 ('AU','laughing','¡Sí, claro!',''),
 ('N','orgulloso','Más de cuatro ovejas por cada persona. Si votaran, ganarían ellas.','dato 4 OVEJAS POR PERSONA'),
 ('NZ','nervous, whispering','No se lo digas a las ovejas.','')])),
('PAÍSES BAJOS',('FI','','FINLANDIA',[
 ('FI','calm, monotone','En Finlandia casi nadie tiene sauna.','x 1.4'),
 ('SE','laughing','¡Pero si huele a eucalipto desde aquí!',''),
 ('N','orgulloso','Unos tres millones de saunas. Para cinco millones y medio de personas.','dato 3 MILLONES DE SAUNAS'),
 ('FI','calm, monotone','Cierra la puerta. Se va el calor.','')])),
('BRASIL',('IT','ET','EL CAFÉ',[
 ('IT','passionate, proud','¡El café es italiano! ¡Punto!','x 1.8'),
 ('ET','calm, warm','El café nació en mi casa.','no'),
 ('N','orgulloso','Verdad. El café salió de Etiopía.','dato EL CAFÉ ES DE ETIOPÍA'),
 ('IT','desperate','¡Pero yo lo pido mejor!',''),
 ('ET','amused','Eso te lo compro.','')])),
('REINO UNIDO',('GR','TR','EL YOGUR',[
 ('GR','proud','El yogur es griego. Lo pone en todos los supermercados.','x 2.0'),
 ('TR','amused','Yogur es una palabra turca.','no'),
 ('GR','annoyed','¿Y la ensalada griega?',''),
 ('TR','amused','Esa es tuya.',''),
 ('GR','relieved','Gracias. Ya me estaba asustando.','')])),
('MÉXICO',('PH','ID','FILIPINAS',[
 ('PH','cheerful','Yo soy un país sencillo. Tengo siete islas.','x 1.7'),
 ('N','orgulloso','Siete mil seiscientas cuarenta y una.','dato 7.641 ISLAS'),
 ('PH','cheerful','Ah. Pues me faltaba contar un poquito.',''),
 ('ID','smug','Aficionado.','')])),
('ESPAÑA',('CO','','COLOMBIA',[
 ('CO','serious','A mí no me gusta bailar.','x 2.2'),
 ('VE','laughing','¡Se te están moviendo los pies!',''),
 ('CO','serious, struggling','Es un tic.','x 2.8'),
 ('N','divertido','Dos mentiras. Y las dos con ritmo.','')])),
]
V.update(ET='c8a6088d637e45819724d64ce1295869',FI='274434b3256f4e4cb35f8fc9fd54c1b8',PH='f983ef416c87413f986e1a5a000c385e',ID='a41b08afbcc347bb910015cd70758283',CO='de3042eb048a4d37baf2e61d10183e23',VE='ec0718028a2445fb9be8e8bfb56a0150'); AC.update(ET='Ethiopian',FI='Finnish',PH='Filipino',ID='Indonesian',CO='Colombian',VE='Venezuelan')
ESC=[]
for k,(c,c2,h,ls) in enumerate(R):
    for m,(an,z) in enumerate(MAS):
        if an==h: ESC.append((z[0],z[1],z[2],[(f'm{m}_{j}',)+l for j,l in enumerate(z[3])]))
    ESC.append((c,c2,h,[(f'l{k:02d}_{j}',)+l for j,l in enumerate(ls)]))
if __name__=='__main__':
    import json
    L2=[(f'm{m}_{j}',)+l for m,(an,z) in enumerate(MAS) for j,l in enumerate(z[3])]; O={}
    for f,q in(('ment_x',[l for l in L2 if l[1]=='N']),('ment_y',[l for l in L2 if l[1]!='N'])):
        K=list(dict.fromkeys(V[l[1]] for l in q)); print(' [long pause]\n'.join(l[3] if f=='ment_x' else f"<|speaker:{K.index(V[l[1]])}|>[{l[2]}, {AC[l[1]]} accent] {l[3]}" for l in q)); print(json.dumps(K)); O[f]=[(l[0],l[1],l[3]) for l in q]
    p='/home/claude/his/py/tomas.json'; A=json.load(open(p)); A.update(O); json.dump(A,open(p,'w'),ensure_ascii=False)
