# comp8.py - counter, cards and pins of Indonesia, 1.000 tahun (larga; machinery of comp4)
import comp4 as C; from comp4 import *
import guion as GU
TOT = max(v[3] for v in SH.values()); ORD = [k for _, k in VZ['v']['O']]; IX = {k: i for i, k in enumerate(ORD)}
Y_ = dict(h01=1, h02=1, h03=47, h04=(47, 56), h05=150, h06=560, h07=312, h08=900, h09=1000, h10=1000, h11=1000, h12=(1, 1000),
 p03=1, p04=1, p05=(1, 12), p07=(15, 19), p08=24, p09=24, p06=(24, 27), p06b=(27, 31), p10=(31, 34), p10b=(34, 40), p11=40, p12=47, p15=(47, 56), p16=(50, 56), p17=57, p18=(57, 65), p19=66, p20=(66, 80), p21=82, p22=97, p24=(97, 111), p25=111, p27=112,
 n001=112, n004=112, n006=112, n008=(112, 130), n009=130, n010=130, n011=(130, 138), n012=140, n013=150, n015=(160, 176), n016=180, n017=182, n018=190, n019=(190, 200), n020=203, n022=205, t02=210, n023=222, n025=240, n026=(240, 251), n027=252, n029=280, n031=(300, 312), n032=313, n034=(313, 320), n035=322, n037=326, n038=329, n044=(330, 380), n045=(380, 400), n046=401, n047=402, t05=403, t06=(403, 450), t07=450, n048=(450, 470), n050=500, n051=560, n054=562, n055=580, n056=580, n057=610, n062=(610, 650), n063=655, n065=(655, 700), n066=700, n069=750, t08=760, n071=800, n074=(800, 830), n075=835, n076=840, n077=850, n078=(850, 900), n079=(900, 960), n080=970, n081=1000)
_d = {}; cur = 1; LAST = 1
for k in ORD:
    v = Y_.get(k); cur = v if v is not None else (cur[1] if isinstance(cur, tuple) else cur); _d[k] = cur
    if k[0] != 'h': a_, b_ = (cur if isinstance(cur, tuple) else (cur, cur)); assert a_ >= LAST or k in ('p16', 'p18', 'p20'), (k, a_, LAST); LAST = max(LAST, b_)
_lo = 1
for k in ORD:   # nunca retrocede
    if k[0] == 'h': continue
    a_, b_ = (_d[k] if isinstance(_d[k], tuple) else (_d[k], _d[k])); a_, b_ = max(a_, _lo), max(b_, _lo); _d[k] = (a_, b_) if b_ > a_ else a_; _lo = b_
def yr8(s, t, D): v = _d[s]; return v if not isinstance(v, tuple) else v[0] + (v[1] - v[0]) * sm(t, .3, D * .85)
dot = lambda x: f'{x:,.0f}'.replace(',', '.')
def hud(s, t, D):
    y = yr8(s, t, D); q = round((SH[s][2] + t * 60) / TOT, 3); a, b = 'TAHUN', dot(int(y + 1e-6)); pop = dot(int(at('indo', 'population', max(1, y)))); v3 = f"{at('indo', 'java_pct', max(1, y)):.0f}%"
    def mk(): c = panel(660, 62, None, k=HK); c.rr((8, 5, 150, 67), 9, INK + (255,)); c.rect((130, 5, 150, 67), INK + (255,)); c.t((79, 12), a, 'Bold', 13, TB['P'], 'ma'); c.t((79, 26), b, 'Bold', 32, (255, 255, 255), 'ma'); c.t((168, 13), 'PENDUDUK INDONESIA', 'Bold', 13, GR); c.t((168, 30), pop, 'Bold', 27, INK); c.rect((431, 16, 432, 56), (215, 207, 190)); c.t((450, 13), 'TINGGAL DI JAWA', 'Bold', 13, RED); c.t((450, 30), v3, 'Bold', 27, INK); c.rr((8, 70, 668, 75), 2, (255, 255, 255, 130)); c.rr((8, 70, 8 + max(5, 660 * q), 75), 2, RED + (255,)); return c
    return sprite(('hud', a, b, pop, v3, q), mk)
