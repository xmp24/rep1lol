A=open('guion1.txt').read(); B=open('guion2.txt').read()
v='''=museo|21
>pos US -1.6 -.2
>pos GB -8 -.6
>pos TV 3.7 -1.2
>cam w
GB L|clipped, amused|After five tests, you are losing FOUR to one.
>ve GB 1.5 -.5 .9 salta
US L|confident nonsense|It's a strategy.
GB D|patient|What is the strategy?
US L|conspiratorial|You let them THINK they're winning.
>cam m GB
GB M|slowly|They ARE winning.
>cam m US
US E|delighted|See? It's WORKING!
>pos RU 6.0 1.6
>sfx rueda
>ve RU 4.6 1.6 .7 rueda
>cam m RU
RU L|teasing|How is the little one?
US N|offended|I'm not little! I'm the third biggest country in the world! Or fourth! It depends how you measure!
RU D|curious|How do YOU measure?
US L|proud|Standing up.
RU M|matter of fact|I lie down.
>cam t US GB
GB T|sincere advice|Perhaps try being nice to somebody. People like that.
US D|defensive|I AM nice! I let that tiny guy look at my mug. From far away.
GB L|testing him|And what is his name?
>pausa .8
US V|guessing|...Chalk?
>cam m TV
TV F|humming happily|I like Chalk.
US E|vindicated|See? He LOVES it!
=museo2|22
>pos FR -6 .2
>pos ES -7 -.4
>pos CH -8 .6
>cam w
>ve FR -.2 -.2 1.8 punta
>ve ES -1.5 -.7 2.0 punta
>ve CH -2.7 .1 2.0 punta
>pausa 1.4
FR M|whispering, disappointed, French|It is smaller than I expected.
ES M|whispering, sleepy|Can I sleep in it?
>cam m CH
CH N|whispering, offended|It is not even straight. And there is a HOLE.
>cam t FR CH
FR D|whispering, puzzled|Then why does everybody want it?
CH P|whispering, honest|Because he does.
>pausa .8
>cam d 2.0 1.7 1.0 1.0
>ev honk
>sfx honk
>pausa .5
>cam w
>cara FR X
>cara ES X
>cara CH X
>ve FR -9 -.2 .8 rueda
>ve ES -9 -.7 .7 rueda
>ve CH -9 .1 .75 rueda
>pausa .9
>ve TV 1.6 -.6 1.6 salta
>pos TV 7 -.9
>ve TV 1.4 -.5 1.6 salta
>pausa 1.4
>cam t TV TV
TV T|whispering, warm|Hi, goose. It's just me.
>ev ganso2
>pausa .8
'''
i=A.rindex('=hielo'); A=A+v
c='''=interrog|23
>pos US 1.7 -.3
>pos TV 3.6 -1.2
>cam w
US N|hard-boiled detective, low|Okay, goose. Let's go over it again. Where were you... when the mug disappeared?
>cam d -1.3 .2 1.1 1.0
>ev honk
>sfx honk
>pausa .9
>cam m US
US D|suspicious|That's what they ALL say.
>pausa .3
US L|threatening, then pathetic|I can do this all night. I can't, actually. I'm very tired.
>cam t US TV
TV V|nervous|Maybe the goose just... let somebody in? Somebody nice?
US N|dismissive|Impossible. Nobody is nice to a goose.
>cam d -1.3 .2 1.1 1.0
>ev ganso2
>pausa 1.0
>cam m US
US N|dramatic|Bring in the second witness!
>cam d -3.4 .6 1.3 1.5
>ev vacai
>pausa 1.4
US N|betrayed|YOU.
>pausa .7
US D|leaning in|What's in the glass?
TV D|reading the evidence|It's milk.
US X|gasping|She brought her OWN?
>cam c TV
TV V|bursting|It was... I mean... the person who...
US N|sharp|Not NOW, Chalk! I'm THINKING!
'''
B=B.replace('=mercado|12',c+'=mercado|12')
d='''=capsula|24
>pos US -1.55 .2
>pos IN 1.75 .3
>pos TV .1 -1.0
>flota TV 60
>flota US 60
>flota IN 60
>cam w
US D|worried|So what happens in a tie?
TV D|flipping through notes|Nobody planned for a tie.
IN L|calm|I did. I have a snack.
>ev samosa
>pausa .8
>cam m TV
TV E|looking out of the window|From up here I can see my home! ...No. Wait. That's a scratch on the window.
US T|curious, kind|Where is it? Show me.
TV T|soft, proud|You have to know where to look. It's nine little islands. It's very, very flat.
>cam ventana
US D|gently|Flat? So what do you do when you want a view?
TV T|dreamy|We look at the sea.
>pausa 1.0
US D|squinting, searching|There? No. There? ...THERE! I see it! Hey... that's beautiful!
>cam c TV
TV T|surprised, moved|Nobody ever sees it on the first try.
>pausa .9
>cam w
>ev tiembla
>sfx motor
IN P|serene|This part is loud.
US X|nervous|HOW loud?
>pausa .5
>cam w
US X|screaming|THAT LOOOOOOUD!
'''
B=B.replace('=final|19',d+'=final|19')
open('guion.txt','w').write(A+B)
