from n1_base import *
ES=dict(tit=['¿Y SI','DESAPARECIERA','MAÑANA?'],pide='¿Qué país ahora?',pum='¡SPLASH!')
N='conversational, natural';H='amused, conversational';T='sighing, conversational';Q='puzzled, conversational';A='alarmed';Y='relaxed, friendly';C_='curious, conversational'
P={}
P['mx']=dict(ES,n='Mexico',nom='MÉXICO',C=[-102,23.5],bola=[-102.5,24.3],modo='hunde',trae='taco',dato2=('131 millones','de personas viven en México (2026)'),
 vec=dict(us=[-99,34.5],gt=[-90.6,14.6],bz=[-87.6,17.6],cu=[-79.3,21.9]),gritos=dict(us='WHAT?!',gt='¿QUÉ?!',bz='¿HOLA??',cu='¡OYE!'),vuelta=['¡UF!','¡MIS COCHES!','¡MENOS MAL!'],mar=[[-114,19],[-91,24.5]],
 L=[('mx','miedo',A,'Oigan... ¿por qué me estoy hundiendo?'),('na','',N,'Ciento treinta y un millones de personas, y adiós a los tacos.'),
 ('us','duda',Q,'¿Y todos mis coches nuevos, qué?',('76%','de lo que exporta México va a EE. UU.',G('automobile','fila',i2='pickup-truck'),{'mar':[-101,27.5]})),
 ('gt','triste',T,'Mi vecino de arriba se fue sin avisar.',('958 km','de frontera con Guatemala',G('avocado','cae',i2='hot-pepper',q=7,s=120),{'mar':[-92.5,17]})),
 ('bz','feliz',H,'¿Entonces la playa ahora es más grande?',('276 km','de frontera con Belice, ahora costa',G('beach-with-umbrella','flota',q=4,acc='coconut'),{'mar':[-90,19.3]})),
 ('na','',N,'Adiós a la cueva inundada más larga del mundo.',('348 km','mide Sac Actun, en Yucatán',G('diving-mask','crece',s=170),{})),
 ('na','',H,'Y la frontera norte ahora es pura playa.',('3.155 km','de frontera con Estados Unidos',G('cactus','marea',q=6,s=170),{})),
 ('mx','feliz',Y,'Tranquilos, solo fui por más salsa.'),('na','',C_,'¿Quién debería desaparecer después?')])
P['gt']=dict(ES,n='Guatemala',nom='GUATEMALA',C=[-90.3,15.7],bola=[-90.4,15.4],modo='cohete',pum='¡FUUUM!',trae='hot-beverage',dato2=('18,3 millones','de personas viven en Guatemala (2026)'),
 vec=dict(mx=[-93,17],bz=[-88.4,17.2],hn=[-87.6,14.9],sv=[-88.7,13.6]),gritos=dict(mx='¡ÓRALE!',bz='¿QUÉ?!',hn='¡CHEQUE!',sv='¿¡CÓMO!?'),vuelta=['¡UF!','¡QUÉ SUSTO!','¡YA ERA HORA!'],mar=[[-91.8,13.2],[-87.6,16.4]],
 L=[('gt','miedo',A,'Eh... creo que el volcán despertó.'),('na','',N,'Dieciocho millones de personas, por los aires.'),
 ('mx','duda',H,'Se me cayó el mapa por abajo.',('958 km','de frontera con México, ahora mar',G('ear-of-corn','marea',q=5),{'mar':[-91.6,16]})),
 ('sv','triste',T,'Una de cada nueve cosas que compro era suya.',('11%','de lo que importa El Salvador',G('shopping-cart','cae',q=5),{'mar':[-89.8,14.5]})),
 ('hn','pasota','dry, deadpan','Genial. Ahora mi vecino es un pez.',('244 km','de frontera con Honduras',G('tropical-fish','orbita',q=4,s=130),{'mar':[-89.2,15.1]})),
 ('bz','feliz',H,'¡Mírenme, casi soy una isla!',('266 km','de frontera con Belice',G('ring-buoy','flota',i2='palm-tree',q=5,acc='sunglasses',s=130),{'mar':[-89.8,16.7]})),
 ('na','',N,'Y el café guatemalteco cae del cielo.',('Café','está entre lo que más exporta',G('beans','llueve',q=14,s=140),{})),
 ('gt','feliz',Y,'Perdón, estaba soplando mi café.'),('na','',C_,'¿Quién debería salir volando después?')])
