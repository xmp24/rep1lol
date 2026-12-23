# guion.py -> src/shorts/N?_<k>.json . (id, quien, cara, antes, texto)
import json
G={'N1_in':[('l1','in','miedo',0,"Guys? I'm disappearing!"),('l2','na','neutral',.45,"More than one in six humans, gone."),
('l3','np','duda',.05,"My fuel truck... where's the road?"),('l4','bd','nervioso',.1,"Hey, who turned off the lights?"),('l5','bt','triste',.1,"Two thirds of my trade just sank."),
('l6','lk','triste',.1,"My number one tourists... cancelled?"),('l7','pk','pasota',.1,"Great. Who do I play cricket with?"),
('l8','na','neutral',.1,"And forty percent of the world's rice exports."),('l9','na','neutral',.05,"Oh, and India's crash built the Himalayas."),('l10','np','miedo',.05,"Then who's holding up Everest?!"),
('l11','in','feliz',.3,"Relax. I just went for tea."),('l12','na','neutral',.1,"Who should disappear next?")],
'N2_us':[('l1','us','duda',0,"Hey! Where is everybody going?"),('lq','na','neutral',.05,"What if all the immigrants left the USA?"),('l2','na','neutral',.05,"Fifty million people here were born abroad."),('l3','na','neutral',.05,"That's one in seven!"),
('l4','na','neutral',.05,"Eleven million to Mexico. Three to India."),('l5','us','nervioso',.1,"Okay. I need a doctor."),('l6','na','neutral',.05,"One in four doctors just left."),
('l7','us','duda',.05,"Fine. Lunch?"),('l8','na','neutral',.05,"Forty-four percent of chefs."),('l9','na','neutral',.05,"Two in three crop farmworkers."),('l10','na','neutral',.05,"One in four builders."),
('l11','na','neutral',.05,"And almost half of scientists with PhDs."),('l12','us','triste',.25,"It got really quiet in here."),('l13','na','neutral',.1,"Plot twist: half of them are US citizens!"),('l14','us','grito',.05,"Wait, citizens?!"),
('l15','na','neutral',.1,"Which country should we try next?")]}
for k,v in G.items(): json.dump({'msgs':[dict(id=a,quien=b,cara=c,antes=d,texto=e) for a,b,c,d,e in v]},open(f'/home/claude/pN/sp/src/shorts/{k}.json','w'),indent=1,ensure_ascii=False)