C.TAGS['p09'] = (C.TAGS['p09'][0], 'Tahun 24'); C.TAGS['p16'] = (C.TAGS['p16'][0], 'Simulasi, tahun 56')
T_ = {k: C.TAGS[k] for k in C.TAGS if k[0] == 'p'}
T_.update(p03=('Borobudur, Jawa Tengah', 'Dibangun sekitar abad ke-9'), n001=('Danau Toba, tahun 112', 'Pos pengamatan'), n002=('Pulau Samosir', 'Naik dua meter'), n004=('Sumatra Utara', '1,1 juta orang, 10 hari'), n005=('Danau Toba', 'Hari ke-40'), n006=('Hari ke-41', 'Pukul 06.00'), n008=('PLTP Toba', 'Panas gratis'), n010=('Balikpapan', 'Warung Sari'), n011=('Dewi, cucu Sari', 'Garis tetap ditambah'), n012=('Jakarta Utara, tahun 140', 'Mudik ke dasar laut'), n013=('Mal, lantai 2', 'Masih diskon'), n014=('Parkiran P3', 'Dua ribu, Pak'), n016=('Museum, tahun 180', 'Es terakhir'), n018=('Surabaya, tahun 190', 'Hari pertama kerja'), t01=('Surabaya', 'Menit ke-40'), n020=('Jembatan Selat Sunda', 'Tahun 203, tengah malam'), n021=('Harimau Sumatra', 'Penduduk baru Jawa'), n022=('Balai desa', 'Rapat darurat'), t02=('Kebun durian', 'Tahun 210'), n023=('Final Piala Dunia', 'Tahun 222'), n026=('Istana baru, tahun 251', 'Cap jempol resmi'), n027=('Gua di Sulawesi Selatan', 'Lukisan lebih dari 51.000 tahun'), n029=('Sebuah sekolah', 'Tahun 280'), n032=('Kapal kabel', 'Satu-satunya'), n033=('Kantor presiden', '1 balasan'), n036=('Pulau Run, Maluku', 'Pernah lebih berharga dari Manhattan'), n037=('Bali', 'Subak, sejak abad ke-9'), n038=('Pesisir Banten', 'Tahun 329'), n042=('Seluruh Nusantara', 'Kami masih di sini'), n043=('Bayu', 'Keturunan Sari'), n044=('Bulukumba, Sulawesi Selatan', 'Kapal pinisi, dibuat tanpa gambar'), n046=('Pulau 90 penduduk', 'Ibu kota tahun ini'), n047=('Pulau Komodo', 'Peserta rapat: 5'), t05=('Ibu kota, tahun 403', 'Di bawah air'), t07=('Pantai Bali, tahun 450', 'Selat Lombok'), n048=('Flores', 'Homo floresiensis, sekitar 1 meter'), n051=('Kalimantan, tahun 560', 'Dulu: ibu kota'), n053=('Ruang rapat', 'Ketua baru'), n054=('Borobudur', 'Dibersihkan mulai tahun 1814'), n055=('Museum, tahun 580', 'Zaman antre'), n056=('Jakarta, zaman kita', 'Pukul 07.15'), n057=('Selat Sunda, tahun 610', 'Cucu Krakatau'), n058=('Menara jaga', 'Satu orang, satu kentongan'), n060=('Pantai Anyer', 'Kosong'), n061=('Seekor kambing', 'Tidak mau dievakuasi'), n063=('Lombok, tahun 655', 'Kota Pamatan'), n066=('Jakarta, tahun 700', 'Hutan bakau'), n068=('Jakarta Kota', 'Bekantan'), n069=('Pasar ikan Manado', 'Tahun 750'), n070=('Raja laut', 'Latimeria menadoensis'), t08=('Naskah lontar', 'Daun, pisau, dan jelaga'), n072=('Malam Sabtu', 'Absen nasional'), n073=('Satu pulau', 'Kita semua tahu yang mana'), n074=('Dua nenek', 'Satu resep'), n075=('Batik, tahun 835', 'Motif Harapan'), n076=('Wayang kulit', 'Raksasa Saku'), n077=('Kartu pos', 'Dari 60 meter lebih dekat'), t10=('Kepulauan Seribu', 'Kampung apung'), n079=('Bekas Jakarta Utara', 'Setahun sekali'), n080=('Tiang Sari', '970 garis'), n082=('Sari, 7 tahun', 'Tahun 1.000'))
def cards(s, t, D):
    if s[0] == 'p' and s not in ('p06b',): return C4(s, t, D)
    o = []; R = lambda sp, a=.4, b=None, y=150: o.append((sp, a, min(b or D - .12, D - .12), None, y, 1)); L = lambda sp, a=.4, b=None, y=500: o.append((sp, a, min(b or D - .12, D - .12), 36, y, -1)); q = lambda a, d=1.6: sm(t, a, a + d); W = lambda w, n=0: WT(s, w, n)
    mid = lambda sp, a, b, y: o.append((sp, a, b, 640 - sp.shape[1] / K / 2, y, 1))
    def cnt(lb, v, a, sub='', col=RED, f=dot, d=1.4, vc=INK, pre=.35, **k): R(stat(lb, up(v, t, a - pre, a - pre + d, f), sub, col, vc), max(.1, a - pre), **k)
    jt = lambda x: f'{x:.0f} juta'; km = lambda x: f'{x:.0f}'
    if s in T_: L(tag(*T_[s], col=RED), .25, 3.4, 528)
    if s == 'h01': mid(big('1.000 TAHUN', 104), .15, D + 1, 420)
    if s == 'h03': mid(big('02.00 PAGI', 100, (255, 120, 80)), .15, D + 1, 170)
    if s == 'h04': mid(big('32 JUTA ORANG', 96), W('Tiga') + .1, D + 1, 170)
    if s == 'h05': mid(big('JAKARTA', 104, (120, 210, 255)), .12, D + 1, 170)
    if s == 'h06': mid(big('IBU KOTA', 104, (150, 235, 130)), .12, D + 1, 170)
    if s == 'h07': mid(big('HALO?', 120, (255, 214, 120)), W('berhenti') - .3, D + 1, 440)
    if s == 'h09': mid(big('BUKAN INI', 96), .1, D + 1, 170)
    if s == 'h10': mid(big('BUKAN INI', 96), .1, D + 1, 170)
    if s == 'h11': mid(big('TAPI INI', 104, (255, 90, 70)), .15, D + 1, 170)
    if s == 'h12': mid(big('KENAPA?', 110, (255, 90, 70)), .1, D + 1, 440)
    if s == 'p06b': R(bars('TANGGUL', [('Rencana', '535 km', 1., GR), ('Tahun ke-31', 'selesai', sm(t, .5, D * .8), RED)], 1.), .3)
    if s == 'n002': R(stat('DASAR DANAU', f'+{2.0 * q(W("naik") - .3, 1.):.1f} m'.replace('.', ','), 'Dalam sembilan bulan', RED, RED), W('naik') - .4)
    if s == 'n005': n = int(1 + 39 * sm(t, .3, 2.6)); R(stat('MENUNGGU', f'Hari ke-{n}', 'Belum terjadi apa-apa', RED), .2)
    if s == 'n007': cnt('TINGGI SEMBURAN', 2000, W('dua'), 'Cuma uap', f=lambda x: dot(x) + ' m')
    if s == 'n015': R(stat('ES DI PUNCAK JAYA', '0', 'Data nyata: hampir habis', BLUE, RED), W('habis') - .4)
    if s == 'n017': cnt('LEBIH DEKAT DALAM 1.000 TAHUN', 70, W('tujuh', 1), 'Data nyata: sekitar 7 cm per tahun', f=lambda x: f'{x:.0f} meter')
    if s == 'n019': R(bars('PENDUDUK, TAHUN 200', [('Pulau lain', '81%', .81, BLUE), ('Jawa', '19%', .55 - .36 * q(3.4, 1.4), RED)], 1.), W('Jawa') - .3)
    if s == 't02': R(stat('HARGA 1 DURIAN', '1 kg emas', 'Tahun 210', GOLD), W('durian') - .3)
    if s == 'n027': cnt('LUKISAN BABI, SULAWESI', 51200, W('lima'), 'Data nyata: paling sedikit', f=lambda x: dot(x) + ' tahun')
    if s == 'n031': n = int(14000 * (1 - sm(t, 5.6, 8.4))); R(stat('PULAU YANG MENJAWAB', dot(max(1, n)), 'Tahun 300' if t < 5.6 else 'Halo? Halo?', RED if t > 5.6 else BLUE, RED if t > 5.6 else INK), .6)
    if s == 'n033': R(stat('BALASAN', '1', 'Dari 38 gubernur', RED, RED), W('membalas') - .3)
    if s == 'n035': R(stat('PERJANJIAN BREDA', '1667', 'Belanda: Run. Inggris: Manhattan.', RED), W('Tahun') - .2)
    if s == 't04': R(stat('MESIN KAPAL', 'Angin', 'Gratis, dua kali setahun', BLUE), W('angin') - .3)
    if s == 'n041': cnt('SABANG - MERAUKE', 5245, W('lebih'), 'Sampai dalam 3 hari', f=lambda x: dot(x) + ' km', b=W('Isinya') - .1); (t > W('Masih') - .1) and mid(big('MASIH ADA?', 112, (255, 214, 120)), W('Masih') - .1, D + 1, 440)
    if s == 'n045': cnt('PENDUDUK', 137, W('Seratus'), 'Tahun 400', f=jt, d=.9)
    if s == 't06': R(stat('GARIS WALLACE', 'Asia | Australia', 'Data nyata, sejak 1859', GOLD), W('Garis') - .2)
    if s == 'n048': R(stat('TINGGI BADAN', '1 meter', 'Homo floresiensis, nyata', GOLD), W('satu') - .3)
    if s == 'n050': cnt('PENDUDUK', 105, W('Seratus'), 'Seperti tahun 1960-an', f=jt, d=.9)
    if s == 'n059': R(stat('WAKTU', f'{9 * sm(t, .2, 2.8):.0f} menit', '4.000 desa', RED), .2)
    if s == 'n060': R(stat('KORBAN JIWA', '0', 'Pertama kali di selat ini', GREEN, GREEN), W('nol') - .3)
    if s == 'n062': R(stat('LETUSAN SAMALAS', '1257', 'Nyata. Lombok.', RED), W('Tahun') - .2)
    if s == 'n065': cnt('PENDUDUK', 63, W('Enam'), 'Tahun 700', f=jt, d=.9)
    if s == 'n071': cnt('PENDUDUK', 48, W('Empat'), 'Tahun 800', f=jt, d=.9)
    if s == 'n078': cnt('TINGGAL DI JAWA', 3, W('tiga'), 'Dulu: lebih dari 150 juta', f=jt, d=.6)
    if s == 'n081': cnt('PENDUDUK', 28, W('Dua'), 'Tahun 1.000', f=jt, d=.9)
    if s == 'n084': R(stat('KENAIKAN AIR TAHUN INI', '0 cm', 'Untuk pertama kalinya', GREEN, GREEN), W('pertama') - .3)
    if s == 'n086': cnt('PULAU YANG HILANG', 3810, W('Hampir'), 'Dalam 1.000 tahun', f=dot, d=1.1)
    return o
