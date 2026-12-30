# (op, …) duraciones en pulsos de la música. H cuelga, G adivina.
S,B,K,Q,X='S','B','K','Q','X'
G={}
G['inpk']=dict(H='IN',G='PK',lang='en',reg=("DESCRIBE IT","DON'T SAY IT!","WRONG = LAVA"),mal='WRONG!',bien='CORRECT!',
 cubos=[('bate','CRICKET BAT'),('chai','CHAI'),('mango','MANGO'),('biryani','BIRYANI'),('placa','YOU WIN')],
 g=[(S,'H','HEEELP!!',3,'susto','cae'),(S,'G','India?! AGAIN?!',2,'sorpresa','G'),('R',4),
 (Q,0,2),(S,'H','You hit a ball with it!',3,'ilusion','H'),(S,'G','FRYING PAN!',2,'euforia','G'),(B,3),(S,'H','A frying pan?!',2,'enfado','H'),(S,'H','One match takes FIVE DAYS!',3,'enfado','H'),(S,'G','CRICKET BAT!',2,'euforia','G'),(K,2),
 (Q,1,2),(S,'H',"Hot. Milky. We can't live without it!",3,'ilusion','H'),(S,'G','CHAI!!',2,'euforia','G'),(K,2),(S,'H','That was fast...',2,'duda','H'),(S,'G','I was already drinking it.',3,'orgullo','G','taza'),
 (Q,2,2),(S,'H','King of fruits! And MINE are the best!',3,'orgullo','H'),(S,'G','Excuse me?! MINE are!',3,'enfado','G'),(S,'H','MINE!',1,'enfado','H'),(S,'G','MINE!',1,'enfado','G'),(B,3,'ARGUING = LAVA'),(S,'G','OK! MANGO! MANGO!',2,'miedo','G'),(K,2),
 (Q,3,2),(S,'H',"Rice! Spices! Everyone's mom makes the best!",3,'euforia','H'),(S,'G','BIRYANI!',2,'euforia','G'),(K,2),(S,'H','...with potatoes?',2,'listo','H'),(S,'G',"We'll talk later.",2,'plano','G'),
 (Q,4,3),(S,'H','What do you say when I beat you at CRICKET?',4,'listo','H'),(S,'G','LUCK!',2,'euforia','G'),(B,2),(S,'G','RAIN!',2,'ilusion','G'),(B,2),(S,'H','HURRYYY!!',2,'susto','H'),('C',3),(S,'G','...you win.',3,'verguenza','G'),(K,3),(S,'H','Louder, please.',3,'orgullo','H','gafas'),
 (X,'cambio',0),(S,'G','HEEELP!!',4,'susto','cae'),(S,'H','Say it again... and I help.',4,'listo','G','gafas')])
