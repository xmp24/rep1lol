# guion.py - USA, 1,000 years (long).  id|m or d:set|text      u* = shots of the approved preview (already rendered, same voice)
H = """h01|m:u02|Will the United States still exist in one thousand years?
h02|m:h02|Let's press play.
h03|d:u06|The west runs out of water.
h04|d:u20b|The ground breaks.
h05|m:u14|The biggest river in the country changes its address.
h06|d:q001|A border goes right through somebody's kitchen.
h07|m:u31|One by one, the stars come off the flag.
h08|d:q062|Until there's only one left.
h09|m:h09|Which one? You're not going to guess it.
h10|d:u03b|And through all of it, there's a letter, written by a seven-year-old girl, that nobody has answered.
h11|d:q117|It asks one question. Is our house still here?
h12|m:h12|It takes a thousand years to get the answer."""
import importlib.util as _u, os as _o
_s = _u.spec_from_file_location('g4', '/home/claude/sim4/scripts/guion.py') if _o.path.exists('/home/claude/sim4/scripts/guion.py') else None
if _s: _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); UR = [r for r in _m.rows('U') if r[0] not in ('u01', 'u02')]
Q1 = """q001|d:kitchen|The line comes in through the kitchen window, and goes out through the bathroom. Cal makes his coffee in the Plains, and drinks it in the Lakes.
q002|d:kitchen+b|The guards have to check his papers every time he goes to the fridge. He has to declare the eggs.
q003|d:kitchen+c|After one month, they stop pretending. The two guards have lunch at Cal's house every day. One on each side of the table.
q004|d:letter2|And before he goes to bed, Cal copies June's letter on new paper, and puts it back in the mailbox. On the back he writes, copy this again when it gets old.
q005|m:q005|Because this is happening everywhere. Five new countries. Thousands of miles of new borders. And almost nobody who really wanted them.
q006|d:money5|There are five kinds of money now. All five are called the dollar. And all five say that the others are fake.
q007|d:knox|Then there's the gold. Fort Knox holds about four and a half thousand tons of it. That's real. So, whose is it now?
q008|d:knox+b|In year one hundred and twenty-eight, all five presidents go down together, and open the door. It's all there. And that's when they find out that nobody wants gold. They want water.
q009|d:books|They even split the biggest library in the world. In alphabetical order. For two hundred years, nobody in the Lakes can find out how a mystery ends.
q010|d:thanks|The hardest day of the year is Thanksgiving. Millions of people need a visa to visit their own grandmother.
q011|d:biggame|And the big game in February is now an international match. It's the only day when the whole map still does the same thing, at the same time.
q012|m:q012|Every new country has one thing that the others need. The Lakes have the water. The Plains have the bread. The Coast has the ports. The Pacific has the machines. And the Desert has sand.
q013|d:mirrors|At least, that's what everybody says. In year one hundred and forty, the Desert covers its sand with mirrors. Ten years later, it's selling light to the other four.
q014|d:mirrors+b|The poorest country on the map is now the richest. They send the others a card. It only has one word. Sunny.
q015|d:vegas|Las Vegas fights the sand for sixty years. Then one casino has a better idea. It stops sweeping.
q016|d:vegas+b|A tourist puts a coin in the last slot machine, and wins eleven million dollars. In a kind of dollar that nobody has used since before his father was born.
q017|d:hurricane|The Coast has another problem. In twenty twenty, there were so many storms that they ran out of names, and had to use the Greek alphabet. That was real.
q018|d:hurricane+b|By year one hundred and fifty, they run out of Greek. So they start naming them after people's ex-husbands. The warnings have never worked so well.
q019|d:neworleans|New Orleans moves. The whole city, ninety kilometers up the river, music included. The funeral for the old one lasts nine days.
q020|m:q020|And Florida is an archipelago. The Keys are in the north now.
q021|d:gators|The alligators are thrilled.
q022|d:chicago|The biggest city on the continent is Chicago. In nineteen hundred, this city turned its own river around, and made it flow backwards. So nobody here thinks that anything is impossible.
q023|d:chicago+b|Except snow. The last snow fell in one hundred and seventy-one. There's a shop that sells it in jars.
q024|d:robotpres|The Pacific elects a computer. It's the first president in history that reads the whole law before signing it.
q025|d:robotpres+b|It resigns on the second day.
q026|m:q026|In one hundred and sixty-one, it almost goes wrong. The Lakes raise the price of water. So the Plains close the silos.
q027|d:shelves|For eleven days, there's water and no bread on one side. And bread, and no water, on the other.
q028|d:bridge2|It could have been a war. It ends in the middle of a bridge over the Mississippi, with two women, one bucket, and one loaf of bread.
q029|d:bridge2+b|They call it the Sandwich Treaty. It's the most important document of the century, and it has a grease stain on it."""
Q2 = """q030|m:q030|But under the Plains, something is running out. There's an enormous lake down there that nobody can see. It's called the Ogallala. It took thousands of years to fill. We've been emptying it for less than a hundred. That's real, too.
q031|d:dust|Year two hundred and six. The wells go dry, and the wind does the rest.
q032|d:dust+b|It has happened before. In nineteen thirty-four, dust from the Great Plains fell on ships in the middle of the Atlantic Ocean.
q033|d:amish|There's one group of people who barely notice. They already lived without the grid, without the wells, and without the news. The Amish. And their numbers double about every twenty years. That's a real figure.
q034|d:amish+b|By year two hundred and fifty, everybody wants to learn how they do it. They're very polite about it. They say, you could start by getting up at five.
q035|d:bison5|When people leave the Plains, somebody else comes back. There used to be tens of millions of bison here. By the end of the eighteen hundreds, there were fewer than a thousand.
q036|d:bison5+b|By year three hundred, there are twelve million again. They don't have visas. They walk through the border like it's a suggestion.
q037|m:q037|Now, I know what you're waiting for. Yellowstone.
q038|d:yellow|There's a giant volcano under that park. Everybody in the simulation is waiting for it. There are songs about it. There's a countdown.
q039|d:yellow+b|And in a thousand years, it does absolutely nothing. That's what the scientists had said. Nobody invited them to the party.
q040|d:liberty|In New York, the water has covered the island of the Statue of Liberty. So they take her apart.
q041|d:crates|It isn't the first time. In eighteen eighty-five, she came from France in three hundred and fifty pieces. Somebody still has the instructions.
q042|d:liberty+b|They put her back together on a hill, in New Jersey. New York has never forgiven it.
q043|d:subway|The subway never closes. It's full of fish now. They're also late.
q044|d:goldengate|In San Francisco, there's a bridge that somebody has been painting, without stopping, for more than three hundred years. In year two hundred and ninety, the last painter retires.
q045|d:goldengate+b|It holds on for another fifty. And one night it goes into the bay, very politely, with nobody on it.
q046|m:q046|And the place that everybody forgot is doing great. Alaska. Year three hundred. Eighteen million people, and the best wine on the continent.
q047|d:anchorage|There's a beach in Anchorage. The water is terrible. Nobody will admit it.
q048|m:q048|And with every generation, another star comes off the flag. Some states vote. Some just stop answering the phone.
q049|d:sewing|There's a woman in Philadelphia whose whole job is taking stars off. Her mother did it before her. She has never sewn one on.
q050|d:texas|Texas leaves three times. It comes back twice, because it had forgotten something.
q051|d:hawaii|Hawaii sends a postcard. It says, we're fine. We've been fine for a while.
q052|d:whitehouse|In year three hundred and forty-five, the White House becomes a hotel. The Oval Office is the breakfast room.
q053|d:whitehouse+b|There's a red button on the desk. If you press it, somebody brings you a waffle.
q054|m:q054|Year three hundred and forty. Twenty stars. Year three hundred and ninety. Seven. Year four hundred and twelve. One.
q055|m:q055|The last state of the United States of America is Nebraska.
q056|d:nebraska|Nobody planned it. They just never got around to leaving. One morning they look up, and they're the whole country.
q057|d:senate2|It has a Senate, with two senators. They haven't spoken to each other in nine years.
q058|d:army40|It has an army, with forty people in it. On Tuesdays it's thirty-eight, because of choir.
q059|d:gympres|And it has a president, who is also the gym teacher. The State of the Union is at halftime.
q062|d:oneflag|And the flag has one star. The children say that it's much easier to draw."""
Q3 = """q063|m:q063|Year five hundred. There are forty-five countries on this map. And they're starting to have a problem that nobody expected.
q064|d:oldtext|A teacher in Chicago shows her class a very old text. Nobody understands it. It's a text message.
q065|d:beowulf|It's normal. A thousand years ago, English looked like this. That's the first line of Beowulf. That's English. You're reading your own language.
q066|d:interpreter|By year five hundred and fifty, people from Boston and people from Los Angeles need an interpreter. Some people say that they always did.
q067|d:baseball|Baseball survives. Nobody remembers who wrote the rules. There's a game that started in year four hundred and fifty-eight, and it isn't over yet.
q068|d:rushmore|And some things don't change at all. The faces on Mount Rushmore lose about one inch every ten thousand years. After all this time, they look perfect.
q069|d:rushmore+b|There's just one problem. Nobody agrees on who they were. The most popular theory is that they were a band.
q070|d:canyon|The Grand Canyon is thirty centimeters deeper. It hasn't noticed us.
q071|d:crypt2|And do you remember that steel door, near Atlanta? In year six hundred and thirty, somebody finds it. The sign says, do not open until the year eighty-one thirteen.
q072|d:crypt2+b|They look at the calendar. They still have five thousand four hundred years to go. So they leave a chair in front of it, for whoever comes next.
q073|m:q073|By year six hundred and fifty, there are sixty-one countries. Some are the size of France. One of them is a parking lot in Ohio.
q074|d:parkking|It has a king. He also washes cars.
q075|m:q075|And then, in year six hundred and eighty-eight, it starts to rain.
q076|d:rain1861|This has happened before, too. In the winter of eighteen sixty-one, it rained in California for about six weeks. The Central Valley turned into a sea, and the governor went to his inauguration in a rowboat.
q077|m:q077|This time, it isn't one valley. It's half of the map.
q078|d:roofwait|On the third night, there are eleven million people on the roofs. And every one of them is thinking the same thing. The nearest help is in another country.
q079|d:boatsnight|And then, they see the lights.
q080|d:boatsnight+b|Boats from the Lakes. Bread from the Plains. Batteries from the Desert. Nobody asks for a passport. Nobody even mentions it.
q081|d:army40+b|And the first ones to arrive are the United States of America. All forty of them.
q082|d:sandbags|For forty days, sixty-one countries pile up sandbags on the same wall.
q083|d:sandbags+b|And when the water finally goes down, somebody says it. This would be easier, if we did it all the time.
q084|d:gym2|There's a very long silence. And then, everybody looks at Nebraska.
q085|d:gym2+b|Nebraska clears its throat. And it says, well. We still have the paperwork.
q086|m:q086|So in year seven hundred and two, there's a line around this map again. It isn't the same country. There's no big capital, and no big army. There's one promise. If the water comes, we come.
q087|d:sewing+b|In Philadelphia, a woman opens a letter, and reads it three times. For the first time in almost six hundred years, somebody needs her to put stars on. She has to look for the instructions.
q088|d:naming|They can't agree on a name. They argue about it for eleven years. In the end, they keep the old one. The signs were already made.
q089|d:mooflag|By the way, there are six more flags. They're on the Moon. And after all these years in the sun, they're probably completely white. That may already be true today.
q090|d:route|Route sixty-six is a hiking trail now. It takes four months. And the best pie is still in the same place.
q092|d:cheese|Ships start arriving from Europe again. They ask if there's any land. There's a lot of land. They ask if there's any cheese. That's a longer conversation.
q093|d:detroit|Detroit builds cars again. They're slow, they're beautiful, and they run on sunlight. The top speed is a horse. They checked.
q094|d:forest|And in the Desert, one woman decides to plant a forest. It takes ninety years. She never gets to see a single tree that's taller than her.
q095|d:forest+b|There's no statue of her. There's a bench. It's in the shade.
q096|m:q096|And the line with Canada? For centuries, people kept cutting a strip in the forest, six meters wide, only so that you could see where the border was. That's real. You can go and look at it.
q097|d:slash|One spring, nobody comes to cut it. Ten years later, two friends with a map spend a whole weekend looking for Canada. They were in it.
q098|d:bill|And there's one dollar again. On the back, there's a picture of a sandwich.
q091|m:q091|Year nine hundred. Two hundred and ten million people. Sixty-one stars. They still argue about everything. The water. The game. The pie. But when it rains, they come."""
Q4 = """q110|m:q110|And that brings us to year one thousand. Back to Kansas, right on the Missouri line.
q111|d:home1000|There's no fence here now. There hasn't been one for three hundred years. And the road isn't a road anymore. It's a small river, with frogs in it.
q112|d:box1000|But the mailbox is still here. The post has been changed eleven times. And the box, four times. So, is it the same mailbox?
q113|d:box1000+b|That's exactly the question.
q114|d:girl1000|A girl opens it. She's seven years old. And inside, there's a copy, of a copy, of a copy of a letter.
q117|d:letter1000|Is our house still here?
q118|d:house1000|She turns around and looks at it. The roof is from the Desert. The windows are from the Lakes. The door is from the Pacific. And the kitchen used to be an international border.
q119|d:write1000|So she takes a pencil. And after one thousand years, June gets her answer.
q120|d:answer1000|Yes. But we fixed it a lot.
q121|m:q121|Which state would be your last one standing?"""
Q = '\n'.join((Q1, Q2, Q3, Q4))
SRC = dict(h01=('u02', 0., 1.4), h03=('u06', .6, 1.), h04=('u20b', 1.2, 1.), h05=('u14', 1.4, 1.2), h06=('q001', 1.0, 1.), h07=('u31', 2.2, 1.), h08=('q062', .4, 1.), h10=('u03b', .3, 1.), h11=('q117', 0., 1.))
hook = lambda: [l.split('|') for l in H.splitlines()]
new = lambda: [l.split('|') for l in Q.splitlines()]
rows = lambda: hook() + [list(r) for r in UR] + new()
if __name__ == '__main__':
    R = rows(); w = sum(len(r[2].split()) for r in R); print(len(R), 'filas', w, 'palabras', round(w / 168 + len(R) * .25 / 60, 1), 'min aprox', sum(r[1][0] == 'm' for r in new()), 'mapas nuevos', len(new()), 'nuevas'); [print(n, len(q.splitlines()), sum(len(l.split('|')[2]) for l in q.splitlines())) for n, q in (('H', H), ('Q1', Q1), ('Q2', Q2), ('Q3', Q3), ('Q4', Q4))]
