# ¿Y SI CADA PAÍS PUDIERA ROBAR UNA COSA A OTRO? (El Mapa Curioso)
# acción: 'roba ICONO DE A' (al acabar la frase el objeto vuela de DE a A) · 'dato TEXTO' · 'cam lon lat al' · 'todos icono,icono A' (de todos a A) · 'suelta A' (todo vuelve)
R=[
('MX','AR','',[
 ('N','misterioso','Son las tres de la mañana. Y alguien acaba de entrar en México.',''),
 ('AR','whispering, sneaky','Despacito… despacito…','roba taco MX AR'),
 ('MX','waking up, confused','¿Y mis tacos?',''),
 ('AR','mouth full, innocent','¿Qué tacos, che?',''),
 ('MX','furious','¡TÚ!',''),
 ('N','energico','Porque hoy cada país del mundo puede robarle una cosa a otro. Una sola. Y nadie puede protestar.','titulo')]),
('AR','UY','EL MATE',[
 ('AR','proud, happy','A la carne le puse chimichurri. Quedó espectacular.',''),
 ('N','divertido','Argentina estaba tan contenta que no miró a su espalda.','roba mate AR UY'),
 ('AR','panicking','¿Y mi mate? ¿QUIÉN TIENE MI MATE?',''),
 ('UY','calm, slurping','Ta. Es nuestro.',''),
 ('N','orgulloso','Uruguay es el país que más mate bebe por persona. Unos diez kilos de yerba al año cada uno.','dato 10 KILOS DE YERBA AL AÑO'),
 ('AR','begging','Un sorbito. Uno. Por favor.',''),
 ('UY','calm','No.','')]),
('MX','US','TEXAS',[
 ('N','energico','México seguía enfadado. Y ahora le tocaba a él.',''),
 ('MX','calm, dangerous','Yo solo vengo a recoger una cosa que me dejé.','roba cowboy-hat-face US MX'),
 ('US','shocked','¿Eso era Texas?',''),
 ('N','orgulloso','Texas fue parte de México hasta mil ochocientos treinta y seis.','dato TEXAS FUE MEXICANA'),
 ('US','crying','¡Ahí tenía la barbacoa!',''),
 ('MX','happy','Ya. Por eso.','')]),
('FR','US','EL QUESO',[
 ('N','energico','Estados Unidos necesitaba consuelo. Y se fue a París.','roba cheese-wedge FR US'),
 ('FR','horrified','¡Mis quesos! ¡Tenía más de mil!',''),
 ('US','happy','Tranquilo. Los he mejorado.',''),
 ('FR','scared','¿Qué has hecho?',''),
 ('US','proud','Ahora salen de un espray.',''),
 ('FR','fainting','…','cae'),
 ('N','deadpan','Francia necesitó cuarenta minutos y tres croissants para levantarse.','')]),
('FR','IT','LA GIOCONDA',[
 ('N','misterioso','Y cuando se levantó, le faltaba otra cosa.','roba framed-picture FR IT'),
 ('FR','screaming','¡La Gioconda!',''),
 ('IT','whistling, innocent','Yo pasaba por aquí.',''),
 ('N','orgulloso','No es la primera vez. En mil novecientos once, un italiano la sacó del Louvre escondida debajo de la ropa. Tardaron dos años en encontrarla.','dato ROBADA EN 1911'),
 ('IT','proud','La pintó mi primo Leonardo.',''),
 ('FR','furious','¡La PAGAMOS!','')]),
('GB','EG','REINO UNIDO',[
 ('N','sorprendido','Reino Unido fue el único que no robó nada.',''),
 ('GB','elegant, offended','Yo no hago esas cosas.',''),
 ('EG','suspicious','¿Desde cuándo?',''),
 ('GB','elegant, quiet','…Es que ya no me cabe nada más.',''),
 ('N','orgulloso','El Museo Británico tiene unos ocho millones de objetos. Solo enseña más o menos el uno por ciento.','dato 8 MILLONES DE OBJETOS'),
 ('EG','determined','Pues te voy a hacer sitio.','roba amphora GB EG'),
 ('GB','elegant, worried','¡La piedra de Rosetta no!',''),
 ('GR','happy','¿Hay cola? ¡Me pongo!','')]),
('NO','BR','EL SOL',[
 ('N','energico','Noruega solo quería una cosa. Pero la quería mucho.','roba sun BR NO'),
 ('NO','happy, monotone','Calor. Qué raro.',''),
 ('BR','shivering','¿Quién ha apagado Río de Janeiro?',''),
 ('N','orgulloso','Hay un pueblo noruego, Rjukan, que en invierno se quedaba sin sol. Así que puso espejos gigantes en la montaña.','dato ESPEJOS PARA ROBAR SOL'),
 ('NO','monotone, sunburned','Creo que me estoy friendo.',''),
 ('BR','shivering','Carnaval con abrigo. Esto no puede ser.','')]),
('CH','NL','UNA MONTAÑA',[
 ('N','energico','Países Bajos fue a lo grande.','roba snow-capped-mountain CH NL'),
 ('CH','shocked','¡El Matterhorn! ¡Me ha robado el Matterhorn!',''),
 ('NL','out of breath, happy','¡Por fin! ¡Una cuesta!',''),
 ('N','orgulloso','El punto más alto de los Países Bajos en Europa mide trescientos veintidós metros.','dato 322 METROS'),
 ('NL','exhausted','…Las bicis no suben.',''),
 ('CH','calm','Lleva piolet.','')]),
('JP','','JAPÓN',[
 ('N','amable','Y llegó el turno de Japón.',''),
 ('JP','polite, worried','Disculpen. Me he encontrado una cartera. ¿Es de alguien?',''),
 ('N','divertido','Japón. Que hoy toca robar.',''),
 ('JP','polite','Sí, sí. La he llevado a la policía.',''),
 ('N','orgulloso','Cada año, en Tokio, la gente entrega más de cuatro millones de objetos perdidos.','dato 4 MILLONES DE OBJETOS'),
 ('JP','polite, ashamed','He cogido un paraguas. Dejé una nota.','')]),
('AU','AE','ARENA',[
 ('N','sorprendido','Emiratos Árabes robó la cosa más rara de todas. Arena.','roba beach-with-umbrella AU AE'),
 ('AU','confused','Pero si tú vives en un desierto.',''),
 ('AE','elegant, calm','La mía no sirve.',''),
 ('N','orgulloso','Es verdad. La arena del desierto es demasiado redonda para hacer cemento. En Dubái la han llegado a traer de Australia.','dato ARENA DE IMPORTACIÓN'),
 ('AU','laughing','Colega. Mira dentro. Que iba con serpiente.',''),
 ('AE','screaming','¡AAAH!','')]),
('NZ','AU','EL POSTRE',[
 ('N','energico','Nueva Zelanda fue directa a la nevera de Australia.','roba shortcake AU NZ'),
 ('AU','outraged','¡Mi pavlova!',''),
 ('NZ','cheerful','MI pavlova.',''),
 ('AU','outraged','¡Mía!',''),
 ('N','divertido','Llevan casi cien años discutiendo quién inventó este postre. La bailarina a la que se lo dedicaron era rusa.','dato CASI 100 AÑOS PELEANDO'),
 ('RU','deep, calm','Entonces es mía.','')]),
('PE','','PERÚ',[
 ('N','misterioso','Hasta aquí, todo eran bromas. Entonces se levantó Perú.',''),
 ('PE','calm, serious','Yo no voy a robar. Yo voy a recoger lo mío.','todos potato PE'),
 ('BE','screaming','¡MIS PATATAS FRITAS!',''),
 ('ES','screaming','¡MI TORTILLA!',''),
 ('DE','devastated','Mi ensalada de… nada.',''),
 ('N','orgulloso','La patata nació en los Andes. En Perú hay más de tres mil tipos.','dato 3.000 TIPOS DE PATATA'),
 ('PE','smug','De nada por los últimos quinientos años.','')]),
('MX','','MÉXICO OTRA VEZ',[
 ('MX','interested','Ah. ¿Eso se vale?',''),
 ('N','nervous','México, no.',''),
 ('MX','happy','El tomate. Y el chocolate. Gracias.','todos tomato,chocolate-bar MX'),
 ('IT','whispering, horrified','La pizza… es blanca.',''),
 ('CH','devastated','Me he quedado sin personalidad.',''),
 ('N','orgulloso','Tomate viene de tomatl. Y el chocolate ya se bebía en México hace miles de años.','dato TOMATL Y XOCOLATL'),
 ('IT','crying','¡Mamma mia! ¡Ahora solo soy pan!','')]),
('CN','','CHINA',[
 ('CN','calm','Interesante. Entonces yo también recojo.',''),
 ('N','nervous','Ay, no.',''),
 ('CN','calm','El papel. La brújula. Y la pólvora.','todos scroll,compass,firecracker CN'),
 ('ES','scared','¿Papel? ¿Todo el papel?',''),
 ('FR','from the bathroom, desperate','¿Alguien me puede ayudar?',''),
 ('PT','scared','¿Dónde está el norte?',''),
 ('N','orgulloso','Las tres cosas se inventaron en China.','dato INVENTOS CHINOS'),
 ('US','sad','Me he quedado sin cuatro de julio.','')]),
('IN','US','INDIA',[
 ('N','misterioso','Y cuando parecía que ya no podía ir peor…',''),
 ('IN','calm, smiling','Yo solo quiero un número.',''),
 ('N','nervous','¿Cuál?',''),
 ('IN','calm, smiling','El cero.','todos hollow-red-circle IN'),
 ('US','confused','Yo tenía un millón de dólares.',''),
 ('N','deadpan','Ahora tienes uno.',''),
 ('US','screaming','¡NOOO!',''),
 ('N','orgulloso','El cero, tal como lo usamos hoy, viene de la India.','dato EL CERO VIENE DE LA INDIA'),
 ('FI','monotone','En Finlandia ya no estamos a veinte bajo cero. Estamos a dos.','')]),
('*','','EL CAOS',[
 ('N','serio','Sin patatas. Sin tomate. Sin papel. Sin sol en Brasil. Y sin ceros.','cam 0 20 2.3'),
 ('ES','sad','Yo quiero mi tortilla.','cam -4 41 .50'),
 ('BR','shivering','Yo quiero mi sol.','cam -52 -11 1.1'),
 ('AR','begging','¡Un matecito! ¡Aunque sea frío!','cam -63 -36 1.0'),
 ('FR','from far, desperate','¡Sigo en el baño!','cam 2 47 .50'),
 ('MX','thoughtful','Oigan… ¿y si lo devolvemos todo?','cam -102 25 .85'),
 ('GB','elegant, nervous','¿Todo, todo?','cam -2.6 54 .50'),
 ('EG','firm','TODO.','cam 29 27 .60')]),
('CH','','EL BANCO',[
 ('N','sorprendido','Pero al abrir las bolsas… estaban vacías.','cam 10 30 1.9'),
 ('IT','scared','¿Dónde está todo?','cam 9 44 .55'),
 ('CH','calm, proud','Seguro. Limpio. Y ordenado por colores.','cam 8 46.5 .42'),
 ('US','angry','¡Tú lo tenías todo!',''),
 ('CH','calm','Me robasteis una montaña. Y yo lo guardé en un banco. Es lo que hago.',''),
 ('N','amable','¿Y lo devuelves?',''),
 ('CH','calm','Por supuesto. Menos la comisión.','')]),
('*2','','TODO VUELVE',[
 ('N','energico','Y todo volvió a su casa.','suelta CH'),
 ('MX','suspicious','Este taco está mordido.','cam -102 25 .85'),
 ('AR','innocent','Vino así.','cam -63 -36 1.0'),
 ('BR','happy','¡Ha vuelto el sol!','cam -52 -11 1.1'),
 ('ES','emotional','Tortillita mía.','cam -4 41 .50'),
 ('FR','relieved','¡Papel! ¡Por fin!','cam 2 47 .50'),
 ('N','orgulloso','Y así terminó el día en que los países se lo robaron todo. Todo estaba en su sitio. No faltaba abso…','cam 40 10 2.2')]),
('NZ','','',[
 ('NV','happy','Hola. Soy Nueva Zelanda. A partir de ahora, narro yo.','cam 172 -41 .62')]),
]
MAS=[ # (antes de la escena con título, escena)
('UNA MONTAÑA',('ES','DE','LA TUMBONA',[
 ('N','energico','Alemania robó una tumbona en España. A las seis de la mañana.','roba beach-with-umbrella ES DE'),
 ('ES','sleepy, confused','¿Y mi sitio?',''),
 ('DE','serious','Había una toalla. La toalla es la ley.',''),
 ('ES','annoyed','¡Pero si la toalla era tuya!',''),
 ('DE','serious','Correcto.','')])),
('JAPÓN',('IT','EG','LA TORRE',[
 ('N','divertido','Egipto se llevó la torre de Pisa. Con buena intención.','roba tokyo-tower IT EG'),
 ('EG','proud','Mira. Te la he puesto recta.',''),
 ('IT','horrified','¿QUE HAS HECHO QUÉ?',''),
 ('N','orgulloso','En los años noventa, los ingenieros la enderezaron cuarenta y cinco centímetros. Solo un poco. Para que no se cayera y siguiera torcida.','dato TORCIDA A PROPÓSITO'),
 ('EG','confused','¿La queréis mal hecha?',''),
 ('IT','proud','¡Con estilo!','')])),
('ARENA',('CA','US','LOS GANSOS',[
 ('N','amable','A Canadá no le robaron nada. Y se ofendió un poquito.',''),
 ('CA','apologetic, hopeful','Tengo gansos. ¿Alguien quiere robarme los gansos?','roba goose CA US'),
 ('US','screaming in pain','¡AY! ¡Quítamelo! ¡Que muerde!',''),
 ('CA','happy','No, no. Quédatelo. De verdad. Perdón.','')])),
('EL POSTRE',('TR','GR','EL BAKLAVA',[
 ('N','energico','Y Grecia le robó el baklava a Turquía.','roba pancakes TR GR'),
 ('TR','angry','¡Es mío!','roba pancakes GR TR'),
 ('GR','angry','¡Es mío!','roba pancakes TR GR'),
 ('TR','angry','¡Mío!','roba pancakes GR TR'),
 ('CY','calm, mouth full','Ya no hay.','')])),
('PERÚ',('CU','US','LOS COCHES',[
 ('N','energico','Estados Unidos le robó a Cuba sus coches antiguos.','roba automobile CU US'),
 ('CU','laughing','¡Asere, pero si esos coches eran tuyos!',''),
 ('N','orgulloso','Por Cuba siguen circulando decenas de miles de coches americanos de los años cincuenta.','dato COCHES DE LOS AÑOS 50'),
 ('US','impressed','¿Y todavía arrancan?',''),
 ('CU','proud','Con un alambre, una cuchara y mucha fe.','')])),
('EL SOL',('SE','DK','LA LLAVE',[
 ('N','energico','Dinamarca le robó a Suecia una cosa muy pequeña. La llave Allen.','roba wrench SE DK'),
 ('SE','horrified','¡No! ¡Se está cayendo todo! ¡Todas las estanterías!',''),
 ('DK','smug, calm','Por lo de los felpudos.',''),
 ('N','orgulloso','Ikea le pone nombres de sitios a sus muebles. Y muchos nombres daneses les tocaron a las alfombras y a los felpudos.','dato LOS FELPUDOS SON DANESES'),
 ('SE','desperate','¡Fue sin querer!',''),
 ('DK','smug, calm','Límpiate los pies al salir.','')])),
('EL SOL',('FI','SE','LA SAUNA',[
 ('N','divertido','Suecia, sin estanterías y con frío, le robó la sauna a Finlandia.','roba hot-springs FI SE'),
 ('FI','monotone, serious','Devuélvela.',''),
 ('SE','relaxed','¿O qué?',''),
 ('FI','monotone, serious','O salgo así como estoy.',''),
 ('SE','scared','¡Toma, toma, toma!','roba hot-springs SE FI')])),
('JAPÓN',('VA','IT','EL VATICANO',[
 ('N','amable','El Vaticano fue el único que se negó. Por principios.',''),
 ('VA','gentle','No robarás. Lo pone en la lista.',''),
 ('N','amable','Qué ejemplo.',''),
 ('IT','suspicious','Falta un trozo de mi pizza.','roba pizza IT VA'),
 ('VA','mouth full, gentle','El Señor sabrá perdonar. Es de cuatro quesos.','')])),
('PERÚ',('PK','IN','EL CRÍQUET',[
 ('N','energico','Pakistán le robó a India el bate de críquet.','roba cricket-game IN PK'),
 ('IN','furious','¡Hoy hay partido!',''),
 ('PK','smug','Ya. Por eso.',''),
 ('N','orgulloso','Un India contra Pakistán lo llegan a ver cientos de millones de personas a la vez.','dato CIENTOS DE MILLONES'),
 ('IN','calm, smug','Quédatelo. Yo tengo la pelota.',''),
 ('PK','frustrated','…Vaya.','')])),
('EL SOL',('GB','BR','EL FÚTBOL',[
 ('N','energico','Brasil le robó a Inglaterra lo que más quería. El fútbol.','roba soccer-ball GB BR'),
 ('GB','outraged','¡Lo inventamos nosotros!',''),
 ('BR','playful, proud','Y nosotros aprendimos a jugarlo.',''),
 ('N','orgulloso','Las reglas del fútbol se escribieron en Londres, en mil ochocientos sesenta y tres.','dato LONDRES, 1863'),
 ('GB','pleading','Déjamelo los domingos.',''),
 ('BR','laughing','El domingo es cuando jugamos.','')])),
('UNA MONTAÑA',('CO','IT','EL CAFÉ',[
 ('N','energico','Italia necesitaba café. Y se fue a la fuente.','roba hot-beverage CO IT'),
 ('CO','sleepy, alarmed','Parce, sin café yo no arranco.',''),
 ('IT','proud, offended','Toma. Te lo devuelvo. En taza.',''),
 ('CO','confused','¿Y el resto?',''),
 ('IT','proud','Eso es todo.',''),
 ('N','orgulloso','Un espreso italiano son unos treinta mililitros.','dato 30 MILILITROS'),
 ('CO','deadpan','Hermano. Eso es una muestra.','')])),
('PERÚ',('FI','IS','UN BOSQUE',[
 ('N','misterioso','Islandia le robó a Finlandia un bosque. Entero.','roba evergreen-tree FI IS'),
 ('FI','calm, deadpan','Me falta un bosque.',''),
 ('IS','happy','¡Es que en mi casa no había!',''),
 ('N','orgulloso','En Islandia casi no hay árboles. Hasta tienen un chiste. ¿Qué haces si te pierdes en un bosque islandés?','dato CASI SIN BOSQUES'),
 ('IS','laughing','Te pones de pie.',''),
 ('FI','calm, deadpan','Quédatelo. Tengo más.','')])),
('MÉXICO OTRA VEZ',('AT','AU','EL CANGURO',[
 ('N', 'misterioso', 'Austria lleva toda la vida oyendo la misma pregunta.', ''),
 ('AT', 'annoyed', '¿Y dónde están los canguros? ¿Dónde están los canguros?', ''),
 ('AT', 'screaming', '¡Que yo no soy Australia!', ''),
 ('N', 'misterioso', 'Así que esta noche ha viajado hasta Australia. Y se ha traído uno.', 'roba kangaroo AU AT'),
 ('AT', 'proud', 'Pues hala. Ahora sí. Ahí está el canguro.', ''),
 ('N', 'orgulloso', 'En Austria se venden camisetas que ponen: aquí no hay canguros.', 'dato «AQUÍ NO HAY CANGUROS»'),
 ('AU', 'confused', 'Oye. Aquí falta uno.', ''),
 ('AU', 'laughing', '¿Te ha dicho alguien que dan puñetazos?', ''),
 ('N', 'divertido', 'El canguro ha tardado cuatro minutos en ganar la pelea.', ''),
 ('AT', 'frozen', 'Ya me he enterado.', '')])),
]
V=dict(AT='c1e7cc926aa5469aa966c353094d4b0b',CO='de3042eb048a4d37baf2e61d10183e23',IS='69fc4effef064b4495d584e632e92fa6',N='1bd666ea8ada44c789e0fec21cf78f33',NV='1bd666ea8ada44c789e0fec21cf78f33',US='fa4c9eb3dccc4806b382b40d61c6b10a',IT='59ac2b0ad66641b5ab4666d3ed89e5d4',MX='ea8b39db5e1c4be38f4f015eaf748b8e',CN='fdc29e5149ea49c7b21c2556c5f05ce2',FR='525318fedcca4948acb906f2f3a9af0d',BE='9de2386821234365afe250a45f0eba4e',CH='9de2386821234365afe250a45f0eba4e',DE='164f91694aef42509dc9ba1b7f8e2c7e',CA='d16c5ee7505e4403b1f56b3d4d6aadc3',AU='460823aa8860463abbcfce6411f9e59b',NZ='46e0918a02394873b5ca889b27b3fa66',NL='69fc4effef064b4495d584e632e92fa6',TR='07b797864a1b497b9f5dfed6fbc5fc18',JP='cbe9a9a0dde34b279a9e1b5da6e766b5',PT='cdc1a2dc59e24a58a8b9997a5f72081f',AR='eb0d6a8031af48e6b419def7f9ac5662',UY='86c0c042702843dbad916e916caac9ad',RU='b871e425b6c0442baa5cf73f6c336bbe',GB='8d8aec63a56c460cb7def795bdf754fa',EG='b26519ebdcd14bec967c020c5aabc927',GR='c2733ece161747cc97af3c90e3c84673',ES='b8623413606443d5b15cdb4c35ad3c9a',BR='2607a41f6f0c4a8bb12cae5f84e1fc64',NO='274434b3256f4e4cb35f8fc9fd54c1b8',FI='274434b3256f4e4cb35f8fc9fd54c1b8',IN='cefd91a07b99468f9148e2580990082d',PE='ec0718028a2445fb9be8e8bfb56a0150',AE='a4cc454c1da84ccd8d809626ce87df77',CU='de3042eb048a4d37baf2e61d10183e23',CY='c1e7cc926aa5469aa966c353094d4b0b',SE='460823aa8860463abbcfce6411f9e59b',DK='502e143036d64df082b70b626058d9ed',VA='89f9b766ac6a4332ad26bb4e8be45d27',PK='28dcd01c14684153842b6d0b4713af80')
AC=dict(AT='Austrian',IS='Icelandic',CO='Colombian',US='American English',IT='Italian',MX='Mexican',CN='Chinese',FR='French',BE='Belgian French',CH='Swiss',DE='German',CA='Canadian English',AU='Australian English',NZ='New Zealand English',NL='Dutch',TR='Turkish',JP='Japanese',PT='Portuguese',AR='Argentine',UY='Uruguayan',RU='Russian',GB='British',EG='Egyptian',GR='Greek',ES='Castilian Spanish',BR='Brazilian',NO='Norwegian',FI='Finnish',IN='Indian',PE='Peruvian',AE='Arabic',CU='Cuban',CY='Cypriot',SE='Swedish',DK='Danish',VA='Italian, gentle old man',PK='Pakistani')
ESC=[]
for k,(c,c2,h,ls) in enumerate(R):
    for m,(an,z) in enumerate(MAS):
        if an==h: ESC.append((z[0],z[1],z[2],[(f's{m}_{j}',)+l for j,l in enumerate(z[3])]))
    ESC.append((c,c2,h,[(f't_{k:02d}_{j}',)+l for j,l in enumerate(ls)]))