G['brpt']=dict(H='BR',G='PT',lang='pt',reg=("DESCREVE...","MAS NÃO FALA!","ERROU = LAVA"),mal='ERRADO!',bien='CERTO!',
 cubos=[('bus','ÔNIBUS'),('helado','SORVETE'),('nata','PASTEL DE NATA'),('futbol','FUTEBOL'),('placa','SAUDADE')],
 g=[(S,'H','SOCORROOO!!',3,'susto','cae'),(S,'G','Ó Brasil?! Outra vez?!',2,'sorpresa','G'),('R',4),
 (Q,0,2),(S,'H','Grande! Lotado! Sempre atrasado!',3,'ilusion','H'),(S,'G','AUTOCARRO!',2,'euforia','G'),(B,3),(S,'H','Auto-QUÊ?!',2,'enfado','H'),(S,'H','Fala em BRASILEIRO!',2,'enfado','H'),(S,'G','...ônibus?',2,'duda','G'),(K,2),
 (Q,1,2),(S,'H','Frio, doce e derretendo. Tipo eu agora!',3,'miedo','H'),(S,'G','GELADO!',2,'euforia','G'),(B,2),(S,'H','DE NOVO?!',2,'enfado','H'),(S,'G','SORVETE! SORVETE!',2,'miedo','G'),(K,2),
 (Q,2,2),(S,'H','É teu! Tem creme e...',2,'ilusion','H'),(S,'G','PASTEL DE NATA!!',2,'euforia','G'),(K,2),(S,'H','Nem terminei a frase!',2,'sorpresa','H'),(S,'G','Nem eu o pastel.',3,'orgullo','G','nata'),
 (Q,3,2),(S,'H','Tenho um monte de ESTRELAS nisso!',3,'orgullo','H'),(S,'G','HOTEL!',2,'euforia','G'),(B,3),(S,'H','HOTEL?! É com BOLA!',3,'enfado','H'),(S,'G','FUTEBOL, pronto!',2,'plano','G'),(K,2),
 (Q,4,3),(S,'H','O que você sente quando eu vou embora?',4,'listo','H'),(S,'G','ALÍVIO!',2,'euforia','G'),(B,2),(S,'G','SOSSEGO!',2,'ilusion','G'),(B,2),(S,'H','RÁPIDOOO!!',2,'susto','H'),('C',3),(S,'G','...saudade.',3,'pena','G'),(K,3),(S,'H','Eu sabia! Você me AMA!',3,'orgullo','H','gafas'),
 (S,'G','Pronto. Podem largá-lo.',3,'listo','G'),(S,'H','O QUÊ?!',2,'sorpresa','H'),(X,'suelta',0),(S,'H','SOCORROOO!!',4,'susto','caeya')])
G['usca']=dict(H='CA',G='US',lang='en',reg=("DESCRIBE IT","DON'T SAY IT!","WRONG = LAVA"),mal='WRONG!',bien='CORRECT!',
 cubos=[('sirope','MAPLE SYRUP'),('termo','THERMOMETER'),('alce','MOOSE'),('donut','DONUT'),('placa','THANK YOU')],
 g=[(S,'H','SORRY!! HEEELP!!',3,'susto','cae'),(S,'G','Canada?! Did you just say sorry?',3,'sorpresa','G'),('R',4),
 (Q,0,2),(S,'H',"It's sweet! It comes from a tree!",3,'ilusion','H'),(S,'G','KETCHUP!',2,'euforia','G'),(B,3),(S,'H','From a TREE... please!',2,'miedo','H'),(S,'G','TREE KETCHUP!',2,'euforia','G'),(B,2),(S,'H','It goes on PANCAKES!',2,'susto','H'),(S,'G','MAPLE SYRUP!',2,'euforia','G'),(K,2),
 (Q,1,2),(S,'H','It says 30. Beach weather!',3,'feliz','H'),(S,'G',"30?! That's FREEZING!",3,'sorpresa','G'),(S,'H','30 CELSIUS!',2,'enfado','H'),(S,'G',"What's a Celsius?!",2,'duda','G'),(B,2),(S,'G','BROKEN THERMOMETER!',2,'miedo','G'),(K,2,'CLOSE ENOUGH!'),
 (Q,2,2),(S,'H','Huge! Hairy! Blocks the road!',3,'ilusion','H'),(S,'G','MY UNCLE!',2,'euforia','G'),(B,2),(S,'H','With ANTLERS!',2,'miedo','H'),(S,'G','MOOSE!',2,'euforia','G'),(K,2),
 (Q,3,2),(S,'H',"It's round and...",2,'ilusion','H'),(S,'G','DONUT!!',2,'euforia','G'),(K,2),(S,'H','How did you...?',2,'duda','H'),(S,'G',"It's always donut.",2,'orgullo','G','donut'),
 (Q,4,3),(S,'H','What do you say when I give you syrup?',4,'ternura','H'),(S,'G','MORE!',2,'euforia','G'),(B,2),(S,'G','BIGGER!',2,'euforia','G'),(B,2),(S,'H','HURRY!! ...sorry!',2,'susto','H'),('C',3),(S,'G','...thank you?',2,'verguenza','G'),(K,3),
 (S,'H','Sorry! I had the remote all along.',4,'orgullo','H','gafas+mando'),(S,'G','CANADAAAA!!',3,'enfado','G')])
