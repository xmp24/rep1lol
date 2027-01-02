// formato igual que usa2/guion.mjs (ver CONTRATO.md)
export const RAW=String.raw`
#1
=salida map:atl es:1250:230:smug
N|[urgent, excited] ¡España se acaba de arrancar de Europa!|w; *viaje:arranca; es:smug>laugh!shake; ~burst
es|[shouting, overjoyed] ¡ME MUDOOOO!|w; *viaje:cruza; es:laugh!hop; ~speed
N|Son las tres de la mañana. Y va en pijama.|w; *viaje:cruza; es:happy>smug; ~speed
N|¿Qué pasaría si España se mudara a Latinoamérica?|w; *viaje:cruza; *titulo; es:smug>wink; ~speed
=solo map:hueco pt:620:235:sleep
pt|[half asleep] España... deja de dar vueltas.|c; pt:sleep>sleepy
pt|[waking up] ¿España?|c; pt:think>shock!look
N|Portugal se ha quedado solo. Con agua por los dos lados.|w; *olasol; pt:shock>scared
pt|[realizing, thrilled] Espera... ¡Tengo DOS mares!|w; *dosmares; pt:shock>laugh!hop; ~burst
=cajita map:canarias ic:960:200:sleep
ic|[sleepy] ¿Y nosotras?|c; ic:sleep>think
N|Canarias iba en su cajita. Como en todos los mapas.|w; *cajita:tira; ic:shock!shake; ~speed
ic|[resigned] Siempre igual.|c; *cajita:dentro; ic:flat
#2
=caribe map:carib es:960:235:love cu:420:180:sleep do:1500:180:happy
N|Primera parada: el Caribe.|w; *caribe:0; es:love!hop; do:happy>think
es|[delighted] ¡Sol, playa y sitio de sobra!|c; es:love>laugh
do|[alarmed] ¡Loco, eso viene pa' ACÁ!|w; *caribe:1; do:shock!shake; cu:sleep>shock; ~speed
N|España mide ochocientos sesenta kilómetros de alto. El hueco mide setecientos.|w; *caribe:2; *medida; es:happy>scared; cu:scared
es|[straining] ¡Que cabe, que cabe!|w; *caribe:3; es:squash!shake; do:squash; cu:squash
do|[squashed] ¡Tíguere, sácame el CODO!|c; do:squash!shake
cu|[outraged] ¡Asere, se me mojó el dominó!|c; *domino; cu:angry>cry
es|[hopeful] ¿Y si meto barriga?|c; *barriga; es:think>squint!shiver
=aparca map:carib es:1200:230:squint ve:560:215:smug
ve|[shouting directions] Dale, chamo, dale, dale, dale...|w; *gorrilla; *caribe:4; ve:happy!hop; es:squint
ve|[shouting] ¡PARA!|w; *caribe:5; ve:shock!jump; es:shock!shake; ~burst
ve|[casual] Bueno. Eso ya estaba roto.|c; *chapa; ve:flat>smug
es|[embarrassed] Me busco otro sitio.|2; es:scared; es>l; ve:smug
=chile map:pacifico es:600:230:happy cl:1340:215:flat
N|Segunda parada: el Pacífico.|w; *pacifico; es:happy; cl:flat
es|[sighing, relaxed] Ahhh. Qué tranquilo.|c; es:happy>sleepy
es|[terrified] ¡¿QUÉ HA SIDO ESO?!|w; *temblor:1; es:shock!shake; cl:flat
cl|[calm, sipping] ¿Qué cosa?|c; *tecito; cl:flat
es|[screaming] ¡EL SUELO! ¡SE MUEVE EL SUELO!|w; *temblor:2; es:scared!shake; cl:flat
cl|[bored] Ah. Ese es chico, po.|c; *tecito; cl:flat>smug
cl|[casual] Si se cae la lámpara, avísame.|c; *lampara:cuelga; cl:smug
es|[screaming] ¡SE HA CAÍDO LA LÁMPARA!|w; *lampara:cae; es:shock!jump; ~burst; cl:flat
cl|[putting down the cup] Ya. Ese sí fue temblor.|c; *tecito:fin; cl:think>flat
es|[running away] ¡Adiós, adiós, adiós!|w; es:scared!hop; es>l; cl:happy; ~speed
=plata map:plata es:1260:235:happy ar:640:220:sleep
N|Y a la tercera... encaja perfecto.|w; *plata:llega; es:smug>happy; ar:sleep
N|Entre Argentina y el océano, justo delante de Uruguay.|w; *plata:clic; es:laugh!hop; ar:sleep>shock; ~burst
ar|[waking up] Pará, pará, pará. ¿Y esto?|c; ar:shock>think
es|[cheerful] ¡Vecinooo!|c; es:laugh
N|La esquina que toca Argentina... es Galicia.|w; *plata:galicia; es:happy; ar:think>laugh
ar|[delighted] ¡Ah! ¡Llegaron los gallegos!|c; *gaita; ar:laugh
es|[patient] No, no. Soy España entera.|2; es:flat; ar:happy
ar|[warm] Sí, sí. Los gallegos.|c; ar:smug
es|[losing patience] ¡Que Galicia es solo una ESQUINA!|c; es:angry!shake; *esquina
ar|[soothing] Tranquilo, gallego.|2; ar:wink; es:angry>dead
=uy1 map:plata uy:620:215:flat es:1320:230:happy
uy|[slow, calm] Bo. Me tapaste la vista.|2; *mateuy; uy:flat; es:happy>scared
es|[guilty] Perdón.|c; es:scared
uy|[after a long pause] ...Bueno. ¿Un mate?|c; *mateuy; uy:flat>happy
#3
=aduana bg:aduana_port es:960:250:happy mx:330:185:flat co:620:180:think pe:1310:180:flat cu:1600:180:flat
mx|[suspicious] ¿OTRA VEZ tú?|w; es:happy>scared; mx:flat>angry; pe:angry; ~dark
es|[raising a white flag] ¡Esta vez vengo sin barcos!|c; *bandera; es:scared>happy
pe|[stern] ¿Y pediste permiso?|c; pe:angry; *ventana
es|[tiny voice] ...¿Puedo pasar?|c; es:scared; z
pe|[stamping papers] Firme aquí. Y aquí. Y aquí. Y aquí.|w; *papeleo; pe:flat; es:shock>dead; mx:smug
mx|[official] ¿Motivo del viaje?|c; mx:flat
es|[innocent] Turismo.|c; es:happy
mx|[dry] Eso dijiste la última vez.|c; mx:smug; ~dark
co|[polite] ¿Y trae algo de oro, parce?|2; co:think; es:think
es|[confused] No. ¿Por qué?|c; es:think
co|[sweetly] No, por nada. Como se llevó bastante...|c; co:smug; *oro
pe|[handing over a bill] Y debe el estacionamiento. Quinientos años.|w; *recibo; pe:smug; es:shock; cu:laugh; mx:laugh
es|[sweating] ¿Aceptáis... jamón?|c; *jamon; es:scared>happy
mx|[sniffing, long pause] ...Pásale.|w; *jamon:huele; mx:think>love; pe:love; co:love; cu:love; es:laugh!hop; *confeti
#4
=bus bg:calle_latina es:640:230:happy ar:1330:215:happy
es|[relieved] ¡Qué gusto! ¡Aquí todos hablamos el mismo idioma!|w; es:love; ar:happy
N|No.|w; es:love>flat; ar:smug; z
es|[cheerful] Bueno, voy a coger el autobús.|2; *parada; es:happy; ar:happy>shock
ar|[horrified] ¿Vas a QUÉ?|c; ar:shock!shake; ~burst
mx|[covering ears] ¡Güey! ¡Que hay niños!|w; *asoma:mx; ar:scared; es:think
es|[confused] ¡Pero si lo cojo todos los días!|c; es:think>happy; *parada
ar|[faint] ¿TODOS LOS DÍAS?|c; ar:shock>dead!faint
ar|[whispering] Acá se dice «tomar».|2; ar:squint; es:think
es|[puzzled] ¿Me tomo el autobús? ¿Con hielo?|c; *busvaso; es:think>happy
=guagua bg:calle_latina es:960:225:happy cu:420:205:happy cl:1500:205:happy
cu|[helpful] Olvida eso. Coge la guagua, chico.|w; cu:happy!hop; es:happy; cl:happy>shock; *idea:bus
cl|[horrified] ¡¿LA GUAGUA?!|c; cl:shock!shake; ~burst
es|[lost] ¿Qué es una guagua?|c; es:think!look
cu|[obvious] ¡Un autobús!|c; *idea:bus; cu:happy
cl|[obvious] ¡Un BEBÉ!|c; *idea:bebe; cl:angry
cu|[proud] La mía pasa a las ocho. Llena de gente.|w; *guagua:1; cu:smug; cl:shock; es:scared
cu|[cheerful] ¡Y la gente va COLGANDO!|w; *guagua:2; cu:laugh!hop; cl:scared!shake; es:shock
cl|[screaming] ¡CUIDEN A ESA GUAGUA, PO!|w; *guagua:3; cl:cry!shake; cu:think; es:dead; ~burst
=torta bg:fonda_mexicana es:600:225:love mx:1330:215:happy
es|[birthday voice, happy] ¡Es mi cumpleaños! ¡Quiero una tarta!|2; es:love; mx:happy; *idea:tarta
mx|[helpful] ¿Una torta? ¡Órale!|c; mx:happy>wink
es|[slowly] Esto es un bocadillo.|w; *torta:sale; es:happy>flat; mx:smug
mx|[proud] De jamón.|c; *torta:mia; mx:smug
es|[small voice] ¿Y la vela?|c; es:sad
mx|[cheerful] ¡Sopla, güey!|w; *torta:vela; mx:laugh!hop; es:flat>happy
ar|[popping in] ¡Torta es la dulce, animal!|w; *asoma:ar; es:shock; mx:angry; *torta:vela
es|[nervous] En mi casa... una torta es otra cosa.|c; es:scared; *torta:vela
mx|[curious] ¿Cuál?|c; mx:think
N|Esta.|w; *guante; mx:happy>dead!faint; es:squint; ~burst
=tortilla bg:fonda_mexicana es:600:225:smug mx:1330:215:happy
es|[proud] Mira. Tortilla.|2; *tortilla:es; es:smug; mx:happy>think
mx|[polite] Qué bonito pastel de papa.|c; mx:smug; *tortilla:es
mx|[presenting] ESTO es una tortilla.|c; *tortilla:mx; mx:love
es|[honest mistake] ¡Anda, una servilleta!|c; *tortilla:boca; es:happy
mx|[deadly quiet] ¿Qué dijiste?|c; mx:flat>furious; ~dark; z
es|[panicking] ¡Que me la como! ¡Me la como!|w; *tortilla:come; es:scared!shake; mx:angry
es|[mouth full, moved] ...Está buenísima.|c; es:scared>love
mx|[calm again] ¿Y la tuya lleva cebolla?|2; *tortilla:es; mx:happy; es:love>shock
es|[terrified whisper] No. Hagas. Esa. Pregunta.|c; es:scared!shiver; ~dark; z
=cebolla map:partida es:960:210:scared
N|Demasiado tarde.|w; *parte:0; es:scared!shake
e1|[shouting] ¡CON CEBOLLA!|w; *parte:1; es:angry; ~burst
e2|[shouting] ¡SIN CEBOLLA!|w; *parte:2; es:furious; ~burst
mx|[awed whisper] Se partió solo...|w; *parte:3; *asoma:mx; es:dead
#5
=ahorita bg:mercado_mexicano es:620:225:happy mx:1330:215:happy
es|[polite] ¿Me pone unos tacos, por favor?|2; es:happy; mx:happy; *puesto
mx|[friendly] ¡Claro! Ahorita te los traigo.|c; mx:wink
es|[pleased] Perfecto. Espero.|c; es:happy; *reloj:0
N|Una hora después.|w; *reloj:1; es:happy>flat; mx:smug
N|Tres horas después.|w; *reloj:3; *telarana; es:dead; mx:happy
es|[hoarse] Perdona... ¿«ahorita» cuándo es?|c; *telarana; es:dead>think
mx|[thinking] Pues... ahorita es ahora. O al rato. O mañana.|c; *ruleta; mx:think>happy
mx|[cheerful] O nunca.|c; *ruleta:fin; mx:smug
es|[desperate] ¿Y cómo sabéis cuál es?|c; *telarana; es:squint!shake
mx|[honest] Ah, no sabemos.|c; mx:flat>laugh
=picante bg:mercado_mexicano es:620:225:happy mx:1330:215:smug
es|[suspicious] ¿Esto pica?|2; *salsa; es:think; mx:smug
mx|[too calm] No pica.|c; *salsa:no; mx:smug
es|[relieved] Ah, vale.|c; *salsa:come; es:happy
es|[pause] ...|c; *salsa:sube; es:happy>flat>shock; z
es|[screaming] ¡¡PICAAAAA!!|w; *salsa:fuego; es:shock!jump; mx:smug; ~burst
mx|[correcting him] Poquito.|c; mx:smug>wink
es|[gasping, crying] ¿Y cuando dices que pica POCO?|c; *salsa:hielo; es:cry!shake
mx|[serious] Ahí vas al hospital.|c; mx:flat; *idea:cruz
es|[whispering] ¿Y si un día dices que SÍ pica?|c; es:scared!shiver
mx|[grave, whispering] Ese día... corre.|c; mx:flat>scared; ~dark; z
#6
=arepa bg:cocina_caribe es:960:230:love co:400:210:happy ve:1520:210:happy
es|[mouth full, blissful] ¡Qué rica la arepa! ¿De dónde es?|w; *arepa; es:love; co:happy; ve:happy
co|[proud] Mía.|c; co:smug
ve|[prouder] MÍA.|c; ve:smug>angry
es|[realizing] Ay, madre.|c; es:love>shock
co|[icy] ¿Cómo así, parce?|w; *duelo:1; co:angry; ve:furious; es:scared; ~dark
ve|[icy] Que diga el gallego. ¿De quién es?|w; *duelo:2; ve:angry; co:angry; es:scared!shiver
es|[sweating] Es... del... ¿horno?|c; es:scared>squint; *sudor
N|España ha sobrevivido.|w; *duelo:3; co:think>happy; ve:think>happy; es:dead
=pisco bg:cocina_caribe es:960:230:happy pe:400:210:happy cl:1520:210:happy
es|[happy] Por cierto, ponme un pisco.|w; es:happy; pe:happy>flat; cl:happy>flat; *copa
pe|[slowly] ¿Un pisco... de QUIÉN?|c; pe:angry; ~dark
cl|[slowly] Sí, po. ¿De quién?|c; cl:angry; ~dark
es|[very fast] Agua. Quiero agua. De la nube. De nadie.|w; *copa:agua; es:scared!shake; pe:smug; cl:smug
uy|[from behind, calm] El dulce de leche es mío.|w; *asoma:uy; es:cry; pe:think; cl:think
es|[begging] ¡Por favor, NO!|c; es:cry!shake
=tinto bg:cafetal co:1320:215:happy es:600:225:sleepy
co|[sweet] Buenos días, parce. ¿Un tintico?|2; *taza:co; co:happy; es:sleepy>shock
es|[shocked] ¿VINO? ¿A las siete de la mañana?|c; es:shock; *idea:vino
co|[confused] Café. Un tinto es un café.|c; *taza:co; co:think
es|[quickly] Ya, ya. Era broma.|c; es:scared>happy; *vinoesconde
co|[to the waiter, polite] ¿Me regala la cuenta?|2; *cuenta; co:happy; es:shock
es|[amazed] ¿Te la REGALAN?|c; es:shock>love
co|[patient] No. Es una forma de hablar.|c; co:flat>happy
es|[shouting, overjoyed] ¿Me regala OTRO café? ¿Y un jamón? ¿Y el burro?|w; *regalos; es:laugh!hop; co:dead
co|[sighing] Ay, juepucha.|c; co:dead
=usted bg:cafetal co:1320:215:happy es:600:225:happy
co|[to a little dog] ¿Y usted ya comió, mi amor?|w; *perro; co:love; es:happy>think
es|[surprised] ¿Le hablas de USTED al perro?|c; *perro; es:think>shock
co|[whispering, offended] Claro. Es una persona muy seria.|c; *perro:corbata; co:flat
=vosotros bg:calle_latina es:960:230:happy mx:330:180:happy co:620:180:happy ar:1310:180:happy pe:1600:180:happy
es|[loud, happy] ¿Vosotros queréis cenar?|w; es:happy; mx:think; co:think; ar:think; pe:think
mx|[looking behind him] ¿Quiénes son «vosotros»?|c; mx:think!look
pe|[whispering] Habla como un rey antiguo.|w; *corona; pe:shock; es:smug
ar|[helpful] Se dice «vos querés».|c; ar:smug
es|[confused] ¿Yo quiero?|c; es:think
ar|[slowly] No, vos.|c; ar:flat
es|[more confused] ¿Yo?|c; es:think>scared
ar|[giving up] Sí, vos. ¡VOS!|c; ar:angry!shake; *flechas
cl|[extremely fast] Ya po, si al tiro vamos, pero la micro venía llena y quedé pa' la escoba, ¿cachái?|w; *asoma:cl; *subtitulos; es:shock; mx:shock; co:shock; ar:shock; pe:shock
es|[slowly] ¿Alguien tiene subtítulos?|c; es:dead
mx|[sympathetic] Tranquilo. Nosotros también los ponemos.|c; mx:smug
#7
=doblaje bg:cine_latino es:600:225:happy mx:1330:215:happy
mx|[excited] ¡Me encanta esta película!|2; *pantalla:robot; mx:love; es:happy
mx|[proud] Aquí el robot dice: «¡Hasta la vista!»|w; *pantalla:hasta; mx:laugh; es:think
es|[proud] En la mía dice: «¡Sayonara!»|w; *pantalla:sayo; es:smug; mx:happy>flat
mx|[slowly] ¿Por QUÉ?|c; mx:flat>think
es|[obvious] Porque «hasta la vista» ya era español.|c; es:smug
mx|[long pause] ...Tiene sentido. Y lo odio.|c; mx:think>squint; z
=novela bg:mansion_novela es:960:235:happy ve:420:205:sad
ve|[dramatic, telenovela] España... hay algo que debes saber.|w; *foco; ve:sad>cry; es:happy>think
es|[nervous] ¿El qué?|c; es:scared
ve|[very dramatic, voice breaking] Yo... soy... ¡tu HIJO!|c; *foco; ve:cry; ~dark; z
es|[gasping] ¡NOOO!|c; *zoom3; es:shock!shake; ~burst
mx|[dramatic] Y yo.|w; *puerta:mx; es:shock; ve:cry
pe|[dramatic] Y yo.|w; *puerta:pe; es:scared; ve:shock
cu|[dramatic] ¡Y yo, papá!|w; *puerta:cu; es:scared!shake; ve:shock
ar|[proud] Yo también. Pero salí a Italia.|w; *puerta:ar; es:shock>flat; ve:squint
es|[overwhelmed] ¿Cuántos sois?|c; es:dead; *foco
cu|[holding a paper] Y son quinientos años de mesada.|w; *pension; es:shock; ve:happy
es|[weak] ¿Aceptáis... jamón?|c; *jamon; es:scared
N|Continuará.|w; *continuara; es:scared; ve:cry
=hueco1 map:hueco pt:560:215:happy fr:1340:205:flat
fr|[bored, French accent] ¿Quién ha puesto una playa en mi sur?|2; *playafr; fr:flat>think; pt:happy
pt|[proud] Ahora soy una isla. Una isla de LUJO.|c; *dosmares; pt:smug
br|[calling, warm, Brazilian accent] ¡Portugal! ¡Vente para acá!|w; *llama:br; pt:shock>love; fr:flat
pt|[tempted] No puedo. Estoy clavado.|c; *ancla; pt:sad
ad|[tiny voice, far away] ¿Hola? ¿Alguien me ve?|w; *andorra; fr:think; pt:think
fr|[lying] No.|c; fr:flat
=hueco2 map:hueco de:560:215:happy gb:1340:205:happy fr:960:170:flat
de|[excited, German accent] ¡Vacaciones! Quince días en España.|w; de<l; *maletas; de^shades; de:happy; gb:happy
de|[proud] Ya he puesto la toalla.|c; *toalla; de^shades; de:smug
de|[watching it sink] Se ha hundido.|c; *toalla:hunde; de^shades; de:smug>shock
gb|[panicking, British accent] ¿Dónde está mi BAR?|c; gb:shock!shake; *idea:pinta
fr|[pointing west] Se fue. A América.|w; *cartelamerica; de:shock; gb:cry; de^shades
de|[determined] La reserva es para agosto. Vamos.|c; *maletas; de^shades; de:flat>angry; z
#8
=asado bg:parrilla_argentina ar:1330:220:smug es:600:225:happy
ar|[solemn] Esto es un asado. Se necesita paciencia.|2; *parrilla:0; ar:smug; es:happy
es|[rubbing tummy] ¿A qué hora se come?|c; es:happy
ar|[calm] Cuando esté.|c; *parrilla:1; ar:flat
es|[weak] ¿Ya está?|c; *tripa; es:squint
ar|[offended] Pará, que recién prendí el fuego.|c; *parrilla:1; ar:angry
N|A las once de la noche.|w; *parrilla:2; es:dead; ar:happy
ar|[proud] ¡Ahora sí! Cinco kilos de carne. Por persona.|w; *parrilla:3; ar:laugh!hop; es:shock>love; ~burst
es|[polite] ¿Y la ensalada?|c; *carne; es:happy
ar|[confused] ¿La qué?|c; ar:think
uy|[from behind, calm] En mi casa queda mejor.|w; *asoma:uy; ar:flat>furious; es:scared; ~dark
=mate bg:pampa_mate uy:1330:215:happy es:600:225:happy ar:960:190:happy
uy|[calm, generous] Tomá un mate, bo.|w; *mate:pasa; uy:happy; es:happy; ar:happy
es|[bitter face, polite] Mmm. Qué... amargo. Gracias.|c; *mate:sorbe; es:happy>squint>happy
ar|[gasping] ¡Dijo GRACIAS!|c; ar:shock!shake; ~burst
uy|[sad] Entonces no querés más.|c; *mate:quita; uy:sad
es|[desperate] ¡Que sí quiero! ¡Era por educación!|c; es:scared!shake
ar|[strict] «Gracias» es «no quiero más». Perdiste el turno.|2; ar:flat; es:sad
es|[reaching out] Vale. ¿Y esta pajita se mueve?|w; *mate:bombilla; es:think; ar:happy>shock; uy:happy>shock
ar|[screaming] ¡NO TOQUES LA BOMBILLA!|w; *mate:alarma; ar:shock!shake; uy:shock!jump; es:scared; ~burst
uy|[whispering, hurt] Se fue todo al tacho.|c; *mate:roto; uy:dead
=futbol bg:football_stadium ar:420:200:smug br:780:195:happy uy:1160:195:happy es:1510:205:happy
ar|[proud] Tres Mundiales.|w; *copas:3; ar:smug
br|[sweet, Brazilian accent] Cinco.|c; *copas:5; br:smug
uy|[calm] Cuatro.|c; *copas:4; uy:flat
ar|[indignant] ¡Tenés DOS!|c; ar:angry; *copas:2
uy|[calmer] Cuatro estrellas, bo.|c; *estrellas4; uy:smug
es|[humming innocently] ¿Y quién ganó el último?|w; *copaes; es:smug; ar:shock; br:laugh; uy:laugh; z
ar|[looking away] Acá no se habla de eso.|c; ar:flat!look; ~dark
es|[sweetly] Uno a cero, me parece que fue.|c; *copaes; es:wink
ar|[taking out a notebook] El estacionamiento te sube al doble.|c; *multa; ar:smug; es:shock
=pases bg:football_stadium ar:420:200:flat br:780:195:think uy:1160:195:sleepy es:1510:205:happy
es|[concentrated] Pase. Pase. Pase. Pase. Pase.|w; *pases:1; es:happy!hop; br:think; ar:flat; uy:sleepy
br|[bored] ¿Y cuándo tira?|c; br:sleepy
es|[offended] ¿Tirar? No, no. PASAR.|c; *pases:2; es:smug
N|Pase número mil doscientos.|w; *pases:3; ar:sleep; br:sleep; uy:sleep; es:love
ar|[screaming, endless] ¡GOOOOOOOL!|w; *gol; ar:laugh!jump; br:shock; uy:shock; es:shock; *confeti; ~burst
es|[shocked] ¡Que la estaba PASANDO!|c; es:cry!shake
=faltan map:plata es:960:235:smug ec:330:180:angry py:620:180:angry bo:1310:180:flat pr:1600:180:happy
py|[outraged] ¿Y NOSOTROS cuándo salimos?|w; *pancartas; py:angry!hop; es:shock; ec:angry; bo:angry; pr:angry
es|[amazed] ¿Hay MÁS?|c; es:shock
ec|[proud] Somos veinte, ñaño. Y el sombrero de Panamá... es MÍO.|w; *sombreropa; ec:smug; es:scared; pr:happy
es|[fast, scared] No pienso opinar.|c; es:scared>squint
bo|[casual] Yo tengo dos capitales.|c; *capitales; bo:smug
es|[confused] ¿Para qué?|c; es:think
bo|[shrugging] Una es de repuesto.|c; *capitales; bo:happy
py|[proud] Y yo tengo marina. Sin mar.|w; *barquitopy; py:smug; es:think
es|[lost] ¿Y para qué la quieres?|c; es:think
py|[staring at him] Por si volvías.|c; py:flat; ~dark; z
pr|[energetic] ¡Y la canción del verano es mía!|w; *notas; pr:laugh!hop; es:scared; ec:happy; py:happy; bo:happy
es|[curious] ¿Cuál?|c; es:think
pr|[cool] Todas.|c; *notas; pr:smug
#9
=fiesta bg:fiesta_caribe es:960:230:sleepy do:420:205:laugh cu:1500:205:laugh
es|[yawning] Bueno, pues... una siesta.|w; es:sleepy>sleep; do:happy; cu:happy; *luces; *hamaca2
do|[shouting] ¿SIESTA? ¡Si la fiesta empieza AHORA!|w; *luces; do:laugh!hop; cu:laugh!hop; es:shock!jump; ~burst; *confeti
do|[shouting over music] ¡Suelta la cadera, España!|w; *luces; *baile; do:laugh!hop; cu:laugh!hop; es:scared
es|[stiff, worried] ¿La qué?|c; *luces; es:think; *tabla
cu|[shouting over music] ¡Eso de abajo, chico! ¡Muévelo!|c; *luces; cu:laugh!hop
es|[discovering it] ¿Esto se MUEVE? ¡Creía que era de adorno!|w; *luces; *caderas; es:shock>laugh; do:laugh!hop; cu:laugh!hop
cl|[deadpan, stiff] Yo tampoco sé, po.|w; *asoma:cl; *luces; es:happy; do:laugh
N|Seis de la mañana.|w; *luces:dia; es:dead; do:laugh!hop; cu:laugh!hop
es|[exhausted] ¿A qué hora se acaba esto?|c; *luces:dia; es:dead
do|[honestly confused] ¿Qué cosa?|c; *luces:dia; do:think>laugh
es|[begging] ¿Y cuándo dormís?|c; *luces:dia; es:cry
do|[cheerful] ¡Ahorita!|c; *luces:dia; do:wink
es|[broken] Otra vez no.|c; *luces:dia; es:cry!faint
#10
=junio map:plata2 es:1260:235:happy ar:640:215:cold
es|[stretching, happy] ¡Junio! ¡Por fin, el verano!|w; es^shades; es:love!hop; ar:cold; *sombrillaes
ar|[wrapped in a scarf, shivering] ¿Qué verano?|c; *bufandaar; ar:cold!shiver
es|[laughing] El de junio, hombre.|c; es^shades; es:laugh>flat
ar|[gently] Gallego... acá junio es invierno.|2; *bufandaar; ar:flat; es^shades; es:flat>shock; ~dark
N|Al sur del ecuador, las estaciones van al revés.|w; *globo:1; ar:cold; es:shock || w; *globo:2; es:scared
es|[trembling] ¿Y la Navidad?|c; es:scared
ar|[happy] A treinta y cinco grados. En chancletas.|c; *navidad; ar:happy
es|[very slowly] ¿Y... agosto?|c; es:scared!shiver; z
uy|[calm] Uh. Agosto es lo peor.|w; *asoma:uy; es:scared; ar:cold; ~dark
es|[panicking] ¡Yo VIVO de agosto!|c; es:shock!shake; ~burst; *idea:sombrilla
=agosto bg:playa_fria es:620:225:scared ar:1400:200:cold
N|Agosto. Cuatro grados.|w; *viento; es:cold!shiver; ar:cold; *termo
es|[fake smile, shivering] Tranquilos. Las hamacas... están listas.|c; *viento; es:cold; *hamacas
es|[confused] ¿Y ESE quién es?|w; *pinguino:1; es:think>shock; ar:happy
ar|[casual] Un pingüino. Suben todos los inviernos.|2; *pinguino:1; ar:smug; es:think
es|[businesslike] ¿Tiene reserva?|c; *pinguino:1; es:flat
ar|[honest] No. Pero viene con los primos.|w; *pinguino:2; ar:happy; es:shock
es|[hopeful] ¡Un millón de turistas!|c; *pinguino:2; es:shock>love
ar|[gently] No pagan, gallego.|c; ar:sad; *pinguino:2
es|[broken] ¿Ni una caña?|c; es:sad>cry
=turistas bg:playa_fria de:420:210:happy gb:820:205:happy es:1420:225:scared
de|[excited, German accent] ¡Por fin! ¡Sol! ¡Playa! ¡Pin... güinos?|w; de<l; gb<l; *viento; de^shades; de:laugh>shock; gb:happy; es:scared; *pinguino:3
gb|[delighted, British accent] ¡Cuatro grados! ¡Qué calor!|c; *viento; gb:love!hop; *rojo
de|[icy] Quiero hablar con el encargado.|c; *viento; de^shades; de:flat>angry; *toallahielo
es|[tiny voice] Soy yo.|c; *viento; es:scared!shiver
de|[reading the brochure] Aquí pone «trescientos días de sol».|c; *folleto; de^shades; de:angry
es|[broken] En el OTRO lado.|c; es:cry; *viento
N|A España la visitan más de noventa millones de turistas al año. Ese agosto fueron dos.|w; *contador; es:cry; de:flat; gb:love; de^shades || w; *contador:2; es:dead; gb:happy
es|[quietly] Me tengo que ir a casa.|c; es:sad>cry; z; *viento
#11
=adios bg:parrilla_argentina es:960:240:sad uy:330:180:happy ar:620:180:sad mx:1310:180:sad co:1600:180:sad
es|[sighing] Bueno... yo me voy.|w; es:sad; ar:sad; uy:flat
uy|[calm] Dale. ¿Un matecito antes?|c; *mateuy; uy:happy
N|Dos horas después.|w; *cortina:1; es:happy; uy:happy
es|[standing up] Ahora sí. Me voy.|c; es:happy
co|[hurt] ¿Y se va a ir sin comer?|w; *bandejas; co:sad; es:scared
N|Seis horas después.|w; *cortina:2; es:dead; co:happy; mx:happy
es|[full, rolling] Ahora... sí... me voy.|c; *panza; es:dead
mx|[sweet] ¿Y el cafecito?|c; mx:love; *idea:cafe
N|Al día siguiente.|w; *cortina:3; es:dead; mx:laugh; ar:laugh; co:laugh; uy:happy
es|[desperate] ¿Aquí cómo se va la GENTE?|c; es:cry!shake
ar|[touched] No se va, gallego. No se va.|c; ar:love; z
=regalos map:plata es:960:240:love co:330:180:happy ve:620:180:happy cl:1310:180:happy pe:1600:180:smug
co|[innocent] Tome. Una arepa pa'l camino.|w; *regalo:co; co:happy; ve:angry; es:happy
ve|[sharper] Y una arepa DE VERDAD.|w; *regalo:ve; ve:smug; co:angry; es:scared
es|[fast learner] Están igual de ricas las dos.|c; *regalo:ve; es:scared>smug
co|[whispering, proud] Aprendió.|c; co:shock>cry
cl|[serious] Y cuídame a la guagua.|w; *regalo:cl; cl:sad; es:shock
es|[relieved] ¡Ah, el autobús!|c; *regalo:bus; es:scared>laugh
pe|[handing a paper] Y su estacionamiento.|w; *recibo; pe:smug; es:laugh>dead
=empuja map:plata es:1260:235:love mx:640:215:sad
es|[emotional] Oye, ¿y cuándo venís a verme?|2; es:love; mx:sad>happy
mx|[wiping a tear] Ahorita.|c; mx:cry>wink
es|[laughing, moved] O sea, nunca.|c; es:laugh>cry
N|Recuerden esa palabra.|w; mx:smug; es:happy; ~dark; z
es|[shouting, heroic] ¡A CASAAAA!|w; *plata:sale; es:laugh!hop; mx:happy; ~speed
#12
=vuelta map:atl es:1000:230:happy
N|Diez mil kilómetros. Con una parada para la siesta.|w; *viaje:vuelve; es:sleep; ~speed
=casa map:hueco pt:420:200:love fr:1500:200:happy
pt|[sunbathing] Ay, qué paz. Mi playa nueva...|c; *dosmares; pt:love
es|[shouting from far away] ¡CUIDADOOOO!|w; *encaja:viene; pt:love>shock; fr:shock; ~speed
pt|[squashed] ¡AY!|w; *encaja:choca; pt:squash!shake; fr:squash; ~burst
=casa2 map:iberia es:960:235:love pt:400:200:squash fr:1520:200:flat
es|[sighing happily] Hogar, dulce hogar.|w; es:love; pt:squash>angry; fr:flat
fr|[flat, French accent] Devuélveme la playa.|c; fr:flat>sad
ic|[muffled, from a box] ¿Nos abre alguien?|w; *cajita:casa; es:shock; pt:think
es|[lying down] Verano. Silencio. Siesta.|c; *hamaca2; es:happy>sleep
pt|[uneasy] España...|c; pt:think>scared
pt|[pointing at the sea] ¿Qué es ESO?|w; *sombra; pt:shock!shake; es:sleep; ~dark; z
=ahora map:atl2 es:1560:215:sleep mx:500:225:laugh
N|¿Se acuerdan de «ahorita»?|w; *latam:0; mx:smug; es:sleep
mx|[screaming, overjoyed] ¡AHORITA LLEGAMOOOOS!|w; *latam:1; mx:laugh!hop; es:sleep>shock!jump; ~burst; ~speed
ar|[shouting, happy] ¡Traje la parrilla!|w; *latam:2; *vienen:ar; es:shock; mx:laugh
do|[shouting, happy] ¡Y yo la música!|w; *latam:2; *vienen:do; es:scared; mx:laugh!hop
ve|[shouting, moved] ¡PAPÁÁÁ!|w; *latam:3; *vienen:ve; es:shock!shake; mx:laugh
=final map:iberia2 es:960:240:scared mx:330:185:happy ar:620:180:happy pe:1310:185:smug do:1600:180:laugh
es|[terrified] ¿Y cuánto... os quedáis?|w; es:scared!shiver; *maletaslat; mx:happy
mx|[sweet] Un ratito.|c; mx:smug>wink
pe|[taking out a paper] Nada. Unos quinientos años.|c; *recibo; pe:smug; z
es|[screaming] ¡NOOOOOO!|c; es:shock!shake; ~burst; *zoom3
pe|[sniffing] ...¿Tienes jamón?|c; *jamon; pe:smug>love
N|¿Y qué país debería mudarse ahora?|w; *pregunta; es:cry; mx:laugh; ar:laugh; do:laugh; pe:happy
`;
export const LIN=[],ESC=[];let ac=0,es=null;for(const l of RAW.trim().split('\n')){if(!l.trim())continue;if(l[0]=='#'){ac=+l.slice(1);continue}
 if(l[0]=='='){const[id,bg,...p]=l.slice(1).trim().split(/\s+/);const nn=p.length;es={n:ESC.length,id,bg,ac,p:Object.fromEntries(p.map(q=>{const[c,x,r,e]=q.split(':');return[c,nn>4?{c,x:960+(+x-960)*1.13,r:+r*(c=='es'||+r>200?.84:.9),e:e||'flat'}:{c,x:+x,r:+r,e:e||'flat'}]})),l:[]};ESC.push(es);continue}
 const i=l.indexOf('|'),j=l.indexOf('|',i+1),sp=l.slice(0,i),tx=l.slice(i+1,j).trim();const o={id:LIN.length,ac,sp,tx,cap:tx.replace(/\[[^\]]*\]\s*/g,'').trim(),sh:l.slice(j+1).split('||').map(s=>s.trim()),e:es.n};LIN.push(o);es.l.push(o.id)}
if(process.argv[1]?.endsWith('guion.mjs')){const w=LIN.reduce((a,l)=>a+l.cap.split(/\s+/).length,0);console.log('lineas',LIN.length,'palabras',w,'letras',LIN.reduce((a,l)=>a+l.cap.length,0),'escenas',ESC.length);const A={};for(const l of LIN)for(const s of l.sh)for(const m of s.matchAll(/\*(\w+)(?::(\w+))?/g))((A[m[1]]??=new Set())).add(m[2]||'-');console.log(Object.entries(A).map(([k,v])=>k+'('+[...v].join()+')').join(' '));console.log([...new Set(ESC.map(e=>e.bg))].join(' '));const S={};for(const l of LIN)S[l.sp]=(S[l.sp]||0)+1;console.log(JSON.stringify(S))}
