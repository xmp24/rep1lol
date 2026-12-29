g=open('guion.txt').read()
arb='''=arbusto|25
>pos US -1.0 -.6
>pos TV .75 -1.1
>pos GB 90 90
>pos CN 90 90
>cam w
US L|whispering, commando|Stakeout. Nobody can see us. We are a bush.
TV D|whispering|Why do we need a disguise? You could just ask them.
US M|whispering, condescending|Asking is for amateurs.
>ve GB 1.6 3.2 1.2 salta
>ve CN 3.6 3.0 .9 desliza
>cam espia
GB I|hushed, upset|It's gone, I tell you. Vanished! It was right there, and now it's gone!
>cam m US
US S|whispering, thrilled|He KNOWS something!
>cam espia
CN D|calm|Where did you last see it?
GB V|embarrassed|Under my hat.
CN P|calm|It is still under your hat.
>ev galleta
>pausa .7
GB E|delighted|My BISCUIT!
>cam m US
US M|deflated|...Okay. Not him.
>cam mochila
>ev mochila
>pausa 1.3
US D|whispering, suspicious|Tuvalu gu... I mean, Chalk. What's in the backpack?
TV I|squeaky, nervous|Homework!
>pausa .8
US T|sincerely|You're a good kid, Chalk.
TV V|tiny voice, guilty|...Am I?
'''
arb=arb.replace("Tuvalu gu... I mean, Chalk. What's in the backpack?","Hey, Chalk. What's in the backpack?")
g=g.replace('=boveda|13',arb+'=boveda|13')
tr='''>cam hamaca
>ev hamaca
>pos ES 1.4 -.3
>pos US -1.4 -.3
>pos CN 90 90
ES M|sleepy coach|Lesson one. Do nothing.
US L|straining hard|I'm doing nothing as HARD as I can!
ES D|gently|Softer.
>cam grupo
>pos ES 90 90
'''
g=g.replace('>cam grupo\n>pos FI -2.0 -.2',tr+'>pos FI -2.0 -.2')
g=g.replace("ES M|sleepy|I voted lying down.\n","ES M|sleepy|I voted lying down.\nNP F|serene|I voted for the one with the best tea. So... me.\n")
g=g.replace("FI P|flat|I voted.\nCA V","FI P|flat|I voted.\nCN P|proud|I voted in four seconds.\nCA V")
i=g.rindex('>cam fin'); g=g[:i]+'''>pausa .3
=isla|26
>pos US -1.35 0
>pos TV .55 -.35
>cam w
>pausa 1.0
US T|relaxed, amazed|So this is your home.
TV F|proud|This is the big one.
US T|warm, looking around|It's very, very flat.
TV L|happy|Told you.
>cam mar
>pausa 1.6
US T|peaceful|...Oh. THAT'S the view.
TV T|soft, content|We look at the sea.
>cam t US TV
>ev bebe
>pausa 1.4
US T|softly, enjoying it|You know, for a country with no mountains... no tornadoes... and no trains...
TV D|curious|Yes?
US T|sincere|You have the best cup of chocolate in the WORLD.
TV F|happily|Number one?
US F|laughing softly|Number one.
>cam goose
>ev honk
>sfx honk
>pausa .8
>cam fin
US L|cheerful, to the viewer|So... who gets YOUR vote?
>pausa 1.5
'''
open('guion.txt','w').write(g)
