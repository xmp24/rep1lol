// Formato: quien|[tono] texto|plano || plano     (DSL como usa2; k=forma cambia el cuerpo; k!mov)
export const RAW=String.raw`
#0
=gancho mesa:libre in:960:250:happy er:330:150:sleep
N|One sneeze erased India from the map.|w; *barrido:hook; in:happy>shock; er:shock; ~burst
N|So every country had to draw him from memory.|w; *manos
N|Their memory... was terrible.|w; *ronda
in|[horrified] What AM I?|c; in=garabato; in:shock!shake
N|But it all started with a crumb.|w; *carta:crumb
#1
=mesa mesa:mapa it:330:170:smug fr:640:170:smug de:1290:175:flat gb:1600:170:happy er:960:150:flat
N|Every Monday, the countries meet to admire the map.|w; it:love; fr:smug; de:flat; gb:happy
it|[admiring himself, Italian accent] I look fantastic.|c; *espejo; it:love
N|Eraser guards it. He is old, he is pink, and he is not happy about either.|c:er; *etiqueta; er:flat>angry
er|[grumpy old man] Nobody touches. Nobody breathes.|c; er:angry!point
=snack mesa:mapa in:700:220:happy gb:1260:190:happy
N|India brought snacks.|w; in<l; *pimienta:trae; in:happy; gb:happy
in|[cheerful] One peppercorn each! It's very mild.|c; *pimienta:trae; in:smug
gb|[posh, confident] How thoughtful. I adore spice.|c; *pimienta:come; gb:smug>happy
N|And that is when Germany saw it.|w; *lupa:busca
=miga mesa:lupa de:420:190:think er:1560:150:flat
de|[suspicious, German accent] There is a crumb on the map.|w; *lupa:miga; de:squint!point
an|[tiny, offended] We are not a crumb.|w; *lupa:cerca
de|[unsettled] The crumb is talking.|c; *lupa:miga; de:shock
=miga2 mesa:mapa in:600:215:shock de:1250:185:flat er:960:150:flat
in|[protective] Those are my ISLANDS! The Andamans!|c; in:shock>angry!cheer
an|[tiny, cheerful] Hello!|w; *lupa:cerca
de|[correcting himself] Two crumbs.|c; de:flat
de|[official] Eraser. One small wipe, please.|2; de:flat!point; er:flat
er|[sighing, old] One wipe. Then I sit down.|c; er:sleepy; *barrido:apoya
gb|[about to sneeze] Ahh... ahhh...|w; *estornudo:1
in|[terrified, slowly] No. Britain. Swallow it.|c; in:scared!shiver
gb|[sneezing violently] AHHH-CHOOO!|w; *estornudo:2; ~burst
er|[screaming, sliding away] WHOOOOOA!|w; *barrido:va; ~speed
N|From the Himalayas, all the way to the Indian Ocean.|w; *barrido:fin
er|[out of breath] ...I sat down.|c; *barrido:sentado; er:dead
=vacio mesa:roto it:420:175:shock fr:800:170:think de:1180:175:think in:1560:220:happy
fr|[confused, French accent] Where is India?|w; in=nada; fr:think>shock; it:shock; de:shock; in:happy
an|[tiny, proud] WE'RE still here!|w; *lupa:cerca2
de|[satisfied] At least the crumb survived.|c; de:think>smug
in|[nervous laugh] Why is everyone looking at me?|c; in:happy>think
it|[gently] We are not, my friend. That is the problem.|2; it:sad; in:think>scared
in|[looking down, screaming] WHERE IS MY BODY?|w; in:shock!shake; fr:shock; it:scared; de:scared; ~burst
=hueco mapa:hueco
N|The map had a hole in it. Exactly one India wide.|w; *mapahueco:0
pk|[waving, delighted, Pakistani accent] Bangladesh! I can SEE you!|w; *mapahueco:hola
bd|[far away, happy, Bangladeshi accent] You got TALL!|w; *mapahueco:hola2
N|The monsoon showed up, and had nobody to rain on.|w; *mapahueco:nube
N|And the Himalayas had nothing to lean on.|w; *mapahueco:cae
np|[sliding, worried, Nepali accent] Guys? Guys! GUYS!|w; *mapahueco:cae2
#2
=reglas papel:libre er:960:200:flat us:330:180:happy ca:640:165:think de:1290:170:flat in:1640:170:sad
er|[grumpy, loud] Listen up! Three rules.|w; er:angry!point; in=nada; *dedos:3
er|[grumpy] One. We draw him again. From memory.|c; *dedos:1; er:flat!point
us|[confident, American] I've got a GREAT memory! What's his name again?|c; us:laugh>think
in|[flat] India.|c; in:flat
er|[grumpy] Two. Whatever you draw... becomes real.|c; *dedos:2; er:smug; z
de|[skeptical] Define real.|c; de:think
er|[bored] Watch.|w; *pato:dibuja; er:flat; de:think; us:think; ca:think; in:think
N|Quack.|w; *pato:vive; de:shock; us:love; ca:shock; in:shock; er:smug
er|[very serious] Three. I do NOT erase.|c; *dedos:no; er:angry
ca|[polite, Canadian] Sorry... aren't you an eraser?|c; ca:think
er|[haunted] Every time I rub something out, I get shorter.|c; er:sad; *talla; z
er|[quietly] I used to be a door.|c; er:sad>flat; *puerta
in|[excited] Easy! Give me the pencil! I'll draw MYSELF!|w; in:laugh!hop; us:happy; ca:happy; de:flat; er:flat
N|India did not have hands.|w; *lapizcae; in:happy>sad
in|[quiet] ...Right.|c; in:flat
an|[tiny, hopeful] Excuse me! Who is drawing US?|w; *migas:papel; er:think; de:think; in:look
de|[annoyed] Somebody sweep that.|c; *escoba; de:squint
=usa papel:parque us:560:220:happy in:1340:210:flat
N|America went first.|w; us:happy!draw; in=nada; in:flat; *caballete
us|[thinking hard] India. Sure. It's... next to the ocean.|2; us:think!draw; in:think
in|[patient] Which one?|c; in:flat
us|[certain] The WET one.|c; us:smug
us|[triumphant] There!|w; *globo:1; us:laugh!point; in:flat
in|[tired] That is Australia.|c; in:flat
us|[triumphant again] THERE!|w; *globo:2; us:laugh!point; in:think
in|[more tired] That is a sticker.|c; in:dead
us|[remembering] Hold on! I got it. Wide at the top. Pointy at the bottom.|w; *dib:kite.1 || w; *dib:kite.2
in|[surprised] That's... actually not bad.|c; in:think>happy
us|[helpful] And a string! So we don't lose you.|w; *dib:kite.3
in|[alarmed] Lose me WHERE?|c; in:shock
=cometa papel:parque us:480:210:happy in:1220:230:shock
N|It was a windy day.|w; in=kite; in:shock>scared; us:love; *viento
in|[flying away, screaming] AAAAAAAH!|w; *vuelo:sube; in:shock; us:shock
us|[proud, wiping a tear] Look at him go.|c; us:love; *vuelo:lejos
N|India crossed eleven countries before lunch. Nobody asked him for a visa.|w; *vuelo:mapa
in|[screaming with joy] This is the BEST day of my LIFE!|w; *vuelo:feliz; in:laugh
er|[grumpy, shouting up] Get him DOWN! Next!|c; *vuelo:tira; er:angry
#3
=taza papel:londres gb:560:215:smug in:1340:220:dead
N|Britain said he remembered everything.|w; gb:smug!draw; in=kite; in:dead; *caballete
gb|[fond, posh] I stayed at his house for quite a while.|c; gb:love
in|[flat] Nobody invited you.|c; in:flat
gb|[dreamy] Lovely house.|c; gb:love
gb|[drawing, humming] A little handle... a little saucer...|w; *dib:cup.1 || w; *dib:cup.2
in|[suspicious] Why does India have a HANDLE?|c; in:think>scared
gb|[sweetly] So one can hold you.|c; gb:love; z
=taza2 papel:londres gb:560:215:love in:1300:235:shock
in|[outraged] I'm a CUP?|w; in=cup; in:shock; gb:love
gb|[charmed] You're a LOVELY cup.|c; gb:love
N|But in Britain, no cup is ever safe.|w; gb:smug; in:think>scared; *leche:0; ~dark
gb|[cheerful] Milk?|2; *leche:1; gb:happy!hold; in:scared
in|[drowning] Don't you DARE... blub!|c; *leche:1; in:scared>shock
gb|[cheerful] One lump, or two?|w; *azucar; gb:happy; in:squint
in|[furious] There is a BISCUIT in my EYE!|c; *galleta; in:angry!shake
N|And when India got angry, he boiled.|w; *hierve; in:furious!shake; gb:think
gb|[delighted] Oh, good. It's ready.|c; gb:love!hop
=pizza papel:italia it:560:215:smug in:1340:210:flat
it|[pushing in, Italian accent] Amateurs! India is EASY. He is just like me!|w; it:smug!draw; in=cup; in:flat; *caballete
in|[curious] Like you how?|c; in:think
it|[passionate] Long! Hot! Sea on every side! And he talks with the HANDS!|c; it:laugh!cheer
in|[flat] I don't HAVE hands.|c; in:flat
it|[thinking] Then it is me... without the boot.|w; *dib:pizza.1 || w; *dib:pizza.2
=pizza2 papel:italia it:420:200:love in:960:225:think fr:1500:185:think
in|[sniffing, impressed] Wait. I smell... INCREDIBLE.|c; in=pizza; in:think>love
it|[weeping with pride] Bellissimo. I could cry.|c; it:cry
N|Nobody cried. It was ten past one.|w; *hambre:0; in:happy>think; it:flat; fr:flat
in|[slowly, nervous] Why is everybody so quiet?|c; *hambre:1; in:think>scared; z
in|[running, screaming] NO! NO! I'm a COUNTRY!|w; *persigue; in:shock; ~speed
in|[outraged] Who BIT me? WHO ATE KERALA?|w; in=pizzam; in:furious!shake; it:scared!look; fr:flat!look; ~burst
fr|[mouth full, calm, French accent] ...It needed salt.|c; *mastica; fr:smug
in|[deeply offended] Kerala is where flavor COMES FROM!|c; in:furious; *pimientas
#4
=bate papel:campo au:560:215:flat in:1340:210:angry
au|[calm, haunted, Australian accent] Step aside. I know exactly what India looks like.|w; au:dead!draw; in=pizzam; in:flat; *caballete
in|[hopeful] You do?|c; in:happy
au|[staring into the distance] I see him in my nightmares.|c; au:dead; *pesadilla; z
in|[touched] Aww.|c; in:love
au|[drawing] Tall. Flat. Hits EVERYTHING.|w; *dib:bat.1 || w; *dib:bat.2
in|[disappointed] A bat. I am a cricket bat.|c; in=bat; in:flat
in|[realizing, overjoyed] I am a CRICKET BAT!|w; in:shock>laugh!hop; au:scared
pk|[arriving out of nowhere, thrilled, Pakistani accent] Did somebody say CRICKET?|w; *pelota:llega; in:love; au:scared
=bate2 papel:campo in:560:235:think au:1030:170:smug pk:1500:190:laugh
in|[suddenly worried] Wait. Which part of me hits the ball?|c; in=bat; in:think>scared
au|[amused, Australian accent] The face, mate.|c; in:scared; au:smug
in|[panicking] Not the face, not the face, not the F...|w; *pelota:tira; in:scared!shiver
N|Six runs.|w; *pelota:seis; in:squash; pk:shock; ~burst
in|[dizzy, then blissful] ...Again.|c; in:dead>love; *estrellitas
N|They played for two hours. India had never been happier. Or flatter.|w; *pelota:muchas; in:laugh; pk:laugh!jump
an|[tiny, in pain] OW! Who threw that?|w; *migas:pelota
er|[irritated] Is that crumb STILL here?|w; *migas:queja
=diente papel:nieve ca:560:210:sad in:1340:220:flat
ca|[apologetic, Canadian] Sorry. I only remember the outline. It had... roots?|w; *dib:tooth.1 || w; *dib:tooth.2
in|[flat] I'm a tooth.|c; in=tooth; in:flat
ca|[wincing] Sorry.|c; ca:sad
in|[in agony] I have a toothache.|c; in:scared>cry; *latido
ca|[kind] Oh no. Where does it hurt?|c; ca:sad
in|[screaming] EVERYWHERE! I'm the TOOTH!|w; in:furious!shake; ca:shock; *latido; ~burst
ca|[tiny] ...Sorry.|c; ca:scared
br|[sunny, Brazilian accent] Ice cream?|w; *helado; in:shock; ca:think
in|[backing away] Keep that AWAY from me.|c; in:scared!shiver
br|[proud, Brazilian accent] No, no, my friend! This is my DRAWING of you!|w; *helado:dib; in:scared>think
=cono papel:playa br:560:215:happy in:1340:225:happy
br|[dreamy, Brazilian accent] This is how I remember India. Tall. Sweet. Always at the beach.|w; *dib:cone.2
in|[pleasantly surprised] Okay. This one is pretty.|c; in=cone; in:love
br|[proud, Brazilian accent] Thank you! It's mango.|c; br:smug; *mango
in|[delighted] I LOVE mango!|c; in:laugh!hop
in|[uneasy] Why am I getting shorter?|w; in=cone2; in:happy>think; br:happy; *sol
br|[cheerful, Brazilian accent] It is thirty-nine degrees, my friend!|c; br:laugh; *sol
in|[screaming, melting] WHY AM I MELTING?|w; in=cone3; in:shock!shake; br:shock; *sol; ~burst
N|So they put India in the freezer.|w; *nevera:cierra
in|[from inside, shivering] How... long?|w; *nevera:dentro; in:cold
br|[cheerful, Brazilian accent] Until winter!|w; *nevera:fuera; br:happy
in|[shouting from inside] My winter is NINE DAYS LONG!|w; *nevera:grita; br:think
=chile papel:mexico mx:540:210:smug in:1280:225:cold gb:1680:165:happy
N|Now somebody had to warm him up.|w; in=cone; in:cold!shiver; mx:smug; gb:think
mx|[calm, cool, Mexican accent] Step back. I remember India perfectly.|c; mx:smug!draw
mx|[reverent, Mexican accent] The only one who ever finished my salsa.|w; *dib:chili.1 || w; *dib:chili.2
in|[warm, very pleased] Ohh. NOW we're talking.|w; in=chili; in:love!hop; mx:smug; gb:shock; *calor; ~burst
N|Mexico lent India the chili. India never gave it back.|w; *calor; in:smug; mx:happy
mx|[proud, emotional, Mexican accent] He took such good care of it.|c; mx:cry>love
gb|[curious, reaching out] May I touch him?|c; gb:happy!point
mx|[quickly, Mexican accent] Amigo. No.|c; mx:scared
gb|[touching it, then very small voice] ...Oh dear.|c; *rojo:0; gb:happy>shock
N|Britain was not seen again until Thursday.|w; *rojo:1; in:laugh; mx:laugh; ~speed
=rapido papel:libre eg:420:190:smug in:960:225:flat fr:1500:190:smug
N|Then it got worse. Faster.|w; *carta:faster
eg|[ancient, proud, Egyptian accent] He had a point.|w; *dib:pyra.2
in|[dizzy, spinning] That is YOU! Everybody is just drawing THEMSELVES!|w; in=pyra; in:dead; *trompo; eg:love; fr:think
fr|[deep, artistic] It is not a drawing. It is a FEELING.|w; *dib:cubo.2
in|[confused, scared] Why can I see my own BACK?|c; in=cubo; in:scared
fr|[gracious] You are welcome.|c; fr:smug
=japon papel:fuji jp:480:205:happy in:1000:225:flat gb:1530:190:happy
jp|[very formal, Japanese accent] I practiced for eleven hours. Please. Curry.|w; in=curry; jp:happy!nod; in:flat; *vapor
in|[looking down] This is JAPANESE curry.|c; in:think
jp|[honest, Japanese accent] Yes. I learned it from Britain.|c; jp:happy
gb|[cheerful] And I learned it from India!|c; gb:happy!cheer
in|[working it out] So I am a copy... of a copy... of ME?|c; in:think>dead; *copias
jp|[bowing, Japanese accent] With rice.|c; jp:happy!nod
=puzle papel:playa mg:520:190:sad in:1240:225:dead
mg|[soft, nostalgic] I remember him. We used to be attached.|w; in=curry; in:think; mg:sad!draw
in|[surprised] We did?|c; in:shock
mg|[nostalgic, a little hurt] Eighty-eight million years ago. You said you were going out for a minute.|w; *pangea
in|[guilty] ...I met Asia.|c; in:scared>sad
mg|[tender] You had a little corner. It fit me. Right here.|w; *dib:puzle.1 || w; *dib:puzle.2
in|[looking down, soft] I'm a puzzle piece.|c; in=puzle; in:think>happy
N|It was the first drawing that was almost right.|w; *encaja; in:love; mg:cry>love; z
mg|[sniffling] You got so BIG.|c; mg:cry
er|[angry, crying] I have DUST in my eye. NEXT!|w; *polvoojo; ~burst
#5
=regla papel:plano de:560:215:angry in:1340:215:dead
de|[losing patience] Is nobody going to use a RULER?|w; de:furious!draw; in=puzle; in:flat
N|Germany's method had ninety-four steps.|w; *pasos:0; de:smug; in:think
de|[precise] Step one. Sharpen the pencil. Step two. Sharpen it again.|w; *pasos:1; de:squint!draw; in:sleepy
N|Step ninety-four.|w; *pasos:94; de:dead; in:sleep
de|[exhausted, proud] Finished! Accurate... to the millimeter.|w; *dib:cuadro.2
in|[waking up] Germany. That is a square.|c; in:sleepy>flat
de|[defensive] I ROUNDED.|c; de:scared>angry
=mueble papel:taller de:480:210:smug in:1260:220:flat
N|And India arrived. In a box.|w; in=caja; in:flat; de:love; *manual
in|[muffled] Where is the rest of me?|c; in:think
de|[reading] Some assembly required.|c; *manual; de:smug
in|[panicking] SOME?|c; in:shock
N|Six hours later.|w; *montar; de:squint; in:dead
de|[proud, then worried] And done! With... one screw left over.|c; in=mueble; *tornillo; de:happy>think
in|[slowly] What was it for?|2; in:scared; de:think; *tornillo
de|[whispering] Nobody knows. Nobody has EVER known.|c; *tornillo; de:scared; z
in|[creaking, nervous] Why is everything... leaning?|w; *derrumbe:0; in:scared; de:shock
N|It was for that.|w; *derrumbe:1; in=tablas; in:dead; de:dead; ~burst
=cine papel:cine ch:480:200:smug in:1330:225:flat de:850:150:think
ch|[whispering, Swiss accent] Quiet, please. I only know him from the CINEMA.|w; *dib:film.2
in|[deep, heroic movie trailer voice] I suddenly feel... dramatic.|c; in=film; in:smug; *heroe; z
N|From now on, everything India did took five camera angles.|w; *heroe; in:smug; ch:love
in|[epic, slow, heroic] I am picking up... a SPOON.|c:in; *cuchara:1; in:smug || c:in; *cuchara:2; in:angry || c:in; *cuchara:3; in:furious; ~burst
de|[shouting over wind] Why is there WIND?|c; *aire; de:squint
ch|[blissful] There is always wind.|c; *aire; ch:love
de|[checking his watch] And how long is this?|c; de:think
ch|[casual] Three hours.|c; ch:happy
in|[announcing loudly, heroic] INTERVAL!|w; *intermedio:0; in:laugh
N|Please enjoy this duck.|w; *intermedio:1
de|[sniffling, hooked] ...Is there a part two?|c; *palomitas; de:cry
#6
=vecinos papel:tarde er:960:130:flat pk:330:175:smug bd:640:165:happy np:1250:160:flat bt:1470:115:happy lk:1690:140:happy
N|Only the neighbors were left.|w; er:flat; pk:flat; bd:flat; np:flat
er|[hopeful, tired] You five live right next to him. You MUST know his face.|w; er:happy!point; pk:look; bd:look; np:look || c; er:happy
pk|[pretending badly] India? India, India... Doesn't ring a bell.|c; pk:think!look
bd|[pretending, innocent] Is he the tall one?|c; bd:think
=vecinos2 papel:tarde in:960:215:shock pk:480:185:smug lk:1440:170:think
in|[offended] I'm RIGHT HERE!|w; in=tablas; in:shock; pk:look; lk:look
lk|[innocent, Sri Lankan accent] I think I saw him once.|c; lk:think!look
in|[outraged] You can see me from your KITCHEN!|c; in:furious
N|They each took a pencil. Just to be polite.|w; pk:smug!draw; lk:happy!draw; in:flat
=saben papel:tarde pk:560:210:smug bd:1340:200:happy
pk|[bored] Fine. I will do his left side. I'm only guessing.|c; pk:flat!draw
pk|[very fast, warm] The coast goes in here, then out here, Gujarat looks like an ear, and he sleeps on THIS side, because of the fan.|w; *edge:pk
er|[suspicious] You're guessing.|w; *edge:er
pk|[caught] ...WILD guess.|c; pk:scared!look
bd|[drawing tenderly, Bangladeshi accent] He hums when he cuts mangoes. I mean... I IMAGINE.|w; *edge:bd
=saben2 papel:tarde np:480:185:happy bt:960:160:happy lk:1440:175:happy
np|[shrugging, Nepali accent] I only know the top of his head. I live upstairs.|w; *edge:np
bt|[shy, tiny] He waves. Every single morning.|c; bt:love!wave; z
lk|[matter of fact] And from below, he has very elegant ankles.|w; *edge:lk
N|Nobody spoke. The line was perfect.|w; *edge:todo
=borde papel:tarde in:960:260:happy pk:420:180:happy lk:1500:165:happy
in|[amazed] That's ME! That's really me! That's...|w; in=borde; in:love!hop; pk:love; lk:love
in|[slowly] ...the outside of me.|c; in:happy>think; z
in|[small voice] Where is the rest?|c; in:scared>sad
pk|[softly] I only ever see your left side, brother.|c; pk:sad
lk|[softly] I just know the ankles.|c; lk:sad
N|A perfect edge. And nobody knew what went in the middle.|w; *soledad; in:sad; z
#7
=pared papel:noche in:1330:225:sad
N|A kite. A cup. A tooth. Lunch.|w; *pared:0; in=borde; in:flat
in|[quiet, hurt] You all drew something YOU like.|c; in:sad; *pared:1
in|[very quiet] Nobody drew what I'M like.|c; in:sad; z
an|[tiny] We know what you're like.|w; *migas:noche; in:sad>think
=noche papel:noche it:380:180:sad us:690:180:sad er:1000:140:flat gb:1310:180:sad de:1610:180:sad
it|[ashamed] ...We should have looked.|w; it:sad; us:sad; gb:sad; de:sad; er:think
er|[standing up, old bones cracking] All right. Move.|c; er:flat>angry; *cruje
us|[worried] But you'll get SHORTER!|c; us:scared
er|[calm] I've been tall.|c; er:smug; *puerta; z
N|And Eraser did the one thing he swore he would never do.|w; *borratodo:0 || w; *borratodo:1
er|[squeaky, bossy] Again! And this time... LOOK at him!|w; *ermini; it:shock; us:shock; gb:shock; de:shock; er:angry
#8
=miran papel:blanco in:960:230:think fr:420:185:think gb:1500:185:think
N|So, for the first time, they looked.|w; *mirar; in=borde; in:think>look; fr:think; gb:think
fr|[softly] ...Oh.|c; fr:think>love; z
us|[noticing] Hey... my PAJAMAS. That's YOUR word!|w; *pone:pajama
in|[amused] You're wearing them right now.|c; in:smug
gb|[stunned] And SHAMPOO!|w; *pone:shampoo
de|[whispering] ZERO. All my numbers... none of them work without your zero.|w; *pone:cero
in|[modest] I kept it simple.|c; in:smug>happy
fr|[delighted] CHESS!|w; *pone:chess
br|[delighted, Brazilian accent] The MANGO!|w; *pone:mango
it|[gasping] The PEPPER! Everything I cook!|w; *pone:pepper
al|[panicking] NOT the pepper!|w; *nopimienta; ~burst
gb|[holding it in, small] ...I'm fine.|c; gb:squint>happy
jp|[bowing, Japanese accent] The ORIGINAL curry.|w; *pone:curry
au|[sighing] Every single nightmare.|w; *pone:bat
in|[touched] Aww.|c; in:love
N|Every country drew one thing. And all of it was him.|w; *todosdib:0 || w; *todosdib:1
=vuelve papel:fiesta in:960:255:laugh us:210:175:love gb:500:165:love it:1420:170:love de:1710:165:love
in|[overwhelmed] I'm... ME.|w; in=real; in:shock>cry; *brillo; ~burst
in|[noticing, screaming with joy] I have HANDS!|c; in:shock>laugh!cheer
in|[ecstatic, fast] I have SO many things to do with hands!|w; in:laugh!wave; *manosindia; us:laugh; gb:laugh; it:laugh; de:happy
it|[moved to tears, Italian accent] FINALLY! A conversation!|c; it:cry!cheer
de|[clearing his throat] One moment. There is still a crumb on the map.|c; *migas:mapa; de:squint!point; ~dark
=islas papel:isla in:620:240:smug de:1400:190:scared
N|And the very first thing India drew with his own hands... was them.|w; *dibislas:0; in:love!draw; de:scared
in|[gentle] One... two... Wait. How many ARE you?|c; *dibislas:1; in:think!draw
an|[tiny, thrilled] More than five hundred!|w; *dibislas:an
in|[shocked, then speeding up] Five HUND... okay. OKAY!|w; *dibislas:2; in:shock>laugh!draw; de:shock; ~speed
an|[tiny, moved] You remembered us.|w; *dibislas:an2
in|[warm] You were never a crumb. You're my best beach.|c; in:love; z
de|[very ashamed] I am sorry, crumb.|c; de:sad
an|[tiny, shouting] ISLANDS!|w; *dibislas:an2
de|[saluting] Islands.|c; de:scared>happy
N|And Eraser? He was now exactly the size of a crumb. So he moved in.|w; *retiro:0
er|[happy, relaxed] Nobody touches. Nobody breathes.|w; *retiro:1
#9
=final mapa:final
N|And so the map was finished. Better than before.|w; *fin:0
gb|[about to sneeze] Ahh... ahhhh...|w; *fin:gb; ~dark
al|[screaming] NO!|w; *fin:no; ~burst
gb|[calm] False alarm.|w; *fin:falsa
N|But one thing on this map is still wrong. Can you find it?|w; *fin:mal
`;
export const LIN=[],ESC=[];let ac=0,es=null;for(const l of RAW.trim().split('\n')){if(!l.trim())continue;if(l[0]=='#'){ac=+l.slice(1);continue}
 if(l[0]=='='){const[id,bg,...p]=l.slice(1).trim().split(/\s+/);es={n:ESC.length,id,bg,ac,p:Object.fromEntries(p.map(q=>{const[c,x,r,e]=q.split(':');return[c,{c,x:+x,r:+r,e:e||'flat'}]})),l:[]};ESC.push(es);continue}
 const i=l.indexOf('|'),j=l.indexOf('|',i+1),sp=l.slice(0,i),tx=l.slice(i+1,j).trim();const o={id:LIN.length,ac,sp,tx,cap:tx.replace(/\[[^\]]*\]\s*/g,'').trim(),sh:l.slice(j+1).split('||').map(s=>s.trim()),e:es.n};LIN.push(o);es.l.push(o.id)}
if(process.argv[1]?.endsWith('guion.mjs')){const w=LIN.reduce((a,l)=>a+l.cap.split(/\s+/).length,0);console.log('lineas',LIN.length,'palabras',w,'escenas',ESC.length);const A={};for(const l of LIN)for(const s of l.sh)for(const m of s.matchAll(/\*(\w+)(?::([\w.]+))?/g))(A[m[1]]??=new Set()).add(m[2]||'');console.log(Object.entries(A).map(([k,v])=>k+':'+[...v]).join(' | '))}
