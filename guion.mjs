// "=escena fondo pais:x[:r[:cara]] ..." abre escena (posiciones fijas). "#n" acto.
// hablante|[tono] texto|plano || plano    plano = tokens con ';'
//  w (todos) | 2 (dos que hablan) | c (primer plano del que habla) | c:fr | z (acercar despacio)
//  fr:flat>shock (cara o secuencia) ; it<l / it<r / it<u (entra) ; it>r (sale) ; us^shades (gorro) ; us!hop|shake|shiver|lean|spin|faint|jump|nod|look ; *animacion:arg ; ~efecto ; "TEXTO"
export const RAW=String.raw`
#1
=night map:atlwide us:620:150:sleep
N|Three in the morning. Everybody is asleep. So nobody sees this.|w; *slide:0 || w; *slide:in
ca|[half asleep] Did the floor just leave?|w; *slide:go; *cama
mx|[half asleep, grumpy] Go to sleep.|w; *slide:go; *cama2
N|Five thousand kilometers. He did not even roll over.|w; *slide:go; *ballena
=crash map:iber us:400:180:sleep pt:850:130:sleep gb:1150:130:sleep es:1440:130:sleep fr:1740:140:sleep
pt|[in pain] OW!|w; *choque; pt:squash!shake; es:shock!jump; fr:flat; gb:shock
fr|[flat, half asleep] Non.|c; fr:sleep>flat>sleep
=wake map:usa us:960:290:sleep
us|[yawning, happy] Good morning, Canada.|w; us:sleep>sleepy>happy; *amanece
=wake2 map:iber us:620:250:happy pt:1340:250:happy
pt|[cheerful] Bom dia!|c; pt<u
us|[confused] Canada... you sound different.|c; us:happy>think>shock; us!lean
pt|[friendly] I am not Canada. I am Portugal.|2; us:think>shock
us|[laughing nervously] Portugal! What are you doing in America?|2; us:laugh>scared
pt|[offended] What is America doing on my BEACH?|c; pt:angry!shake; *sombrilla
us|[small voice] Your... beach?|c; us:shock>scared
=who map:iber us:330:215:scared gb:760:190:flat fr:1180:200:flat de:1590:190:flat
fr|[bored] Non.|c; fr<r; fr:flat
us|[panicking] Who is THAT?|2; us:shock!shake
gb|[weary, sighing] Oh, you have got to be joking.|c; gb<u; gb:flat>angry
us|[horrified] Is that... Britain?|2; us:shock>scared
gb|[bitter, posh] Two hundred and fifty years. I had two hundred and fifty lovely, quiet years.|c; gb:smug>sad>angry; *calendario
us|[screaming] WHERE AM I?|c; us:shock!shake; ~burst || w; *revela
de|[strict] You parked crooked.|w; de<r; de:think>angry; *regla
us|[defensive] I was ASLEEP!|c; us:angry>scared
#2
=dock1 map:carolina pt:1330:210:squash us:560:230:happy
N|North Carolina is now sitting on Portugal.|w; *estado:NC; pt:squash>scared
pt|[muffled, strained] He is so HEAVY.|c; *peso; pt:squash>sad; pt!shiver
us|[hurt] It's big bones.|c; *peso; us:sad>smug; pt:squash
=dock2 map:boston fr:1380:220:flat us:520:220:happy
N|Boston is kissing France.|w; *estado:MA; *beso; fr:flat>shock
fr|[disgusted] Non.|c; fr:shock>angry
=dock3 map:maine ie:620:190:happy gb:1350:200:flat
N|And Maine slid right in between Ireland and Britain.|w; *estado:ME; ie:shock>happy
ie|[relieved, Irish accent] Oh, thank God. Somebody finally put something between us.|c; ie:happy>laugh
gb|[dry] Likewise.|c; gb:flat>smug
=liberty map:nyc li:560:300:flat fr:1460:220:flat
N|And for the first time since eighteen eighty-six, the Statue of Liberty is looking straight at France.|w; *estado:NY; *estatua:sube || c:li; *estatua:mira; li:flat>shock
li|[emotional, trembling female voice] ...Dad?|c; *estatua:mira; li:sad>love
fr|[caught off guard] Non.|c; fr:shock>flat
fr|[softly] ...You look well.|c; fr:flat>sad>happy
=florida map:florida ma:1400:230:flat us:540:220:happy
ma|[suspicious, Moroccan accent] What is this thing touching me?|2; *estado:FL; ma:think>flat>think
us|[proud] That's Florida!|2; us:happy; *caiman:entra; ma:think>shock
ma|[alarmed] It has TEETH.|c; *caiman:muerde; ma:shock>scared!jump
us|[casual] Yeah, those come with it.|c; us:smug
ma|[firm] Take it back.|c; ma:angry; *caiman:muerde
us|[cheerful] No refunds!|2; us:laugh; ma:angry>flat; *caiman:abrazo
=oven map:usa us:960:280:think
us|[uneasy] Huh. I feel like I forgot something.|w; us:think>look
=alaska map:alaska ak:960:190:shock
ak|[small, distant voice] Guys? ... Guys?|w; ak:think>scared; *viento
=oven2 map:usa us:960:280:think
us|[shrugging it off] Probably the oven.|w; *idea:horno; us:think>happy
=hole map:hole ca:960:170:happy mx:960:170:happy
ca|[cheerful] Morning, neighbor! ...Neighbor?|c; *hueco:arriba; ca:happy>think>shock
mx|[shouting from far away] Hola?|c; *hueco:abajo; mx:think; *megafono
ca|[startled] Who said that?|c; *hueco:arriba; ca:shock!look
mx|[shouting] Me! Mexico!|w; *hueco:los2; mx:happy!hop; ca:shock
ca|[amazed] You're REAL? He told me you were a restaurant!|w; *hueco:los2; *idea:restaurante; ca:shock>happy!hop
mx|[insulted] He told me you were a hockey team!|c; *hueco:abajo; *idea:hockey; mx:angry>laugh
ca|[giggling] So... where did he go?|c; *hueco:arriba; ca:happy>think
mx|[hushed, urgent] Don't ask. Don't say his name. Just enjoy it.|c; *hueco:abajo; mx:scared>smug; *tumbona
ca|[realizing, thrilled] Wait. I have a beach. I HAVE A BEACH!|c; *hueco:arriba; ca:shock>laugh!hop; *playaca || w; *playaca:corre
mx|[calling] Is the water warm?|c; *hueco:abajo; mx:happy; *tumbona
ca|[teeth chattering] It's lovely, eh!|c; *playaca:hielo; ca:cold!shiver
#3
=chat map:eu it:170:150:flat de:490:150:flat es:1430:150:flat fr:1750:150:flat pt:960:190:squash gb:400:190:flat us:960:200:happy
it|[annoyed, Italian accent] Who added America to the group?|w; *chat; it:angry || c; *chat; it:angry>furious
pt|[strained, from below] He is ON me! I had to!|w; *chat:pt; pt:squash>scared
gb|[polite but cold] Could you... move?|2; *chat:gb; gb:smug>happy>flat
us|[helpful] Sure! How?|2; *chat:us; us:laugh>happy
de|[slow] ...We did not plan for this question.|c; *chat:de; de:smug>flat>scared
fr|[resigned] So. He stays.|c; *chat:fr; fr:flat>sad
=party map:eu us:960:270:love pt:330:150:squash es:620:150:flat fr:1310:150:flat de:1600:150:flat
us|[thrilled] We're NEIGHBORS! Show me everything! I want to see EVERYTHING!|w; us:love!hop; ~burst; es:shock; fr:scared; de:flat
pt|[lighting up] Everything? Come. You will never want to leave.|c; pt:think>happy>smug
us|[cheerful] I physically can't!|c; us:laugh
=turno1 map:eu us:960:250:love es:330:160:flat it:620:160:flat de:1310:160:flat gb:1600:160:flat
es|[competitive] Why does Portugal go first?|w; es:think>angry; us:happy
it|[dismissive] Fine. Let him start with the appetizer.|c; *idea:aperitivo; it:flat>smug
#4
=lisboa bg:lisbon_hill us:560:230:happy pt:1180:215:happy
pt|[proud] This is Lisbon.|w; pt:smug
us|[looking up] Who broke the street?|2; *cuesta:mira; us:think>shock
pt|[patient] That is a hill.|c; *cuesta:mira; pt:happy>flat; us:shock
us|[panting already] Where's the elevator?|2; us:scared>dead!lean; *cuesta
pt|[sweet] You ARE the elevator.|c; pt:smug; *piernas
=tram bg:lisbon_hill us:520:220:happy pt:1420:205:smug
us|[delighted gasp] A TOY TRAIN!|w; *tranvia:entra; us:love!hop
pt|[offended] It is from the nineteen thirties. It is the tram.|c; pt:angry>smug; *tranvia:para
us|[amazed] And it still WORKS?|w; *tranvia:sale; us:shock>love
=pastel bg:pastry_shop us:600:235:think pt:1330:215:happy
pt|[reverent] Now. Pastel de nata. Eat.|2; *pastel:uno; pt:happy>smug
us|[chewing, then silent]  Mm.|c; *pastel:come; us:think>shock>love
us|[very serious] How many of these do you have?|c; us:love>flat
pt|[proud] Forty.|c; *pastel:bandeja; pt:smug
us|[mouth full] How many do you have now?|2; *pastel:vacio; us:happy; pt:smug>shock
pt|[faint] ...Zero.|c; pt:shock>sad
=fado bg:fado_tavern us:560:225:happy pt:1300:225:sad
pt|[solemn] And now, our national music. It is called fado. It is about being sad.|2; *guitarra; pt:sad; *focos
us|[whispering] Who's sad?|c; us:think
pt|[passionate] Everybody! It is BEAUTIFUL!|c; *guitarra; pt:cry>love; *focos
us|[sobbing] I miss my TRUCK!|c; us:sad>cry; *camion
pt|[deeply moved] YES! That! THAT is fado!|2; *guitarra; pt:love!hop; us:cry
=azores map:azores us:560:240:happy pt:1350:215:think
pt|[polite, worried] Small question. Have you seen my islands?|2; pt:think>sad; us:happy>think
pt|[explaining] The Azores. Nine of them. Green. They were right behind you.|c; *azores:antes; pt:sad
us|[slowly] Are they... pointy?|c; us:think>scared!lean
us|[guilty] Because there's something poking me in Missouri.|w; *azores:clavadas; us:scared>squint; pt:shock
pt|[horrified] My GRANDMOTHER lives there!|c; *idea:abuela; pt:shock!shake; ~burst
us|[trying to help] She lives in Missouri now.|c; *azores:abuela; us:scared>happy
=hueco2 map:hole ca:960:170:happy mx:960:170:smug
mx|[salesman voice] Beachfront property! Very new! Nobody has EVER lived here!|c; *hueco:abajo; mx:smug!hop; *cartelventa
ca|[interested] How much?|c; *hueco:arriba; ca:think
mx|[sly] For you? One hockey team.|c; *hueco:abajo; mx:wink; *cartelventa
ca|[thinking about it far too long] ...Which one?|c; *hueco:arriba; ca:think>scared>think
#5
=plaza bg:spain_plaza_night us:560:230:happy es:1240:220:smug
es|[warm, confident, Spanish accent] Dinner!|w; es:happy; *farolillos
us|[confused] It's ten p.m.|c; us:think; *reloj22
es|[apologetic] I know. We are early.|c; es:flat>smug
us|[alarmed] Why is that BABY awake?|w; *bebe; us:shock
es|[casual] He is on dessert.|w; *bebe:postre; es:happy
=tapas bg:tapas_bar us:600:230:happy es:1320:215:smug
us|[disappointed] It's so small. Where's the rest?|2; *tapas:1; us:happy>sad
es|[smiling] Coming.|c; es:smug>wink
us|[overwhelmed] Okay. Okay! That's enough! Where do they keep COMING from?|w; *tapas:40; us:happy>shock>scared; ~burst
es|[cheerful] And that was the first bar.|c; *tapas:monte; es:happy
us|[weak] How many bars are there?|c; *tapas:monte; us:dead
es|[delighted] Yes.|c; *tapas:monte; es:laugh
=siesta bg:spain_patio us:640:230:flat es:1300:215:sleepy
es|[yawning] And now, siesta.|2; es:sleepy; *persiana
us|[businesslike] It's three in the afternoon. I have meetings.|c; us:flat>angry; *reloj15
es|[soothing] Not anymore.|2; es:smug>sleepy; *hamaca
us|[resisting] I can't just fall asleep at work!|c; us:angry>sleepy>sleep; *hamaca
es|[impressed whisper] Wow. He is a natural.|c; *hamaca; us:sleep; es:shock>love
=tomate bg:tomato_street us:580:230:happy es:1280:215:smug
us|[suspicious] Why are we wearing white?|2; us^blanco; es^blanco; us:think; es:smug; *blanco
es|[too innocent] No reason.|c; es^blanco; es:happy>smug; *blanco
us|[shouting, thrilled] WHO STARTED THIS?|w; *tomates; us^blanco; es^blanco; us:shock>laugh!hop; es:laugh!hop
es|[shouting over the chaos] Nobody knows! It was nineteen forty-five!|c; *tomates; es^blanco; es:laugh
us|[yelling, ecstatic] BEST! SALAD! EVER!|c; *tomates; us^blanco; us:laugh!shake; ~burst
=futbol bg:football_stadium us:560:225:happy es:1290:215:happy
us|[ecstatic] FOOTBALL! I know this one!|w; *idea:futam; us:love!hop; es:laugh!hop
us|[confused] Wait. Why is he kicking it?|2; *balon:rueda; us:think; es:happy
es|[patient] Because it is FOOT. BALL.|c; es:flat; *balon:toque
us|[waiting] And what's the score?|c; *marcador:41; us:happy
es|[on the edge of his seat] Zero, zero.|c; *marcador:58; es:love!shiver
us|[checking his watch] How long have we been here?|c; *marcador:77; us:think>flat
es|[trembling] Two hours. It is the best game of my LIFE.|c; *marcador:90; es:cry>love
us|[bored] So when does somebody score?|c; *marcador:108; us:sleepy
es|[screaming, endless] GOOOOOOOOOOOOL!|w; *balon:gol; es:laugh!jump; us:shock>laugh!jump; ~burst; *confeti
us|[sobbing with joy] I UNDERSTAND IT NOW!|c; us:cry!hop; *confeti
#6
=cafe bg:paris_cafe us:560:230:happy fr:1320:215:flat
us|[friendly] Water, please. With ice.|2; *mesa; fr^waiter; us:happy; fr:flat
fr|[scandalized, French accent] With... what?|c; fr^waiter; fr:flat>shock; ~dark
us|[innocent] And a free refill!|2; *mesa; fr^waiter; us:happy; fr:shock>dead!faint
us|[cautious] Okay. How much is the water?|c; *mesa; fr^waiter; us:think
fr|[smooth] Four euros.|c; fr^waiter; fr:smug; *ticket:4
us|[desperate] And the bathroom?|c; fr^waiter; us:squint!shiver; *piernascruz
fr|[even smoother] One euro.|c; fr^waiter; fr:smug; *ticket:1
us|[doing the math] So you charge me to put it in... AND to take it out?|2; fr^waiter; us:think>shock; *tuberia
fr|[deeply satisfied] Oui.|c; fr^waiter; fr:smug>happy; ~brillo
us|[pointing] He said YES! Did you hear that? He said YES!|w; fr^waiter; us:laugh!hop; fr:happy>flat; *confeti
=queso bg:cheese_cellar us:540:225:happy fr:1330:215:smug
fr|[proud] I have more than a thousand cheeses.|w; *quesos; fr:smug; us:shock
fr|[intimate] This one is from my village. This one is from the next village. We do not speak.|c; *quesos:2; fr:love>angry
us|[sniffing] This one's moving.|2; *quesos:vivo; us:think>scared; fr:happy
fr|[gently] That is Gérard. He is not for sale.|c; *quesos:gerard; fr:love
us|[hopeful] Do you have the orange one? In the can?|c; us:happy; *spray
fr|[losing his breath] In the... CAN?|c; *idea:lata; fr:shock>dead!faint; ~dark
=huelga bg:paris_street us:560:230:happy fr:1300:215:flat
us|[looking around] Where IS everybody?|w; *papelvuela; us:think!look
fr|[simply] Strike.|c; fr:flat; *pancarta
us|[concerned] Against what?|c; us:think
fr|[shrugging] We vote on that tomorrow.|c; fr:flat>smug; *pancarta:blanco
=torre bg:paris_eiffel us:560:230:love fr:1300:215:smug
fr|[majestic] And this... is the Tower.|w; fr:smug; ~brillo; *torre
us|[excited] Oh, I have one of those!|2; *idea:torre; us:happy!hop; fr:smug>flat
fr|[very quietly] You have... what?|c; fr:flat>shock>angry; ~dark; z
us|[realizing, backing away] Nothing!|c; us:scared; us>l
=rotonda bg:paris_street us:600:220:happy fr:1180:205:smug
us|[driving, confused] How do I get out of this circle?|w; *rotonda:1; us:think>scared; fr:smug
fr|[relaxed] The third exit.|c; *rotonda:1; fr:smug
us|[dizzy] That was the third exit. Nine times!|c; *rotonda:2; us:squint>dead; ~speed
fr|[lighting up] Ah, yes. You live here now.|c; *rotonda:3; fr:happy
#7
=lluvia bg:london_street us:560:230:cold gb:1290:215:smug
gb|[proud, posh] Welcome to summer.|w; *lluvia; *paraguas; gb:smug; us:cold
us|[shivering] This is SUMMER?|c; *lluvia; us:cold!shiver
gb|[honest] It was. Tuesday.|c; *lluvia; *paraguas; gb:flat>sad
=cola bg:london_street us:600:210:think gb:1160:200:smug
us|[whispering] What is this line for?|w; *cola; us:think!look
gb|[whispering back] No idea. Lovely queue, though.|2; *cola; gb:love
=izquierda bg:england_road us:600:220:happy gb:1180:205:scared
us|[driving, screaming] WHY IS EVERYBODY ON THE WRONG SIDE?|w; *coche:izq; us:shock!shake; gb:scared!shake
gb|[gripping the seat] YOU are on the wrong side! You have been since seventeen seventy-six!|c; *coche:izq; gb:angry!shake
=castillo bg:english_castle us:560:225:love gb:1290:215:smug
gb|[lofty] This castle is nine hundred years old.|w; gb:smug; *bandera
us|[pulling out his wallet] How much?|c; us:happy; *cartera
gb|[sharp] It is not for SALE.|c; gb:angry
us|[bargaining] What about the bridge?|c; us:think>smug; *cartera; *idea:puente
gb|[deeply ashamed] You already bought the bridge. In nineteen sixty-eight.|c; gb:sad>flat; *puente
us|[delighted] I did? Where'd I put it?|c; us:shock>laugh
gb|[closing his eyes] ...Arizona.|c; gb:dead; *puente:desierto
=pub bg:irish_pub us:660:220:happy ie:1240:215:happy
ie|[cheerful, Irish accent] Just the one drink!|2; ie:happy; *jarras:1; us:happy
ie|[singing happily] And another song for the big fella!|w; *jarras:fiesta; ie:laugh!hop; us:laugh!hop
us|[hoarse, squinting at daylight] You said... ONE.|c; *jarras:dia; us:dead>squint
ie|[still perfectly fresh] I did, aye. I never said one what.|c; ie:happy>wink; *jarras:dia
=soccer bg:england_road us:620:220:happy gb:1260:210:flat
us|[friendly] Hey, want to play some soccer?|2; *balon:rueda; us:happy; gb:flat>angry
gb|[deadly quiet] What did you call it?|c; gb:angry; ~dark; z
us|[helpful] Soccer. You guys invented the word.|c; us:happy; *balon:libro
gb|[looking away] We do not talk about that.|c; gb:scared>flat!look
#8
=espresso bg:italian_cafe us:600:230:happy it:1320:215:smug
it|[proud, Italian accent] Coffee.|2; *taza; it:smug; us:happy>think
us|[peering into the cup] Is this a sample?|c; *taza:lupa; us:think
it|[warning] Slowly, eh? Slowly...|c; *taza; it:scared; us:happy
us|[talking extremely fast] Oh I like that I like that a lot can I get a big one I can hear COLORS!|c; *taza:turbo; us:shock!shiver; ~speed
it|[sighing] He drank it like water.|c; it:flat>sad; *taza:turbo2
=capu bg:italian_cafe us:600:230:happy it:1320:215:flat
us|[sunny] And a cappuccino, please!|2; *idea:capuchino; us:happy; it:flat
it|[ice cold] It is eleven oh one.|c; it:flat>angry; *reloj1101; ~dark
us|[whispering] ...Is that bad?|c; us:scared
=cocina bg:italian_kitchen us:600:230:happy it:1320:215:happy
it|[affectionate] In my kitchen, we cook with love.|w; *olla; it:love; us:happy
us|[helpful] The spaghetti doesn't fit, so I'll just...|2; *espagueti:dobla; us:happy; it:love>scared
it|[dead silent, then shattered] Did you hear that? My grandmother felt that. In her GRAVE.|c; *espagueti:roto; it:shock>cry; ~dark
us|[offering] I brought pizza!|c; us:happy; *pizza:caja
it|[gasping in horror] Is that... PINEAPPLE?|c; *pizza:abre; it:shock>dead!faint; ~burst
us|[panicking] That was CANADA! Canada invented that!|c; *idea:pizza; us:scared!shake
ca|[from across the ocean] Sorry!|w; *canadaventana; us:scared
=pisa bg:pisa_field us:560:230:think it:1380:205:smug
us|[squinting] Your tower's crooked.|w; *pisa:torcida; us:think!lean
it|[proud] Yes! For eight hundred years!|c; it:smug; *pisa:torcida
us|[rolling up his sleeves] I got it.|w; *pisa:empuja; us:happy; it:smug>shock
it|[screaming] NO! NO NO NO! PUT IT BACK!|c; *pisa:recta; it:shock!shake; ~burst
us|[straining, disappointed] Fine. But it looked great.|w; *pisa:vuelve; us:sad>flat; it:scared>happy
=hueco3 map:hole ca:960:170:happy mx:960:170:happy
ca|[relaxed] You know what? It's quiet.|c; *hueco:arriba; ca:happy; *tumbona:ca
mx|[sipping a drink] So quiet.|c; *hueco:abajo; mx:smug; *tumbona
ca|[long pause] ...Too quiet?|c; *hueco:arriba; ca:think>sad
mx|[quickly] No. Drink your coconut.|c; *hueco:abajo; mx:scared>smug; *tumbona
=grecia bg:greek_temple us:560:225:happy gr:1310:210:smug
gr|[ancient, proud, Greek accent] Behold.|w; gr:smug; ~brillo
us|[sympathetic] Oh no. What happened to the roof?|2; us:shock>sad; gr:smug>flat
gr|[offended] It is two thousand, five hundred years old!|c; gr:angry; *columna
us|[impressed, calculating] So it's out of warranty.|c; *idea:garantia; us:think
gr|[slowly] We invented democracy. Theater. The Olympics.|c; gr:smug; *antorcha
us|[sincere] And the yogurt!|c; us:love; *yogur
gr|[pause, then giving up] ...And the yogurt.|c; gr:flat>sad; *yogur
#9
=alemania bg:german_street us:560:230:happy de:1300:215:flat
us|[friendly] Hey! How are you?|2; us:happy; de:flat
de|[sincere, German accent] My back hurts since Monday. My neighbor parks badly. And I have doubts about my carpet.|c; de:flat>sad>angry; *nubes || w; *nubes; us:happy>scared>dead
us|[trapped] I was just... saying hi.|c; us:scared>dead
de|[confused] Then say hi.|c; de:think>flat
=bins bg:german_backyard us:520:220:happy de:1400:210:smug
de|[with deep emotion] These are my bins.|w; *bins; de:love
us|[impressed] That's a lot of colors.|c; *bins; us:shock
de|[testing him] You have one bottle. Which bin?|2; *bins:botella; de:smug; us:scared
us|[sweating] ...The... yellow?|c; *bins:duda; us:scared!shiver
de|[grave] The bottle goes back to the STORE.|c; *bins:alarma; de:angry; ~burst
us|[outraged] Then WHY are there FIVE BINS?|w; *bins:alarma; us:angry!hop; de:flat
=autobahn bg:autobahn us:600:220:love de:1180:205:smug
us|[gripping the wheel] How fast can I go?|c; *coche:der; us:happy
de|[calmly] Yes.|c; *coche:der; de:smug
us|[screaming with joy] I LOVE GERMANYYYYY!|w; *coche:turbo; us:laugh!shake; de:smug; ~speed
=holanda bg:amsterdam_canal us:620:225:happy nl:1330:205:happy
us|[charmed] Aww, look at the little street with the red floor!|w; *carril; us:love; nl:happy>shock
nl|[panicking, Dutch accent] Do NOT stand there.|c; *carril; nl:scared!shake
us|[calm] Why? There's no cars.|c; *carril; us:happy
nl|[bracing] It is not the cars.|c; *carril; nl:scared; *bicis:timbre
us|[getting run over by a thousand bicycles] AAAAH! OW! SORRY! OW!|w; *carril; *bicis:mil; us:shock!spin; nl:dead; ~speed
us|[flattened, weak] ...Was that the army?|c; *carril; us:dead; *bicis:huella
nl|[checking the time] That was Tuesday.|c; *carril; nl:flat>smug; *bicis:huella
=domingo bg:german_street us:620:225:happy de:1500:200:shock
us|[opening a bag of chips] What a day.|c; *patatas:abre; us:happy
de|[urgent whisper] It is SUNDAY.|c; de:shock>angry; *silencio
us|[whispering] Sorry.|c; *patatas:lento; us:scared
us|[the quietest whisper] ...Crunch.|c; *patatas:crunch; us:scared>squint
=estacion bg:german_station us:560:225:happy de:1320:215:smug
de|[proud] And of course, German trains are always on time.|w; *panel:bien; de:smug
us|[reading the board] It says two hours late.|c; *panel:tarde; us:think
de|[staring into the distance] We do not talk about the train.|c; de:flat>dead; *panel:tarde
=agosto map:euempty us:960:200:happy
us|[cheerful] Morning, everybody!|w; us:happy
us|[echoing] ...Everybody?|w; *cerrado; us:think>scared!look
=telefono bg:beach_south fr:960:250:flat
us|[on the phone, worried] France! Where ARE you?|w; *telefono; fr^shades; fr:flat
fr|[deeply relaxed] The beach.|c; *playafr; fr^shades; fr:happy
us|[on the phone] Until WHEN?|w; *telefono; fr^shades; fr:smug
fr|[as if it were obvious] September.|c; *playafr; *idea:septiembre; fr^shades; fr:smug
=playa bg:beach_south us:600:225:scared es:1290:215:sleep
us|[stiff, nervous] Okay. I'm on vacation. What do I do?|2; us:scared!shiver; es^shades; es:sleep; *tumbonas
es|[without moving] Nothing.|c; es^shades; es:sleep; *tumbonas
us|[whispering] For how long?|c; es^shades; us:squint; *tumbonas
es|[soothing] Shhhh.|c; es^shades; es:happy>sleep; *tumbonas
us|[desperate whisper] Can I check ONE email?|c; us:scared!shiver; *correo
es|[sitting up, furious] NO!|c; es:furious!jump; ~burst; *correo:rompe
us|[slowly melting into bliss] Oh. ...Ohhh. This is GOOD.|c; us:shock>happy>love; us^shades; *tumbonas
=eurovision bg:eurovision_stage us:800:215:happy de:290:165:flat gb:1660:165:smug au:1260:185:happy
us|[announcing] I am entering Eurovision!|w; us^star; us:love; *focos
de|[precise] You are not European.|c; de:flat
au|[cheerful, Australian accent] G'day!|w; au<u; au:happy; us:shock; de:flat; *focos
us|[pointing, outraged] Then why is HE here?|c; us^star; us:angry
de|[honestly lost] Nobody knows. He just comes.|c; de:think>sad
us|[singing horribly, dramatic] FREEEEEDOOOOOM!|w; us^star; us:laugh; *focos; *aguila; ~burst; de:squint; gb:shock
N|Zero points.|w; *cero; us^star; us:happy>sad; gb:flat
gb|[suddenly warm] Zero? Oh, welcome to the club, son.|2; *cero; us^star; gb:happy; us:sad>love
#10
=turno map:eu us:960:270:love fr:330:160:flat it:620:160:flat de:1310:160:flat gb:1600:160:flat
us|[trembling with excitement] Okay. Okay okay okay. MY turn.|w; us:love!shiver; fr:flat>scared; it:scared; gb:dead
=diner bg:us_diner us:960:225:smug fr:330:170:flat gb:620:170:flat it:1330:170:flat de:1610:170:flat
us|[waiter voice] Small, medium or large?|w; *idea:tallas; us:happy
fr|[elegant] Small.|c; fr:smug
gb|[faint] That is a bathtub.|w; *vaso:cubo; gb:shock; fr:shock; it:shock; us:happy
us|[casual] And when it's empty, you get another one. Free.|c; *vaso:rellena; us:smug
fr|[whispering, shaken] Free?|c; fr:shock>think
fr|[voice breaking] ...Forever?|c; fr:think>love>cry; z
us|[tenderly] Forever, buddy.|2; us:love; fr:cry
=tienda bg:us_megastore us:960:220:happy es:330:180:shock it:620:180:shock fr:1330:180:flat de:1610:180:shock
es|[echoing, overwhelmed] Hello? ... Hello?|w; *eco; es:shock!look
us|[proud] This is where I get milk.|w; *idea:leche; us:smug
de|[studying a map] Milk is in aisle ninety-four.|c; *mapatienda; de:think>love
es|[zooming past] THIS IS THE BEST STREET IN AMERICA!|w; *carrito; es:laugh; us:laugh; ~speed
it|[slowly, in terror] There is cheese... in a can.|c; *spray:lata; it:shock>cry
us|[offering] Try it, France.|2; *spray:ofrece; us:happy; fr:angry
fr|[refusing] Non. Non, non! ...Mmm! Oh la la!|c; *spray:prueba; fr:angry>flat>shock>love
it|[betrayed] FRANCE!|c; it:furious!shake; ~burst
fr|[ashamed, mouth full] Tell NO one.|c; *spray:abraza; fr:scared>love
=caja bg:us_megastore us:960:215:happy de:330:180:think es:620:180:flat gb:1330:180:flat it:1610:180:flat
de|[holding a receipt, disturbed] The sign said four ninety-nine.|w; *recibo; de:think; us:happy
us|[cheerful] Plus tax!|c; us:happy
de|[reasonable] And how much is the tax?|c; de:think; *recibo
us|[laughing] Nobody knows!|c; us:laugh
de|[sitting down] I need a minute.|c; de:dead; ~dark
us|[turning a screen around] And it's just gonna ask you a question.|w; *propina; us:smug; gb:scared; es:scared
gb|[reading, horrified] Twenty percent? I carried it MYSELF!|c; *propina; gb:shock>angry
=bus bg:us_suburb us:960:215:happy gb:330:180:shock es:620:180:shock de:1330:180:shock it:1610:180:shock
gb|[gasping] Is that... the YELLOW BUS?|w; *bus:entra; gb:shock>love
us|[puzzled] ...The school bus?|c; us:think; *bus:fondo
es|[screaming like a fan] IT'S REAL! IT'S REAL!|w; *bus:fotos; es:love!hop; it:love!hop; gb:love!hop; de:love!hop
de|[losing all control] AND THE RED CUPS?|c; *vasorojo; de:love!shake
us|[handing one over, confused] That's... just a cup.|2; *vasorojo:da; us:think; de:love>cry
de|[sobbing with joy] It is JUST like the MOVIES!|c; *vasorojo:tiene; de:cry
=drive bg:us_drive_thru us:430:200:happy de:930:190:think fr:1430:190:flat
de|[fascinated] So the food comes out of the wall. Into the car.|w; *ventanilla; de:think>love
us|[listing casually] Yep. Food. Coffee. Money. Medicine. Weddings.|c; *ventanilla:cinta; us:smug
fr|[stunned] WEDDINGS?|c; *idea:anillos; fr:shock
=viaje bg:us_desert_road us:620:215:happy it:1000:190:happy es:1290:185:sleepy
it|[excited] Are we close to Los Angeles?|w; *coche:viaje; it:happy; us:happy
us|[sunny] Super close!|c; *coche:viaje; us:happy
it|[hopeful] How many minutes?|c; *coche:viaje; it:think
us|[humming] Four days.|c; *coche:viaje; us:smug; es:shock
es|[staring out the window] I have crossed four COUNTRIES in less time than this PARKING LOT.|c; *coche:viaje; es:dead
=vegas bg:las_vegas us:560:225:happy fr:1300:215:flat
us|[bracing himself] Okay. Don't be mad.|2; us:scared; fr:flat
fr|[seeing it] ...|w; *torrevegas; fr:flat>shock>furious; us:scared; z
fr|[dangerously calm] It is half the size.|c; fr:angry; *torrevegas
us|[hopeful] It's got air conditioning.|c; us:scared>happy; *torrevegas
fr|[long pause] ...Show me.|c; *torrevegas; fr:angry>think>flat
=kevin bg:us_prairie us:960:220:happy gb:330:180:scared es:620:180:scared de:1330:180:scared it:1610:180:scared
es|[terrified] WHAT is THAT?|w; *kevin:lejos; es:shock!shiver; gb:scared; de:scared; it:scared
us|[fondly] Oh, that's Kevin.|c; us:happy; *kevin:lejos
gb|[outraged] You NAMED it?|c; *idea:kevin; gb:shock
us|[explaining] He's a tornado. I get about a thousand a year. They can't ALL be special.|w; *kevin:cerca; us:smug
de|[devastated] He took my BIN!|w; *kevin:roba; de:cry!shake; us:happy
us|[calling like a dog owner] Kevin! Drop it! DROP IT! ... Good boy.|w; *kevin:suelta; us:angry>happy; de:cry>love
=canyon bg:grand_canyon us:960:200:happy gb:330:170:flat es:620:170:flat fr:1330:170:flat it:1610:170:flat
us|[quietly, for once] And... this is my favorite.|w; us:happy>sad; *atardecer
it|[whispering] Who built it?|c; it:shock>love; *atardecer
us|[soft] Nobody. A river. It just took its time.|c; us:happy; *atardecer; z
fr|[very softly] ...Oui.|c; fr:love; *atardecer
=casa bg:us_living_room us:960:200:think fr:330:185:sleep it:640:190:sleep es:1300:190:sleep gb:1620:180:sleep
us|[whispering, confused] Guys? It's been three weeks.|w; *aire; us:think>scared
it|[shushing] Shhh. It is twenty degrees in here.|c; *aire; it:sleepy>happy
fr|[dreamy] I live here now.|c; fr^blanket; *cubo; fr:sleepy>love
us|[moved] ...They LIKE me.|c; *aire; us:shock>love>cry; it:sleep; fr:sleep; z
=fiesta bg:us_backyard us:960:215:happy fr:330:175:happy it:620:175:happy de:1310:175:happy gb:1600:175:happy
us|[raising a cup] To the best neighbors in the WORLD!|w; *vasorojo:brindis; us:love; fr:happy; it:laugh; de:love; gb:happy
gb|[checking the date] It is the fourth of July.|c; *idea:julio; gb:think>flat
us|[delighted] You came to my BIRTHDAY!|c; us:love!hop; *artificio
gb|[through his teeth] I hate it here. ...Is there more cake?|c; gb:angry>sad>happy; *tarta
#11
=frio map:gulf gb:1290:190:think pt:690:180:think
gb|[uneasy] Is anybody else... chilly?|2; gb:think>cold; *nievepoca
pt|[alarmed] It is SNOWING. In LISBON.|c; pt:shock>cold!shiver; ~snow
gb|[grave] My tea. It is a solid.|c; *tehielo; gb:sad; ~snow
es|[whimpering] There is ice on my siesta.|w; *siestahielo; ~snow
N|Turns out, Europe has a heater. It's a warm river in the ocean, called the Gulf Stream. And somebody parked on it.|w; *golfo:0 || w; *golfo:1 || w; *golfo:2
=sentado map:usasnow us:960:290:happy
us|[comfortable] Huh. Nice. Feels like Minnesota.|w; us:happy; ~snow; *chocolate
us|[noticing] ... What?|w; us:happy>scared; ~snow; *miradas
it|[shouting] It is YOU! Your BUTT is on the HEATER!|w; *miradas; us:shock; ~snow; ~burst
us|[helpful] I can scoot over!|c; us:happy; ~snow
pt|[in pain] OW! OW! OW!|w; *aprieta; ~snow
=carton map:holesea ca:600:200:flat mx:1320:200:flat
ca|[awkward] So. You like... hockey?|w; *barca; *idea:hockey; ca:happy; mx:flat
mx|[awkward] You like... forty degrees?|w; *barca; *idea:termometro; mx:happy; ca:squint
ca|[sad] He was kind of the thing we had in common.|c; *barca; *idea:usa; ca:sad
mx|[overwhelmed] I have so. Many. AVOCADOS.|w; *aguacates; mx:dead
ca|[shy] So I made this.|w; *carton:saca; ca:happy
mx|[tearing up] It looks just like him.|c; *carton:cerca; mx:think>cry
ca|[screaming] NOOO!|w; *carton:vuela; ca:shock!shake; mx:cry
=reunion map:eusnow de:960:190:flat it:560:165:cold fr:1360:165:cold gb:230:155:cold es:1690:155:cold
de|[official] I have a plan. It has ninety-four steps.|w; *mesareunion; *pergamino; de:smug; ~snow
it|[eager] We cut a hole in him!|w; *mesareunion; *sierra; it:laugh; ~snow
es|[quietly] Or... he could go home.|c; es:sad; ~snow; *mesareunion; *idea:casa
it|[realizing] ...No more refills.|c; it:sad; ~snow; *mesareunion; *idea:refill
fr|[barely audible] ...No more can.|c; fr:cry; ~snow; z; *mesareunion; *idea:lata
us|[softly] It's okay, guys. I'll go.|w; *asoma; us:sad; fr:cry; it:sad; ~snow
#12
=adios map:eusnow us:620:230:sad fr:1330:210:flat
fr|[quietly] Here. For the road.|2; *baguette; fr:sad; us:sad>shock; ~snow
us|[sniffling] How much?|c; us:sad; *baguette:tiene; ~snow
fr|[struggling to say it] It is... FREE.|c; fr:flat>cry; ~snow; z
=adios2 map:eusnow us:620:230:sad de:1330:210:flat
de|[choking up] One last question. The bottle?|2; *bins:botella2; de:sad; us:sad; ~snow
us|[gently] ...Back to the store.|c; *idea:botellatienda; us:happy; ~snow
de|[crying] HE KNOWS!|c; de:cry!shake; ~snow; ~burst
=adios3 map:eusnow gb:1330:210:smug us:620:230:sad li:1000:180:sad fr:1640:200:cry
gb|[pretending not to care] Well. Good riddance. Did you pack a sweater?|c; gb:smug>sad>cry; *bufanda; ~snow
li|[tearful] Bye, Dad.|c; *estatua:adios; li:cry; ~snow
fr|[from off screen, sobbing] NON!|w; fr<r; *franon; *estatua:adios; fr:cry; us:sad; gb:cry; ~snow
=empuja map:iber us:420:200:happy pt:1060:120:angry es:1310:130:angry fr:1450:125:angry de:1620:125:angry it:1740:120:angry
es|[straining] Everybody! PUSH!|w; *empuja:0; pt:angry!shake; es:angry!shake; fr:angry!shake; de:angry!shake; it:angry!shake
lu|[tiny, high, straining voice] I'm HELPING!|c; *luxemburgo; lu:angry!shake
us|[apologetic] I did have a lot of tapas.|c; *idea:tapas; us:scared>smug
us|[shouting heroically] KEVIN!|c; us:happy!jump; ~burst; *silbato
us|[whooping] WOOOOO-HOOO!|w; *kevinempuja || w; *slide:vuelve; us:laugh; ~speed
#13
=home map:homez us:960:215:happy ca:380:205:happy mx:1540:205:happy
ca|[overjoyed] You're BACK!|w; *aterriza; ca:laugh!hop; us:happy
mx|[overjoyed] AVOCADOS! Take them! Take ALL of them!|w; *aguacates:lluvia; mx:laugh!hop; us:laugh
us|[warm] I missed you guys.|w; us:love; ca:love; mx:love
mx|[suspicious] Did you tell him I was a restaurant?|c; *idea:restaurante; mx:flat>angry
us|[sweating] ...Would you look at that, it's three p.m. Siesta!|c; us:scared>happy>sleep; *hamaca
ak|[small, distant voice] Guys? ... Did something happen?|w; *alaskaventana; us:sleep
=vuelta map:eubye gb:330:180:happy fr:740:180:flat de:1160:180:happy it:1580:180:happy
gb|[relieved] Ahh. It is a liquid.|c; *teliquido; gb:happy
it|[uneasy] It is very quiet.|c; it:think>sad
fr|[holding an empty can, shaking it] ...|c; *spray:vacio; fr:sad>cry
es|[off screen, confused] Wait. Why do I have a new BEACH?|w; es<r; *huecopt; es:shock
it|[slowly] What new beach?|c; it:flat>think
es|[pointing] On the left. Where Portugal goes.|w; *huecopt:flecha; es:think>scared
de|[very slowly] ...Where IS Portugal?|c; *idea:ptfalta; de:think>shock; ~dark; z
=fin map:usahome us:620:250:sleep pt:1340:250:happy
us|[yawning, happy] Good morning, Canada.|c; us:sleep>sleepy>happy; *amanece
pt|[cheerful] Bom dia!|c; pt<u; pt:happy
us|[screaming] AAAAAH!|2; us:shock!shake; pt:laugh; ~burst
N|So... who should move next?|w; *final
`;
export const LIN=[],ESC=[];let ac=0,es=null;for(const l of RAW.trim().split('\n')){if(!l.trim())continue;if(l[0]=='#'){ac=+l.slice(1);continue}
 if(l[0]=='='){const[id,bg,...p]=l.slice(1).trim().split(/\s+/);const nn=p.length;es={n:ESC.length,id,bg,ac,p:Object.fromEntries(p.map(q=>{const[c,x,r,e]=q.split(':');return[c,nn>4&&bg!='map:iber'?{c,x:960+(+x-960)*1.13,r:+r*(c=='us'||+r>200?.84:.9),e:e||'flat'}:{c,x:+x,r:+r,e:e||'flat'}]})),l:[]};ESC.push(es);continue}
 const i=l.indexOf('|'),j=l.indexOf('|',i+1),sp=l.slice(0,i),tx=l.slice(i+1,j).trim();const o={id:LIN.length,ac,sp,tx,cap:tx.replace(/\[[^\]]*\]\s*/g,'').trim(),sh:l.slice(j+1).split('||').map(s=>s.trim()),e:es.n};LIN.push(o);es.l.push(o.id)}
if(process.argv[1]?.endsWith('guion.mjs')){const w=LIN.reduce((a,l)=>a+l.cap.split(/\s+/).length,0);console.log('lineas',LIN.length,'palabras',w,'escenas',ESC.length,'fondos',[...new Set(ESC.filter(e=>e.bg.startsWith('bg:')).map(e=>e.bg.slice(3)))].length);const A={};for(const l of LIN)for(const s of l.sh)for(const m of s.matchAll(/\*(\w+)(?::(\w+))?/g))((A[l.ac]??={})[m[1]]??=new Set()).add(m[2]||'-');for(const a in A)console.log(a,Object.entries(A[a]).map(([k,v])=>k+'('+[...v].join()+')').join(' '));console.log([...new Set(ESC.filter(e=>e.bg.startsWith('map:')).map(e=>e.bg.slice(4)))].join(' '));console.log([...new Set(ESC.filter(e=>e.bg.startsWith('bg:')).map(e=>e.bg.slice(3)))].join(' '))}
