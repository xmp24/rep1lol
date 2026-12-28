s=open('../swap/guion.py').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
i=s.index(" ('IN','annoyed','Turn the music down!',''),"); j=s.index(" ('PK','amazed','Wait. Is that")
s=s[:i]+" ('N','excited, fast','Pakistan really moved out! He swapped places with New Zealand. On the other side of the world.','sw PK NZ'),\n"+s[j:]
r("'His old garden is now thirty five million times bigger.'","'His garden is now thirty five million times bigger.'")
i=s.index(" ('IT','crushed, screaming','What is on top of me?!'"); j=s.index(" ('VA','tiny, worried','Where is the bathroom?'")
s=s[:i]+""" ('RU','calm, deep, confused','Why do I see Italy from every window?','cam RU'),
 ('IT','annoyed','Because you are inside my house!',''),
 ('RU','calm, deep','Where do I put the bear?',''),
"""+s[j:]
r("('RU','calm, deep','Three thousand kilometers that way.','')","('VA','tiny, confused','I have no idea. I got lost too.','')")
r("('NZ','cheerful','A spider. One of the small ones.','x')","('PK','cheerful','A spider. One of the small ones.','x')")
r("('EG','worried','My pyramids are shrinking!','')","('EG','worried','My camel is wearing a scarf!','')"); r('SNOW IN THE PYRAMIDS','DESERT FOR ICE')
i=s.index(" ('CL','worried','Does my head fit?'"); j=s.index(" ('PL','confused','I have a whole beach.")
s=s[:i]+""" ('CL','amazed, happy','I can turn around! I have never turned around!',''),
 ('JP','polite','Congratulations.',''),
 ('PL','worried','Why am I so thin?!','cam PL'),
 ('PE','amused','You are four thousand kilometers tall.',''),
 ('PL','worried','I feel like a noodle.',''),
"""+s[j:]; r(" nobody to share the pierogi.','cam PL .5')"," nobody to share the pierogi.','')"); r("'TOO LONG'","'TOO THIN'")
r("('AU','impressed','Respect.','')","('GB','elegant, impressed','Respect.','')")
r("('ES','crushed','He is on my beach. And on my house. And on me.','')","('US','loud, confused','Where is the rest of it?',''),\n ('ES','calm, amused','That is all of it.','')")
r("('GB','elegant, crushed','Not on me, please.','')","('AU','cheerful','Not on me, mate!','')")
r("('ES','crushed','You did not have to lie down on top of me!','')","('ES','tired','Yes. For two hundred years.','')")
r("('BR','amused','Do not put them on the pizza.','')","('CA','apologetic','Sorry. Please do not put them on the pizza.','')")
r("('PE','amazed','Everybody here talks with their hands!','cam PE .7')","('PE','confused','Why am I a boot?','cam PE'),\n ('PE','amazed','Everybody here talks with their hands!','')")
r("('NO','monotone','In September.','')","('EG','calm','In September.','')")
r("('FR','elegant, far','That is the starter.','')","('US','loud, happy','That is just the starter!','')")
r("('US','happy, chewing','Best day of my life.','')","('FR','whispering, embarrassed','It is better than my cheese. Tell nobody.','')")
r("('RU','calm, deep','That is ice.','')","('VA','tiny, proud','That is ice. I own most of it.','')")
r("('EG','confused','Are you crying?','')","('NO','monotone, confused','Are you crying?','')")
r("('ID','amused','A tree.','')","('VN','amused','A tree.','')")
r("('GB','elegant','They are very shy people.','')","('AU','cheerful','They are very shy, mate.','')")
r("('N','deadpan','He now has more than twenty.','')","('N','deadpan','The Congo has nine.','')")
r("('VA','tiny, happy, echoing','I am not leaving.','')","('VA','tiny, happy, echoing','I am not leaving.',''),\n ('RU','calm, deep, polite','Excuse me?','cam RU')")
import re; s=re.sub(r"'cam ([A-Z]{2}) [\d.]+'",r"'cam \1'",s)
open('guion.py','w').write(s)
