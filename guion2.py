"""monta el guion nuevo: reaprovecha escenas de v1 con cambios y añade las nuevas"""
import re
S={}
for b in re.split(r'\n(?==)',open('v1/guion.txt').read()):
    n=b.split('\n')[0][1:]; S[n]=b.rstrip('\n').split('\n')[1:]
def usa(k,cam=()):
    t='\n'.join(S[k])
    for a,b in cam:
        assert t.count(a)>=1,(k,a); t=t.replace(a,b,1)
    return t
tito=lambda t,n:re.sub(r'>tit \d+\|',f'>tit {n}|',t)
G=[]
def esc(n,t): G.append('='+n+'|0\n'+t.strip('\n'))
esc('zonas','''>pos US -1.5 -1.3
>pos TV .75 -2.3
>pos FR 4.6 -.2
>pos GB -4.4 -.2
>pos RU 6.6 1.4
>fija US TV
>fija TV US
>cara US A
>cara TV W
>cam lagri
>ev frio
>pausa .4
TV W|whispering, heartbroken|If I don't say anything... you win.
>cam ojos
>pausa .5
US A|whispering, trembling, at the end of his strength|...Count it.
>cam doce
>ev corte
>pausa .25''')
t=usa('arena|0',[('>cam raw 1.3','>tit *|THIS MORNING\n>cam raw 1.3'),('RU L|dry, amused|You bought that mug.','RU L|dry, amused|You bought that mug.\n>ev rie'),('>ve CN -2.6 -.6 .5 desliza','>ve CN -2.6 -.6 .5 salta')])
i=t.index('US N|fed up'); t=t[:i]+'''US N|fed up|FINE! Test me! Anything you want! If I win, you ALL say it with me! And if I lose... you keep the mug!
>cam w
>ev silencio
>pausa .7
>cam m GB
>pos GB 4.7 -1.5
GB L|sly, very interested|...Anything?
>cam c US
US I|gulping, small voice|...Anything.
>cae TV 2.35 -2.9 .5
>cam m TV
TV E|bright, eager, tiny voice|I can keep score! I brought my own chalk!
US D|puzzled|Who is that?
>cam m GB
GB L|crisp, delighted|The USA against the whole world. First to seven points.
RU M|flat, commanding|Get on the scale.'''
esc('arena',t)
esc('arena',usa('arena|1',[('US R|dizzy, mumbling|I was wearing a light jacket.','>ev rie\nUS R|dizzy, mumbling|I was wearing a light jacket.'),('US N|muffled, annoyed|Next test! Something tall! I love tall!','US N|muffled, annoyed|It is ONE point! Give me something FAST! I love fast!')]))
esc('museo','''>cam w
>pos US -2.7 0
>pos GB -.45 .5
>pos TV 4.2 -1.1
US L|whispering proudly, like a museum guide|This is where it lives. Bulletproof glass. Four alarms. And one very angry goose.
>cam d 2.0 1.7 1.0 1.0
>ev honk
>sfx honk
>pausa .8
>cam m GB
GB D|baffled|All that... for a mug?
>cam c US
US T|heartfelt, tender|It's not a mug. It's a FEELING. With a handle.
GB M|dry|And what do you drink from it?
US V|quick, evasive|Nothing. It has a small hole. Nobody needs to know that.
>cam m TV
TV T|shy, curious|A hole? Can I see it?
US L|dismissive|From there, Chalk.
>ve TV 2.5 -.6 .7 salta
TV T|sincere, soft|I still think it's really pretty.
>cam c US
US T|touched, caught off guard|...Nobody ever says that.''')
t=tito(usa('vias|5'),2); t=t[:t.index('US T|melting, mouth full')]
esc('vias',t+'''US V|mouth full, defeated|It's delicious. I hate that it's delicious.
>cam m TV
TV V|careful, gentle|World, two. USA... zero.
>cam c US
US V|trying to laugh it off|Two! Two is nothing! I'm just warming up!''')
t=tito(usa('playa|6'),3); t=t[:t.index('US E|celebrating|NEW RECORD!')]
esc('playa',t+'''US V|the smile falls off|...Four.
>cam m ES
ES T|softly, for once awake|My friend. When was the last time you were happy, and nobody was watching?
>cam c US
>pausa .9
US V|quiet|...What kind of question is that?
>cam m TV
TV V|small voice|World, three. USA... still zero.''')
t=tito(usa('sauna|7'),4); i=t.index('US T|whispering|Is this it?')
t=t[:i]+'''US V|very quiet, honest|I have the biggest everything. Why am I twenty-third?
>pausa .5
>cam c FI
FI P|gentle, still flat|Maybe you are looking at the score.
>pausa .6
FI L|flat with a hint of mischief|Also, you are overheating. Come. Outside.
US I|rising panic|Outside WHERE? Why are you pushing me? Finland? FINLAND?!'''
esc('sauna',t)
esc('hielo','''>pos FI 1.9 .2
>pos TV 3.7 -.9
>cam w
>vuela US 0 .3 -2.2 2.6 agujero
>pausa .95
>ev splash
>sfx splash
>pausa 1.0
>ev sale
>cae2 US 0 .3
>cam c US
>pausa .3
US E|shivering, wild with joy|AGAIN!
>cam m TV
TV W|hating to say it|World... four. USA... zero.
>ev rie
>sfx risas
>cam c US
>cara US W
>pausa 1.2
US W|the joy drains away|...They're all laughing.''')
esc('museo2','''>pos US -1.1 .1
>pos TV 7 -.9
>cam w
>pausa .9
US W|alone at night, talking to a mug|Okay, mug. That's it. You're going to a better country.
>cam c US
US W|voice cracking|I told everybody I was the best. I said it so loud... I forgot to check.
>cam d 2.0 1.7 1.0 1.0
>ev honk
>sfx honk
>pausa .7
>cam m US
US W|tired|Don't look at me like that. Zero to four. ZERO.
>cam w
>ve TV .95 -1.2 1.7 salta
>pausa 1.2
TV T|shy, careful|Um... the light was on.
US N|bitter, turning away|Go home, little guy. The show is over.
>cam t US TV
TV T|gathering courage|Do you know what I saw today?
US M|flat|A disaster?
>cam c TV
TV T|sincere, warm|I saw you fall out of the sky. And you got up. You missed the train. And you got up. You fell through the ICE... and you said, again.
>cam c US
>pausa .6
>cam m TV
TV T|soft, simple|Everybody else counted the points. I counted how many times you got up.
>pausa .5
>cam c US
US A|barely a whisper|...How many?
>cam c TV
TV F|smiling|Four. You're winning.
>pausa .8
>cam c US
US A|remembering, slow|You know why I bought that mug? When I was new, nobody thought I'd last a week. So every morning I said... get up. One more try.
US V|ashamed little laugh|And one day I started saying I'm the best instead. It was shorter.
>cam t US TV
TV T|simple|I like the long one.
>pausa .7
>cam c US
US Q|quiet, to himself|...Get up.
>cam c TV
TV J|hopeful|One more try?
>cam c US
>ev motor
US Q|the fire coming back, determined|One. More. TRY!
>cam d 2.0 1.7 1.0 1.0
>ev ganso2
>pausa .6''')
t=usa('noche|15'); i=t.index('>cam c US\nUS V|very quiet, humble'); j=t.index('>cam w\n>ev luz1')
t=t[:i]+'''>cam c US
US V|humble, brave|Hey. World. I was loud, and I was a jerk about it. I'm sorry.
>pausa .4
US Q|honest|I want to try again. And I need help.
'''+t[j:]
i=t.index('US T|touched|Why are you all helping me?')
t=t[:i]+'''US T|touched|Why are you helping me? I'm trying to BEAT you!
>pos GB 1.9 -.9
>pos FI 90 90
>pos JP 90 90
>cam m GB
GB F|warm, British wit|Because it is no fun beating you when you are sad.
>cam m TV
TV J|ready|World, four. USA, zero. You need seven.
>cam c US
US Q|steady|Get up.
>cam grupo
>pos RU 3.3 .6
RU L|gruff, joining in|One more try.'''
esc('noche',t)
esc('cumbre',tito(usa('cumbre|3',[("US E|determined, climbing|I'm fine!","US Q|determined, climbing|One more try!"),("US F|strained|STILL fine!","US Q|strained, not giving up|One MORE try!"),('NP P|peaceful|So. The point is mine. More tea?','NP P|peaceful|You fell three times. Tea?\nUS Q|out of breath|Get up. One more.')]),5))
t=usa('mar|4'); t=t[:t.index('>cam m TV\nTV F|happy|One, one!')]
esc('mar',t+'''>cam m TV
TV E|bursting|World four, USA... ONE!
>cam c US
US J|like a kid|ONE! I have a ONE!''')
esc('grada','''>pos RU 1.7 .3
>pos GB -1.3 -.2
>cam w
>pausa .4
GB L|unimpressed commentator|One point. Beginner's luck.
RU D|thinking|No. He got up differently.''')
esc('llano',tito(usa('llano|9'),6))
esc('dentro',usa('dentro|10',[("US L|realizing|This is the first time I ever won... and wanted to lose.","US L|realizing|I finally won something... and I want to give it back.")]))
t=tito(usa('boveda|13'),7); i=t.index('US L|whispering like a secret agent'); j=t.index('>cam lasers')
t=t[:i]+'''US L|whispering like a secret agent|The next test is inside this vault. In Switzerland.
>cam m TV
TV I|whispering|Is there a door?
US L|whispering|Doors are for people with less rope.
'''+t[j:]
a='US X|panicking|I can explain! I was looking for my mug!\n>cam m CH\nCH P|precise|There is no mug. There is only money. Most of it... appears to be yours.'; assert a in t
t=t.replace(a,'US X|panicking|I can explain!\n>cam m CH\nCH P|precise|There was a door. You are here to count the money. Most of it... appears to be yours.')
t=t[:t.index("US V|quietly sad|I'm rich")].rstrip('\n')
esc('boveda',t+'''
US J|quiet joy|Three.
>cam m TV
TV E|counting fast|World four, USA THREE!''')
t=tito(usa('gimnasio|16'),8); t=t[:t.index('TV E|happy|World six')]
esc('gimnasio',t+"TV E|voice breaking with joy|World four, USA FOUR! It's a TIE!")
esc('grada','''>pos RU 1.7 .3
>pos GB -1.3 -.2
>cam w
>ev corea
>pausa 1.9
GB D|suspicious|Are you... chanting?
RU M|caught, deadpan|No.
>cam m RU
>pausa .5
RU V|very quietly|...U. S. A.''')
t=tito(usa('canon|17',[("US V|heart sinking|Eighteen seventy-nine. That's... really old. That's seven points. It's over.","US V|heart sinking|Eighteen seventy-nine. That's... really old."),("US T|calm, accepting|You know what? Yeah. It's been a good day. I had soup.","US Q|a breath, then a small smile|Yeah. Get up. One more try.")]),9)
t=t[:t.index('TV E|breathless|World six, USA FIVE')]
esc('canon',t+'TV E|breathless|World four, USA FIVE! You are WINNING!')
t=tito(usa('luna|18'),10); t=t[:t.index("TV E|out of breath, thrilled|Six... SIX")]
esc('luna',t+'''TV E|out of breath, thrilled|World four, USA SIX! One more point... and you WIN!
>cam c US
>pausa .4
US O|growing, too loud|One more. ONE more... and I'm the BEST! I TOLD you! I told ALL of you!''')
esc('capsula','''>pos US -1.55 .2
>pos IN 1.75 .3
>pos TV .1 -1.0
>flota TV 60
>flota US 60
>flota IN 60
>cam w
US O|pumped up, full of himself|ONE more point, Chalk! I'm going to need a BIGGER mug!
IN L|calm|You were wiser on the Moon.
US L|not listening|On the Moon I only had FIVE!
>cam m TV
TV J|excited, at the window|Look! From up here you can see my home! It's nine little islands. It's called Tuvalu. That's me. I'm Tuvalu.
>cam ventana
>pausa .8
TV T|dreamy|You have to know where to look.
>cam m US
US L|distracted, not looking|Uh-huh. Super. Should it say STILL number one? Or number one AGAIN?
>cam c TV
>cara TV W
>pausa .9
TV W|small, to himself|...Nobody ever sees it.
>cam m IN
IN P|gentle, to the USA|He was talking to you.
US D|blank|Who?
>cam w
>ev tiembla
>sfx motor
US E|roaring|I'm coming, WOOOORLD!''')
t=tito(usa('mercado|12',[("US N|urgent|Excuse me! I'm looking for a MUG! Do you speak English?","US O|cocky, arms wide|Good afternoon! I'm here to pick up my last point! Do you speak English?"),("PG L|playful|So! Ask everybody! Has anyone seen the mug!","PG L|playful|So! Say hello to everybody!"),("US L|careful, repeating a foreign word badly|Has anyone seen my... mooga booga lah?","US L|careful, repeating a foreign word badly|I am the best... lamo lala?")]),11)
i=t.index('PG T|kind, sincere|No mug'); t=t[:i]+'''PG F|warm|No point today, my friend. But today, a banana!
>cam w
>ev bananas
>sfx cae
>pausa 1.5
US R|muffled under bananas|Thank you.
>cam m TV
TV V|worried|World FIVE, USA six.
>cam c US
US I|too fast, too cheerful|It's fine! It's FINE! I only need ONE!'''
esc('mercado',t)
t=usa('jardin|14'); a=t.index('TV F|reading|In Japan'); b=t.index('US F|weakly|A record'); b2=t.index('\n',b)
t=tito(t[:a]+'''TV V|reading|In Japan, people live about eighty-four years. In the United States... seventy-nine.
US V|stunned|Five years. I lost by five BIRTHDAYS.'''+t[b2:],12)
i=t.index('>cam m TV\nTV V|small, sad voice|World... six'); j=t.index('>cam t JP US\n>pausa .5\nJP T|kind, soft|Here.')
t=t[:i]+'''>cam m TV
TV W|small, sad voice|World... six. USA... six.
>cam c US
>cara US W
>pausa 1.2
US W|quiet, honest|I was ahead. And I stopped trying... and started celebrating.
'''+t[j:]
t=t[:t.index('JP T|wise, gentle|When you are lost')]+'''US I|small voice|What if I lose?
>cam m JP
JP T|wise, gentle|Then you will have lost. And tomorrow, there will be soup.
>cam c US
>pausa .8
US Q|barely audible, steady|...Get up.
>cam m TV
TV T|answering him|One more try.'''
esc('jardin',t)
esc('zonas','''>tit 13|MOST TIME ZONES
>pos US -1.5 -1.3
>pos TV .75 -2.3
>pos GB -4.4 -.2
>pos RU 6.6 1.4
>pos FR 90 90
>cam w
>pausa 1.4
GB P|host voice, grave, low|Six to six. One test left. Whoever has the most time zones on Earth... takes everything.
>cam m GB
GB P|low, building tension|Every light is one hour. And every island counts, no matter how far from home.
>cam m RU
RU O|deep, certain|I am very wide.
>cam tabla
>ev r
>pausa 2.0
RU O|proud|Eleven.
>ev uh
>cam c US
US I|whispering|Eleven?!
>cam m TV
TV Q|calling out|USA! Go!
>cam tabla
>ev u4
US Q|counting, tense|New York! Chicago! Denver! Los Angeles!
>ev u6
US Q|faster|Alaska! Hawaii!
>cam c US
>pausa .5
US I|running out|Come on. Come on... I have little islands! Everywhere!
>cam tabla
>ev u9
TV E|counting with him|Seven! Eight! Nine!
>ev u10
TV E|louder|TEN!
>cam c US
>pausa .6
US Q|eyes shut, straining|One. More. TRY!
>cam tabla
>ev u11
>pausa .5
TV E|screaming with joy|ELEVEN! Wake Island! ELEVEN!
>ev corea
>cam w
>pausa .9
GB S|breathless|A tie with Russia! If nobody has more than eleven... the USA wins the point!
>cam m US
US J|looking at everybody, not breathing|Anybody? ...Anybody?
>cam w
>ve FR 4.6 -.2 1.6 punta
>pausa .7
>cam m FR
FR M|apologetic, French|Pardon. May I?
US L|nervous laugh|You? You're ONE hour! You're TINY!
FR P|thoughtful|Paris is one. But I left some islands... around.
>cam tabla
>ev f6
TV S|counting, slower and slower|Two. Three. Four. Five. Six.
FR P|casual|Tahiti. Reunion. Guadeloupe...
>ev f9
TV I|scared|Seven. Eight. Nine.
>cam c US
>cara US X
>pausa .5
>cam tabla
>ev f10
TV W|whisper|Ten.
>ev f11
>pausa .5
TV W|whisper|...Eleven.
>cam m FR
>pausa .5
FR D|checking pockets|And... no. I think that is all. Eleven.
>cam w
>pausa .6
GB S|voice rising|Eleven! Nobody has beaten eleven! Then the winner of the mug is...
>ev corea
>cam c US
>cara US J
>pausa .9
>cam c TV
>ev frio
>cara TV I
>pausa .8
>cam doce
>pausa 1.3
>fija US TV
>fija TV US
>cam lagri
US D|smile fading|...What is it? What did you see?
TV W|whispering, trembling|There is one more. It's very small. It's next to my home.
>cam c US
>pausa 1.0
TV W|whispering, heartbroken|If I don't say anything... you win.
>cam ojos
>pausa 1.4
US A|soft, slow, looking up|...Nine little islands. You have to know where to look.
>cam c TV
TV S|stunned|...You were listening?
>cam c US
US A|sad smile|Not enough. I'm sorry.
>pausa .8
US A|whispering, trembling, at the end of his strength|...Count it.
TV W|crying|You'll lose.
>pausa .7
US A|tender, certain|Count it... Tuvalu.
>cam c TV
>ev lagtv
>pausa .8
TV Q|deep breath, loud, voice breaking|Wallis and Futuna! TWELVE!
>cam doce
>ev f12
>pausa 1.6
>cam w
>ev calla
>pausa .9
GB W|quiet, shaken|Twelve... to eleven. World, seven. USA... six.
>cam m FR
FR V|mortified, tiny|I forgot I had that one.
>cam c US
>ev lagus
>cara US W
>pausa 1.6''')
POS='\n'.join(l for l in S['final|19'] if l.startswith('>pos ') and ' TV ' not in l and ' US ' not in l)
esc('final','''>pos US -.95 -2.0
>pos TV 2.2 -2.4
'''+POS+'''
>cam solo
>ev lagus
>cara US W
>pausa 1.4
US W|broken, tiny laugh|By one. I lost... by ONE.
>cam t US RU
>pausa .4
RU T|gruff, gentle|By one very small island. With one very small tree.
>cam c US
US A|laughing through a tear|It's a nice tree.
>cam m TV
TV T|soft|You fell.
>cam c US
>pausa 1.2
US A|slow smile, eyes wet|...I'm up.
>cam w
>ev palma
>pausa 1.1
>ev fiesta
>sfx publico
>pausa 2.2
>cam grupo2
US D|overwhelmed|Why are you clapping? I lost!
CN F|sincere|You ran the whole way.
FI P|flat, meaning it|I am very happy. This is my face.
>cam c US
US T|looking around, discovering it|This morning I had a mug, and zero points. Now I have six points. And dumplings. And soup. And... all of you.
>cam m GB
GB F|gentle|I am afraid the mug belongs to the world now.
>cam m US
US T|at peace|Then I know who should carry it.
>ev taza
>cam d .62 -3.1 .7 1.0
>pausa 1.3
>cam m TV
TV S|breathless|Me? But... it has a hole.
>cam c US
US V|honest, soft|I know. That's why I never let anybody close.
>cam m TV
TV T|simple|I can fix that. I have chalk.
>cam d .62 -3.1 .7 1.0
>ev arregla
>sfx tiza
>pausa 1.5
>ev cacao
>sfx verter
>pausa 1.6
>cam c US
US T|whisper|It holds.
>cam m TV
TV F|proud, shy|I fixed the words, too.
>cam d .62 -3.1 .7 .95
>ev palabra
>pausa 1.9
>cam c US
>ev lagus2
US A|voice breaking, reading|Number one... friend.
>pausa .8
>cam m RU
RU L|teasing, warm|So. Say it. What you said this morning.
>cam w
>ev calla
>pausa .9
>cam c US
US A|calm, clear, moved|I am... a country.
>pausa .8
US J|bright, sure, tears in his voice|In the BEST WORLD there is!
>cam ovac
>ev regala
>sfx publico
>pausa 2.6''')
esc('isla','''>pos US -1.35 0
>pos TV .55 -.35
>cam w
>pausa .9
US T|relaxed, amazed|So this is Tuvalu.
TV F|proud|This is the big one.
US T|warm, looking around|It's very, very flat.
>cam mar
>pausa 1.4
US T|peaceful|...Oh. THAT'S the view.
>cam t US TV
>ev bebe
>pausa 1.0
US L|casual|Same time tomorrow?
TV D|curious|What for?
US Q|smiling|One more try.
>cam goose
>ev honk
>sfx honk
>pausa .7
>cam fin
US F|cheerful, to the viewer|So... what is YOUR country number one at?
>pausa 1.3''')
t='\n'.join(G)+'\n'; t=t.replace(' desliza',' salta'); open('guion.txt','w').write(t)
L=[l for l in t.split('\n') if '|' in l and l[0] not in '>=']; print(len(G),'escenas',len(L),'frases',sum(len(l.split('|')[2].split()) for l in L),'palabras')