L=[dict(id=l[0],c=l[1],t=l[2],tx=l[3],a=l[4]) for e in ESC for l in e[3]]
if __name__=='__main__':
    import json,hashlib
    O={}; n=[l for l in L if l['c'] in('N','NV')]; r=[l for l in L if l['c'] not in('N','NV') and l['tx']!='…']; G=[('roba_n',n)]; k=0; cur=[]; vs=set()
    for l in r:
        if len(vs|{V[l['c']]})>14 or sum(len(q['tx'])+45 for q in cur)>3400: G.append((f'roba_{"abcdefg"[k]}',cur)); k+=1; cur=[]; vs=set()
        cur.append(l); vs.add(V[l['c']])
    G.append((f'roba_{"abcdefg"[k]}',cur))
    for f,q in G:
        K=list(dict.fromkeys(V[l['c']] for l in q)); T=' [long pause]\n'.join(l['tx'] if f=='roba_n' else f"<|speaker:{K.index(V[l['c']])}|>[{l['t']}, {AC[l['c']]} accent] {l['tx']}" for l in q); open(f'/home/claude/robar/{f}.txt','w').write(T); O[f]=[(l['id'],l['c'],l['tx']) for l in q]; print(f'sha256:{hashlib.sha256(T.encode()).hexdigest()}:/home/claude/robar/{f}.txt',len(T.encode()),len(q)); print(json.dumps(K))
    p='/home/claude/his/py/tomas.json'; A=json.load(open(p)); A.update(O); json.dump(A,open(p,'w'),ensure_ascii=False); print(len(L),sum(len(l['tx'].split()) for l in L))