P['hn']=dict(ES,n='Honduras',nom='HONDURAS',C=[-86.6,14.8],bola=[-86.7,14.7],modo='navega',rumbo=[0.8,-0.8],trae='stuffed-flatbread',dato2=('10,2 millones','de personas viven en Honduras (2026)'),
 vec=dict(gt=[-90.3,15.2],sv=[-88.8,13.65],ni=[-85.1,12.9],bz=[-88.5,17]),gritos=dict(gt='¿ADÓNDE VA?',sv='¡ESPERA!',ni='¿QUÉ?!',bz='¡ADIÓS!'),vuelta=['¡UF!','¡MI PLAYA!','¡HOLA OTRA VEZ!'],mar=[[-84,16.7],[-88.2,12.3]],
 L=[('hn','miedo',A,'Oigan, ¿quién me soltó el ancla?'),('na','',N,'Diez millones de personas, navegando sin rumbo.'),
 ('sv','feliz','surprised, happy','¡Por fin tengo salida al Caribe!',('El único','de Centroamérica sin costa caribeña',G('beach-with-umbrella','flota',q=4,acc='tropical-drink'),{'mar':[-87.6,14.4]})),
 ('ni','triste',T,'Era mi frontera más larga, y la extraño.',('940 km','de frontera con Nicaragua',G('turtle','borde',q=5,s=140,en=0.45),{'mar':[-85.8,13.9]})),
 ('gt','duda',Q,'Mis camiones llegaron... a una playa.',('8%','de lo que compra viene de Guatemala',G('delivery-truck','pasa',s=170),{'mar':[-88.4,15]})),
 ('na','',N,'Una cuarta parte de su economía llegaba en sobres.',('25,7%','del PIB son remesas (2024)',G('envelope','globo',i2='money-with-wings',q=6,s=180),{})),
 ('na','',H,'Y todo su café se fue a bucear.',('Café','es de lo que más exporta',G('hot-beverage','iman',i2='beans',s=170),{})),
 ('hn','feliz',Y,'Ya volví. Se me olvidaban las baleadas.'),('na','',C_,'¿Quién debería zarpar después?')])
P['sv']=dict(ES,n='El Salvador',nom='EL SALVADOR',C=[-88.9,13.8],bola=[-88.95,13.75],modo='encoge',pum='¡PUF!',trae='flatbread',dato2=('6 millones','de personas viven en El Salvador (2024)'),
 vec=dict(gt=[-90.3,14.5],hn=[-87.9,14.6],ni=[-86.9,12.7]),gritos=dict(gt='¿DÓNDE?!',hn='¿QUÉ?!',ni='¡EY!'),vuelta=['¡UF!','¡AQUÍ ESTÁS!','¡JAJA!'],mar=[[-89.8,12.9],[-88,12.7]],
 L=[('sv','miedo',A,'Yo ya era pequeño... ¡no me encojan más!'),('na','',N,'Seis millones de personas, en un parpadeo.'),
 ('gt','pasota','dry, deadpan','Me dejó la frontera hecha una piscina.',('199 km','de frontera con Guatemala',G('duck','marea',q=5,acc='goggles',s=140),{'mar':[-89.6,14]})),
 ('hn','triste',T,'¿Y ahora quién me vende las camisetas?',('15%','de lo que exporta va a Honduras',G('t-shirt','cae',q=6,s=130),{'mar':[-88.4,14]})),
 ('ni','duda',Q,'Yo solo vi pasar un barquito.',('8%','de lo que exporta va a Nicaragua',G('sailboat','pasa',en=1,s=170),{'mar':[-87.8,13.2]})),
 ('na','',N,'Era el más pequeño de Centroamérica... y ahora ni con lupa.',('El más pequeño','de los países de Centroamérica',G('magnifying-glass-tilted-left','crece',s=160),{})),
 ('na','',H,'Y ojo: exportaba muchísimo papel higiénico.',('Papel higiénico','en su top 5 de exportaciones (2023)',G('roll-of-paper','llueve',q=14,s=150),{})),
 ('sv','feliz',Y,'Aquí sigo. Solo fui por una pupusa.'),('na','',C_,'¿Quién debería encogerse después?')])
if __name__=='__main__': todo(P,'es',sys.argv[1:])
