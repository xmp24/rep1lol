# id|module:scene|text   (m: globe map s4map, d: 3D set). One Fish call per video; lines are cut by word times.
W = """w01|m:all|This is everyone. Eight point three billion people, on one planet. I'm going to press play, and let it run for a thousand years.
w02|m:three|At the end, three places on this map still have their lights on. One of them does not exist yet.
w03|d:nursery|Year one. Three hundred and sixty thousand babies are born today. And the same again tomorrow.
w04|d:lagos|By year twenty-three, one in four people on Earth is African. Lagos opens a new school every morning, and every one is full by lunch.
w05|m:peak|Then, in year fifty-eight, the number on the screen does something nobody alive has ever seen. It goes down.
w06|d:lastclass|There is no war. There is no virus. There are just fewer birthday parties. This school had nine hundred students. Now it has one.
w07|d:venice|By year one hundred and twenty, the sea has taken the ground floor. So people move up one floor, and take a boat to work.
w08|m:dark|And then, in year two hundred and fourteen, half of these lights go out. All of them, in one night.
w09|d:window|Except for one window."""
O = """o01|m:borders|There are more than one hundred and ninety countries on this map. Tonight, at midnight, I delete every border.
o02|m:merge|Nobody dies. Nothing moves. Eight point three billion people just wake up in the same country.
o03|d:gate|Day one. At the border, the guards open the gate, look at each other, and realize that nobody told them what to do next.
o04|d:flags193|Outside the United Nations, one hundred and ninety-three flags come down. Somebody has to design the new one. The first fight starts after nine minutes.
o05|d:tanks|In one year, the world spent almost three trillion dollars on its armies. Now every soldier on Earth has the same boss. So who are the tanks for?
o06|m:capital|Then comes the question that breaks everything. Where is the capital? By the end of the day, thirty-three cities have raised their hand.
o07|d:ballot|The first election has almost six billion voters. The ballot paper is forty meters long.
o08|d:line|And on day one hundred, somebody walks into the middle of a street with a bucket of white paint... and draws a line."""
U = """u01|m:night|This is the United States tonight. Three hundred and forty-two million people, fifty states, one map. I'm going to let it run for a thousand years.
u02|m:shape|I won't tell you how it ends. But look at this shape one more time. In this simulation, it's the last time you'll see it.
u03|d:mailbox|Year one. Kansas, right on the Missouri line. June Keller is seven, and her homework is to write a letter to the future.
u03b|d:mailbox+b|She only has one question. Is our house still here? She puts it in the mailbox, because she is seven, and that's how mail works.
u04|d:crypt|She's not the first one to try. In a basement near Atlanta there's a steel door that was sealed in nineteen forty. Nobody is supposed to open it until the year eighty-one thirteen.
u04b|d:crypt+b|Behind it there's a machine built to teach English to whoever opens the door. Just in case nobody speaks it anymore.
u05|m:births|Now, the first surprise. Around twenty thirty, more Americans will die every year than are born. That part is not my simulation. That's the official forecast.
u06|d:mead|And here's the second one. This is Lake Mead, the largest reservoir in the country. In August of twenty twenty-six, it fell to the lowest level ever recorded.
u06b|d:mead+b|Around forty million people depend on this river. So the simulation asks a very simple question. What if the snow just doesn't come?
u07|m:colorado|Year nineteen. The Colorado River stops before it reaches the farms of Arizona. Not forever. Just for one summer. But one summer is enough.
u08|d:suburb|You can't sell a house that has no water. So people stop trying. They lock the door, leave the keys in the mailbox, and drive.
u09|d:convoy|By year thirty-four, almost ten million people have left the Southwest. It's one of the biggest moves in American history, and it happens at fifty-five miles an hour.
u10|m:lakes|And most of them go to the same place. Because about one fifth of the fresh water on the surface of the Earth is sitting right here.
u11|d:buffalo|Detroit. Cleveland. Buffalo. Cities that lost half of their people are suddenly out of bricks. In year forty, the most expensive street in America is in Buffalo.
u11b|d:buffalo+b|June is forty-six now. She builds houses there. She gets eleven offers before the roof is even on.
u12|m:missi|Then the middle of the map starts to move. The Mississippi has been trying to change its course for a very long time. A few steel gates in Louisiana hold it in place.
u13|d:gates|Year fifty-two. Two floods that should each come once in a hundred years arrive in the same spring. At four in the morning, gate number six gives up.
u13b|d:gates+b|By breakfast, the biggest river in the country has a new address.
u14|m:jump|The water takes the short way to the ocean. New Orleans wakes up next to a river that is leaving. And behind it, the salt water starts coming in.
u15|d:stranded|The ships sit in the mud. In nine days, the tap water tastes like the sea. And all that grain coming down from the Midwest has nowhere to go.
u16|d:silos|In Kansas, the silos are so full that farmers pour the corn into the parking lot of the high school.
u17|m:year60|Year sixty. Still one country, still one flag. But it's not really one economy anymore. It's five of them, and they have stopped agreeing on the bill.
u18|d:miami|Down in Miami, the ocean doesn't break down the door. It comes up through the drains. Quietly. Twice a day.
u18b|d:miami+b|By year seventy, the mail comes by boat. So does the pizza. And the weather report has a new column, called street.
u19|m:tide|The state makes two lists. Towns it will defend, and towns it won't. People find out which list they're on by looking at the map.
u20|d:quake|And the West Coast isn't laughing. The last giant earthquake here was in January of seventeen hundred. We know the date, because the wave was written down in Japan.
u20b|d:quake+b|Year eighty-eight. A Tuesday. The ground shakes for almost four minutes.
u21|m:shake|From northern California to Canada, they start checking the bridges. It's quick. Most of them are not there.
u22|d:relief|Help comes from Idaho. From Canada. From Japan. And from the capital comes a form. It has sixty-one pages.
u23|d:gym|So three states meet in a school gym in Portland. They agree on one budget, one water plan, and one phone number. And everyone in that room repeats the same sentence.
u24|m:pacific|This is not a new country. This is definitely not a new country.
u25|m:five|Less than ten years later, there are five of them. The lakes. The coast. The plains. The desert. And the Pacific.
u26|d:solar4|Nobody fires a shot. Nobody burns a flag. They just stop sending each other money.
u27|d:mailbox+c|Year one hundred and eighteen. June is gone. Her great-grandson, Cal, is cleaning out the old house, and behind the mailbox he finds a letter that nobody ever picked up.
u28|d:letter|Is our house still here? It is. But look at the road.
u29|m:line118|There's a fence across it now. On one side, the plains. On the other side, the lakes. And the new line runs straight through one house.
u30|d:fence|Two guards who went to the same high school are standing in Cal's front yard. And both of them have the same question. Which country do you live in?
u31|m:star|That is the day, in year one hundred and eighteen, when the first star comes off the flag."""
P = """p01|m:malam|Inilah Indonesia malam ini. Dua ratus delapan puluh tujuh juta orang, lebih dari tujuh belas ribu pulau, satu negara. Sekarang aku percepat waktunya, seribu tahun ke depan.
p02|m:pulau|Aku tidak akan bilang siapa yang bertahan. Tapi satu hal saja. Seratus tahun lagi, pulau ini bukan lagi pusat segalanya.
p03|d:candi|Kedengarannya mustahil? Lihat Borobudur. Umurnya sudah lebih dari seribu tahun. Kerajaan yang membangunnya hilang. Batunya masih di sini.
p03b|d:candi+b|Jadi pertanyaannya bukan apakah Indonesia bisa bertahan. Pertanyaannya, bagian mana yang tersisa.
p04|d:angke|Tahun pertama. Di pesisir Jakarta Utara, seorang bayi lahir. Namanya Sari. Hari itu, bapaknya menandai tinggi air laut di tiang rumah, pakai cat merah.
p04b|d:angke+b|Satu garis, setiap ulang tahun. Cuma iseng. Dia belum tahu garis itu akan sampai di mana.
p05|m:turun|Masalahnya, yang bergerak bukan cuma lautnya. Tanahnya juga turun. Di Jakarta Utara, sekitar tiga setengah sentimeter setiap tahun.
p06|d:tanggul|Rencana aslinya memang besar. Sebuah tanggul raksasa di utara Jawa, sepanjang lima ratus tiga puluh lima kilometer.
p06b|d:tanggul+b|Di simulasi ini, tanggul itu baru selesai di tahun ketiga puluh satu. Sayangnya, air tidak bisa disuruh menunggu.
p07|d:nusantara|Sementara itu, di Kalimantan, ibu kota baru mulai terisi. Targetnya satu koma sembilan juta orang pada tahun dua ribu empat puluh lima.
p07b|d:nusantara+b|Masalahnya, kota baru butuh alasan untuk didatangi. Sejauh ini, alasan terbesarnya masih satu. Disuruh atasan.
p08|m:jawa|Tapi di tahun kedua puluh empat, lebih dari separuh orang Indonesia masih tinggal di satu pulau. Semua telur, di satu keranjang yang makin rendah.
p09|d:tiang|Sari sekarang dua puluh tiga tahun. Garis merah di tiang itu sudah setinggi pinggangnya.
p10|d:krakatau|Lalu, di Selat Sunda, seorang anak tumbuh terlalu cepat. Namanya Anak Krakatau.
p10b|d:krakatau+b|Tahun dua ribu delapan belas, gunung ini longsor, dan tingginya tinggal seratus sepuluh meter. Di tahun keempat puluh, dia sudah lebih tinggi dari sebelumnya.
p11|m:suara|Induknya meletus tahun seribu delapan ratus delapan puluh tiga. Suaranya terdengar sampai hampir lima ribu kilometer. Kira-kira dari Jakarta sampai ke tengah Australia, dan masih lanjut.
p12|d:letusan|Tahun keempat puluh tujuh. Jam dua pagi. Giliran anaknya.
p12b|d:letusan+b|Tapi kali ini ada sirene. Dalam empat puluh menit, ratusan ribu orang sudah ada di atas bukit sebelum air datang.
p12c|m:abu|Abunya jatuh di Lampung, di Banten, dan di kapal-kapal di tengah laut. Selama dua hari, siang kelihatan seperti malam.
p13|m:ombak|Ombaknya sampai juga ke Jakarta. Kecil. Tapi tanahnya sudah terlalu rendah, dan satu bagian tanggul menyerah.
p14|d:bukit|Pagi itu, Sari berdiri di atas bukit. Yang dia bawa cuma satu, sepotong tiang rumah dengan empat puluh tujuh garis merah.
p15|m:pindah|Dan di sinilah petanya berubah. Orang tidak pulang. Mereka pindah. Tiga puluh dua juta orang, dalam sepuluh tahun.
p16|d:kapal|Kapal penuh setiap malam. Ke Kalimantan, ke Sulawesi, ke Papua. Isinya tukang bakso, guru matematika, dan terlalu banyak ayam.
p16b|d:kapal+b|Di dermaga, hampir semua orang membawa benda yang sama. Kunci rumah, untuk rumah yang sudah tidak ada.
p17|d:warung|Sari buka warung di Balikpapan. Potongan tiang itu dia pasang di depan pintu. Semua pelanggan mengira itu hiasan.
p17b|d:warung+b|Sekarang, di satu jalan saja, ada soto Lamongan, rendang Padang, dan bubur Manado. Hasilnya bisa ditebak. Tidak ada yang kurus lagi.
p18|m:bahasa|Lalu muncul masalah yang lucu. Lebih dari tujuh ratus bahasa daerah sekarang tinggal bertetangga.
p19|d:pasar|Di pasar ini, satu ikan bisa ditawar dalam sebelas bahasa sebelum sarapan. Yang menang tetap ibu-ibu.
p20|m:hilang|Tahun kedelapan puluh. Peta harus dicetak ulang. Lebih dari dua ribu dua ratus pulau sudah tidak ada di halaman mana pun.
p21|d:apung|Hampir semuanya kosong. Tapi satu kampung di Kepulauan Seribu menolak pindah. Jadi rumahnya dibuat mengapung.
p21b|d:apung+b|Sekolahnya juga. Kalau ada murid yang bolos, sekolahnya yang datang ke rumah.
p22|d:jembatan|Tahun kesembilan puluh tujuh. Jawa dan Sumatra akhirnya tersambung. Sekarang kamu bisa jalan kaki dari Jakarta ke Medan. Lama, tapi bisa.
p23|d:pita|Yang memotong pitanya seorang nenek berumur sembilan puluh enam tahun. Gunting di tangan kanan. Sepotong kayu tua di tangan kiri.
p24|m:sambung|Di peta, semuanya kelihatan baik. Kota baru di timur, jembatan di barat. Dan Jawa sekarang cuma rumah bagi satu dari empat orang.
p25|m:toba|Semua orang melihat ke kota-kota baru. Tidak ada yang melihat ke sini. Danau Toba.
p26|d:danau|Tempat ini bukan danau biasa. Ini kawah. Sekitar tujuh puluh empat ribu tahun lalu, di sini terjadi salah satu letusan terbesar yang pernah diketahui manusia.
p26b|d:danau+b|Di tengahnya ada pulau, namanya Samosir. Pulau itu didorong naik dari bawah, oleh magma yang tidak pernah benar-benar pergi.
p27|d:nelayan|Tahun seratus dua belas. Seorang nelayan memasukkan tangannya ke air, lalu cepat-cepat menariknya lagi. Airnya panas."""
V = dict(W=W, O=O, U=U, P=P); LANG = dict(W='en', O='en', U='en', P='id')
def rows(v): return [l.split('|') for l in V[v].splitlines()]
# delivery: calm by default, a few marks only
TAG = dict(w01='[calm, confident, narrating a documentary]', w05='[intrigued]', w08='[serious]', w09='[soft]', o01='[calm, confident, narrating a documentary]', o05='[amused]', o08='[serious, slower]', u01='[calm, confident, narrating a documentary]', u13='[serious]', u16='[amused]', u20b='[serious]', u24='[amused]', u27='[warm]', u31='[serious]', p01='[tenang, percaya diri, seperti narator dokumenter]', p10='[penasaran]', p12='[serius]', p14='[lembut]', p19='[geli]', p25='[serius]')
def text(v): return '\n'.join((TAG[k] + ' ' if k in TAG else '') + t for k, _, t in rows(v))
if __name__ == '__main__':
    import sys
    for v in V: print(v, len(rows(v)), len(text(v).split()), len(text(v).encode()))
    if len(sys.argv) > 1: print(text(sys.argv[1]))