_P4 = dict(PINS); PINS.clear(); PINS.update(p02=[], p05=[('JAKARTA', 106.85, -6.15, 1.4, 9, RED)], p08=[('JAWA', 110.2, -7.2, 3.4, 9, RED)], p11=C.PINS.get('p11', []), n003=[('TOBA', 98.85, 2.62, .3, 3.0, RED)], n009=[('TOBA', 98.85, 2.62, .3, 3.0, RED)], n015=[('PUNCAK JAYA', 137.16, -4.08, 3.4, 99, BLUE)], n017=[('AUSTRALIA', 133, -18, .6, 99, GOLD), ('INDONESIA', 120, -2.5, 1.0, 99, RED)], n025=[('IBU KOTA', 120.9, -2.2, 3.9, 99, RED)], n035=[('PULAU RUN', 129.68, -4.56, 3.4, 99, GOLD)], n040=[('BANTEN', 106.0, -6.1, .4, 4, RED), ('LAMPUNG', 105.3, -5.4, 1.4, 5, GOLD), ('PALEMBANG', 104.75, -3.0, 2.5, 6.4, GOLD), ('BANGKA', 106.1, -2.1, 4.0, 7.4, GOLD), ('KALIMANTAN', 110.5, -1.5, 5.3, 99, GOLD)], n041=[('SABANG', 95.3, 5.9, .4, 4, RED), ('MERAUKE', 140.4, -8.5, 6.0, 99, RED)], t06=[('BALI', 115.1, -8.35, 2.0, 5.4, GREEN), ('LOMBOK', 116.45, -8.5, 2.6, 5.4, GOLD), ('HARIMAU', 111.5, -7.2, 6.8, 99, GREEN), ('KOMODO', 121.2, -8.3, 8.6, 99, GOLD)], n062=[('SAMALAS', 116.45, -8.42, 5.6, 9, RED)], n078=[('JAWA', 110.2, -7.2, 1.6, 99, RED)])
PINS.update({k: v for k, v in _P4.items() if k[0] == 'p' and k not in PINS}); C4 = C.cards; C.hud, C.cards = hud, cards
if __name__ == '__main__': C.main()
