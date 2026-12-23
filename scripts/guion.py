# guion.py - Indonesia, 1.000 tahun (larga, solo indonesio).  id|m or d:set|text      p* = planos del avance aprobado (clips s4raw-p*, misma voz), en orden sin que el contador retroceda
H = """h01|m:p01|Seribu tahun lagi, Indonesia masih ada atau tidak?
h02|m:h02|Kita buktikan. Aku tekan play.
h03|d:p12|Satu gunung meledak jam dua pagi.
h04|m:p15|Tiga puluh dua juta orang pindah pulau.
h05|d:n013|Jakarta jadi tempat menyelam.
h06|d:n051|Ibu kota baru ditelan hutan.
h07|m:n031|Lalu satu per satu, pulaunya berhenti menjawab.
h08|m:h08|Dan yang bertahan paling lama, bukan yang kamu kira.
h09|d:p03|Bukan candi.
h10|d:p07|Bukan kota.
h11|d:p14|Tapi sepotong kayu, dengan garis merah.
h12|m:h12|Kenapa kayu? Jawabannya butuh seribu tahun."""
ORDP = 'p03 p03b p04 p04b p05 p07 p07b p08 p09 p06 p06b p10 p10b p11 p12 p12b p12c p13 p14 p15 p16 p16b p17 p17b p18 p19 p20 p21 p21b p22 p23 p24 p25 p26 p26b p27'.split()
import importlib.util as _u, os as _o
_s = _u.spec_from_file_location('g4', '/home/claude/sim4/scripts/guion.py') if _o.path.exists('/home/claude/sim4/scripts/guion.py') else None
if _s: _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); _r = {r[0]: r for r in _m.rows('P')}; PR = [_r[k] for k in ORDP]
Q1 = """n001|d:ilmuwan|Dalam satu minggu, semua ahli gunung api di dunia sudah ada di sini. Dan semuanya memasang wajah yang sama.
n002|d:dermaga|Dasar danaunya naik dua meter. Pulau Samosir ikut terangkat. Dermaga ini sekarang menggantung di udara.
n003|m:n003|Kalau Toba meletus seperti dulu, ini bukan masalah Sumatra. Ini masalah seluruh dunia.
n004|d:ungsi|Jadi, satu koma satu juta orang pergi dalam sepuluh hari. Ada yang membawa kerbau. Kerbaunya tidak setuju.
n005|d:danaumalam|Empat puluh hari semua orang menunggu. Pinggir danaunya mendidih. Tidak ada yang tidur.
n006|d:semburan|Hari keempat puluh satu, jam enam pagi, danau itu meledak.
n007|d:semburan+b|Tapi bukan gunungnya. Cuma uap. Airnya naik dua kilometer, lalu turun lagi sebagai hujan hangat. Korbannya, satu warung, dan empat ribu ikan matang.
n008|d:pipauap|Monster itu tidak bangun. Dia cuma bersendawa. Dan para insinyur melihat sesuatu yang tidak dilihat orang lain. Panas gratis.
n009|m:n009|Tahun seratus tiga puluh, uap Toba menyalakan seluruh Sumatra. Gunung yang hampir mengakhiri dunia, sekarang merebus mi instan.
n010|d:warungtutup|Sari tidak sempat melihatnya. Dia meninggal di tahun seratus empat, umur seratus tiga. Warungnya tutup satu hari. Cuma satu, karena dia pasti marah kalau lebih.
n011|d:dewi|Tiangnya sekarang milik cucunya, Dewi. Dan keluarga ini punya kebiasaan aneh. Setiap ulang tahun Sari, mereka tetap menambah satu garis.
n012|d:mudik|Tahun seratus empat puluh. Setiap Lebaran, orang masih mudik ke Jakarta Utara. Naik perahu. Mereka berputar di atas rumah yang lama, lalu makan ketupat di tengah laut.
n013|d:malair|Turis menyelam ke dalam mal. Eskalatornya masih ada. Ikan-ikannya naik turun, padahal sudah lama mati lampu.
n014|d:parkir|Dan entah bagaimana, tukang parkirnya juga masih ada.
n015|m:n015|Sementara itu, di ujung timur, ada warna yang hilang. Puncak Jaya dulu punya es. Es, di khatulistiwa. Itu nyata. Es itu habis bahkan sebelum Sari masuk sekolah.
n016|d:kulkas|Potongan terakhirnya disimpan di kulkas museum. Tahun seratus delapan puluh, mati lampu.
n017|m:n017|Dan Australia datang mendekat. Serius. Lempengnya bergerak sekitar tujuh sentimeter setiap tahun. Dalam seribu tahun, tujuh puluh meter lebih dekat. Siapkan kopi.
n018|d:robotlalin|Tahun seratus sembilan puluh, robot polisi lalu lintas pertama dipasang di Surabaya. Dia bertahan empat puluh menit.
t01|d:robotlalin+b|Laporan terakhirnya cuma satu kalimat. Semua orang merasa benar.
n019|m:n019|Tahun dua ratus. Dua ratus tiga puluh juta orang. Jawa tinggal rumah bagi satu dari lima. Dan sawahnya, pelan-pelan, menjadi hutan lagi.
n020|d:jembatanmalam|Jembatan ke Sumatra makin sepi. Sampai suatu malam, kamera pengawas menangkap satu penyeberang. Dia tidak bayar tol.
n021|d:harimau|Seekor harimau. Harimau Jawa sudah lama punah. Jadi harimau Sumatra datang sendiri, jalan kaki, mengisi lowongan.
n022|d:balai|Penduduk desa langsung mengadakan rapat. Keputusannya, harimau boleh tinggal. Asal tidak ikut arisan.
t02|d:durian|Tahun dua ratus sepuluh, durian lebih mahal dari emas. Setiap pohon dijaga satpam.
t03|d:durian+b|Satu bulan kemudian, semua satpam diganti. Alasannya, bajunya tidak muat lagi.
n023|d:piala|Tahun dua ratus dua puluh dua, Indonesia akhirnya juara Piala Dunia. Memang, negara lain sudah berhenti ikut.
n024|d:piala+b|Tidak apa-apa. Pestanya tetap enam hari.
n025|m:n025|Tahun dua ratus empat puluh, ibu kota pindah lagi. Kali ini ke Sulawesi, karena letaknya di tengah. Itu alasan resminya.
n026|d:stempel|Yang hilang dalam pindahan itu cuma satu. Stempel negara. Selama sebelas tahun, semua undang-undang disahkan pakai cap jempol."""
Q2 = """n027|d:gua|Dan waktu menggali fondasinya, mereka ingat siapa yang datang lebih dulu. Di gua-gua pulau ini, ada lukisan babi yang umurnya lebih dari lima puluh ribu tahun. Salah satu gambar tertua di dunia. Itu nyata.
n028|d:gua+b|Artinya, orang di sini sudah meninggalkan tanda di dinding, jauh sebelum ada yang namanya negara. Ingat ini. Nanti penting.
n029|d:sekolah|Tahun dua ratus delapan puluh. Tujuh ratus bahasa itu akhirnya menikah. Anak-anak bicara campuran Bugis, Jawa, Papua, dan bunyi mesin cuci.
n030|d:makan|Tapi satu kalimat tidak pernah berubah, di pulau mana pun. Sudah makan?
n031|m:n031|Tahun tiga ratus. Empat belas ribu pulau, satu sinyal. Lalu satelit terakhir jatuh. Dan satu per satu, pulaunya berhenti menjawab.
n032|d:kabel|Kabel lautnya putus di tiga puluh tempat. Kapal perbaikannya cuma satu. Dan kapal itu juga perlu diperbaiki.
n033|d:presiden|Presiden mengirim pesan ke semua gubernur. Yang membalas cuma satu. Katanya, maaf, ini siapa ya?
n034|m:n034|Tidak ada perang. Tidak ada pengumuman. Negara kepulauan terbesar di dunia bubar, karena tidak ada sinyal.
n035|m:n035|Di Laut Banda, sebuah pulau kecil hidup sendiri. Namanya Run. Tahun seribu enam ratus enam puluh tujuh, Belanda memilih pulau ini, dan melepas Manhattan. Demi pala. Itu nyata.
n036|d:pala|Sekarang Manhattan jadi kolam. Dan Run masih punya pala. Jadi, siapa yang menang?
t04|m:t04|Tanpa mesin, semua orang kembali menunggu angin. Enam bulan ke timur, enam bulan ke barat. Pelaut di sini sudah memakainya sejak dua ribu tahun lalu.
n037|d:subak|Di Bali, petani bangun pagi, membuka pintu air, dan membaginya rata ke semua sawah. Sistem ini, subak, umurnya sudah seribu tahun lebih. Mereka tidak sadar negaranya hilang.
n038|d:kentongan|Tujuh belas tahun sunyi. Lalu suatu malam, di Banten, seorang anak tidak bisa tidur. Dia memukul kentongan.
n039|d:kentongan+b|Tok. Tok. Tok. Dan dari seberang laut, ada yang menjawab.
n040|m:n040|Malam berikutnya, Lampung meneruskannya ke Palembang. Palembang ke Bangka. Bangka ke Kalimantan. Pulau ke pulau, bukit ke bukit.
n041|m:n041|Dari Sabang sampai Merauke, lebih dari lima ribu kilometer. Pesannya sampai dalam tiga hari. Isinya cuma dua kata. Masih ada?
n042|d:jawab|Dan jawabannya kembali, dari empat belas ribu pulau.
n043|d:bayu|Anak itu namanya Bayu. Neneknya neneknya bernama Dewi. Di depan rumahnya ada tiang penuh garis merah. Pemukul kentongannya dibuat dari sisa kayu yang sama.
n044|d:pinisi|Tanpa bensin, kapal-kapal lama kembali. Pinisi. Orang Bugis membuatnya tanpa gambar, langsung dari ingatan. Itu nyata. Ternyata, ingatan tidak butuh sinyal.
n045|m:n045|Tahun empat ratus. Seratus tiga puluh tujuh juta orang. Tidak ada ibu kota. Yang ada, jadwal. Setiap tahun, satu pulau menjadi tuan rumah.
n046|d:sofa|Tahun ini giliran pulau dengan sembilan puluh penduduk. Presidennya tidur di sofa.
n047|d:komodo|Tahun berikutnya, giliran Pulau Komodo. Rapatnya dibatalkan. Alasannya jelas.
t05|d:rapatperahu|Lalu giliran satu pulau yang ternyata sudah tenggelam. Rapatnya tetap jalan. Semua orang berdiri di perahu.
t06|m:t06|Dan ingat harimau tadi? Di antara Bali dan Lombok, ada garis yang tidak kelihatan. Garis Wallace. Di barat, hewan Asia. Di timur, komodo. Lautnya terlalu dalam, bahkan di zaman es. Itu nyata.
t07|d:harimaupantai|Tahun empat ratus lima puluh, harimau itu sampai di pantai Bali. Dia melihat Lombok. Dia pulang.
n048|d:hobbit|Di Flores, ada penduduk yang lebih tua lagi. Dulu, ada manusia setinggi satu meter tinggal di sini. Homo floresiensis. Itu juga nyata.
n049|d:hobbit+b|Mereka bertahan di satu pulau selama puluhan ribu tahun. Negara kita, waktu Sari lahir, bahkan belum seratus.
n050|m:n050|Tahun lima ratus. Kita di tengah jalan. Seratus lima juta orang. Terakhir kali sesedikit ini, tahun enam puluhan."""
Q3 = """n051|d:tanggahutan|Dan di Kalimantan, tiga anak mencari ayam yang hilang. Mereka menemukan tangga. Tangga raksasa, di tengah hutan.
n052|d:tanggahutan+b|Para ahli yakin, ini dulu tempat ibadah. Ribuan orang datang setiap pagi, duduk, dan mendengarkan satu orang bicara berjam-jam. Ritualnya disebut, rapat.
n053|d:orangutan|Sekarang, yang duduk di kursi pimpinan seekor orangutan. Kata penduduk, keputusannya lebih cepat.
n054|d:candihutan|Ini pernah terjadi. Borobudur juga pernah hilang, tertutup abu dan hutan, selama ratusan tahun. Baru dibuka lagi tahun seribu delapan ratus empat belas. Itu nyata.
n055|d:museumid|Di museum, anak-anak melihat barang-barang kita. Sebuah helm. Sandal jepit, cuma sebelah. Dan sebuah kartu antrean, nomor empat ratus dua belas.
n056|d:macet|Gurunya bercerita. Dulu, orang duduk tiga jam di jalan, supaya bisa duduk delapan jam di kantor. Satu anak bertanya, mereka dihukum karena apa?
n057|d:kraka610|Tahun enam ratus sepuluh. Di Selat Sunda, ada yang tumbuh lagi. Cucunya.
n058|d:penjaga|Kali ini tidak ada sirene. Tidak ada satelit. Cuma satu penjaga, satu kentongan, dan empat ribu desa yang mendengarkan.
n059|m:n059|Dari pukulan pertama sampai desa terakhir, sembilan menit.
n060|d:ombakkosong|Waktu ombaknya tiba, pantainya kosong. Korban jiwa, nol. Untuk pertama kalinya dalam sejarah selat ini.
n061|d:kambing|Satu kambing menolak pergi. Kambing itu juga selamat. Tidak ada yang tahu caranya.
n062|m:n062|Karena di negeri ini, tanah punya ingatan panjang. Tahun seribu dua ratus lima puluh tujuh, Gunung Samalas di Lombok meletus begitu besar, sampai jejaknya ditemukan di es kutub utara dan selatan. Itu nyata.
n063|d:pamatan|Satu kota terkubur di sana. Namanya Pamatan. Sampai hari ini, belum ada yang menemukannya. Di tahun enam ratus lima puluh lima, seorang petani menemukan pintunya.
n064|d:pamatan+b|Di dalamnya ada mangkuk, sisir, dan sebuah papan permainan. Masih di tengah giliran. Yang hampir kalah, pasti lega.
n065|m:n065|Tahun tujuh ratus. Enam puluh tiga juta orang. Dan lihat garis pantainya. Dulu abu-abu. Sekarang, hijau.
n066|d:bakau|Bakau. Dulu ditebang untuk tambak. Sekarang tumbuh sendiri, di atas jalan tol, di atas mal, di atas bandara.
n067|d:bakau+b|Akarnya menangkap lumpur. Dan lumpur itu menaikkan tanah, hampir secepat lautnya naik. Itu bukan karangan. Bakau memang bisa begitu.
n068|d:bekantan|Penghuni barunya, bekantan. Hidungnya besar, suaranya keras, dan suka duduk di tengah jalan. Jakarta akhirnya kembali normal."""
Q4 = """n069|d:rajalaut|Tahun tujuh ratus lima puluh, nelayan Manado menarik ikan aneh, dan semua orang panik. Kecuali yang ingat sejarah. Ini raja laut. Dulu dikira sudah punah, sampai seekor muncul di pasar Manado, tahun sembilan puluh tujuh. Nyata.
n070|d:rajalaut+b|Bangsanya sudah ada sejak empat ratus juta tahun lalu. Dia melihat kita datang, ribut sebentar, lalu tenang lagi.
t08|d:lontar|Semua foto kita hilang. Semua video, semua status, semua yang kita simpan di awan. Yang masih bisa dibaca, cuma ini. Lontar. Daun, yang ditulis pakai pisau.
t09|d:lontar+b|Sebagian umurnya sudah ratusan tahun, bahkan sebelum cerita ini dimulai. Daun menang melawan awan.
n071|m:n071|Tahun delapan ratus. Empat puluh delapan juta orang. Lampunya kecil, dan jaraknya jauh. Tapi setiap malam Sabtu, semua kentongan berbunyi.
n072|d:absen|Bukan karena bahaya. Cuma absen. Kami masih di sini. Kalian?
n073|d:jamkaret|Satu pulau selalu menjawab terlambat. Jam karet juga selamat.
n074|d:rendang|Rendang juga selamat. Setiap nenek masih bilang, resep tetangga itu salah.
n075|d:batik|Batik juga. Di motif yang baru, ada gambar yang tidak dipahami siapa pun. Satu titik, dengan tiga garis lengkung. Kata orang tua, itu simbol kuno untuk harapan.
n076|d:wayang|Dan setiap malam, dalang menceritakan kisah lama. Tentang raksasa kecil yang tinggal di saku setiap orang, dan memakan waktu mereka. Anak-anak menjerit.
n077|d:kartuaus|Tahun delapan ratus lima puluh, ada kartu pos dari Australia. Kami sudah enam puluh meter lebih dekat. Kapan main ke sini?
n078|m:n078|Tahun sembilan ratus. Jawa sekarang rumah bagi tiga juta orang. Dulu, satu kota saja lebih ramai dari itu.
t10|d:apunglama|Dan kampung yang menolak pindah itu? Masih mengapung. Sekolahnya masih mengejar murid yang sama malasnya.
n079|d:perahucat|Tapi setiap tahun, ke tempat yang dulu namanya Jakarta Utara, satu perahu selalu datang. Membawa satu kuas, dan satu kaleng cat merah.
n080|d:tiangpanjang|Tiangnya sudah disambung dua puluh kali. Garisnya sembilan ratus. Dibuat oleh lebih dari tiga puluh generasi, yang tidak pernah saling bertemu.
n081|m:n081|Dan ini dia. Tahun seribu. Dua puluh delapan juta orang. Tiga belas ribu pulau. Satu peta.
n082|d:sari2|Seorang anak turun dari perahu. Umurnya tujuh tahun. Namanya Sari. Di keluarga ini, selalu ada satu Sari.
n083|d:sari2+b|Dia mencari garis terakhir. Mengangkat kuasnya. Lalu berhenti.
n084|d:garissama|Airnya tidak naik. Untuk pertama kalinya dalam seribu tahun, garis yang baru jatuh tepat di atas garis yang lama.
n085|d:ibu|Ibunya menangis. Sari tidak mengerti kenapa. Dia cuma bilang, berarti catnya hemat.
n086|m:n086|Jadi, bagian mana yang tersisa? Bukan ibu kotanya. Bukan kotanya. Bahkan bukan pulaunya. Hampir empat ribu sudah tenggelam.
n087|d:pantaimalam|Yang tersisa adalah orang yang memukul kayu di malam hari. Dan orang di seberang laut, yang selalu menjawab.
n088|m:n088|Kalau kentongan itu berbunyi malam ini... kamu jawab apa?"""
Q = '\n'.join((Q1, Q2, Q3, Q4))
SRC = dict(h01=('p01', .3, 1.3), h03=('p12', 1.2, 1.), h04=('p15', 2.6, 1.3), h05=('n013', .6, 1.), h06=('n051', 2.4, 1.), h07=('n031', 5.2, 1.2), h09=('p03', .4, 1.), h10=('p07', .5, 1.), h11=('p14', 1.0, 1.))
hook = lambda: [l.split('|') for l in H.splitlines()]
new = lambda: [l.split('|') for l in Q.splitlines()]
rows = lambda: hook() + [list(r) for r in PR] + new()
if __name__ == '__main__':
    R = new(); print(len(rows()), 'filas;', len(R), 'nuevas;', sum(r[1][0] == 'm' for r in R), 'mapas;', len({r[1].split('+')[0] for r in R if r[1][0] == 'd'}), 'decorados;', sum(len(r[2]) for r in R + hook()), 'letras')
