"""Truk pemadam kebakaran bertangga (tanpa merek): kabin ganda berkaca dan berjok, dua lampu isyarat biru berputar, kotak alat berpintu gulung,
panel pompa bermeter, gulungan selang, empat kaki penyangga yang keluar dan turun, meja putar, tangga susun tiga yang naik, memutar dan memanjang
dengan dongkrak hidrolik, dan pemancar air di ujungnya. Klip: Diam, Melaju, Tangga_Naik, Menyemprot."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mesin import *
def mur(c, arah, r, t=None):
    t = t or r * .7; w = satuan(arah); return ubah(ekstrusi(lingkaran(r, 6), t, 0, bawah=False), ke_sumbu(w, (.3, .9, .2)), np.asarray(c, float) + w * t * .45)
h = Mesin('Truk Pemadam'); MR_, PT_, KN_ = '#c4161c', '#f3f1ea', '#f2c21a'
RW, LW, XW, RA = .218, .130, .455, .262; ZD, ZB = .905, -.820                            # roda: jari-jari, lebar, letak samping, rongga; as depan dan belakang
# ---------------------------------------------------------------- rangka tulang
PV = np.array([0, 1.560, -1.190]); ZM = -1.020                                            # poros tangga, pusat meja putar
DA, DB = np.array([0, 1.395, -.780]), np.array([0, 1.655, -.560])                         # ujung bawah dan atas dongkrak tangga
MC = np.array([0, 1.745, 1.215])                                                          # engsel pemancar air
LB = [('kanan', -.360), ('kiri', .360)]; YL, ZL = 1.588, .900
h.tulang('akar', None, (0, 0, 0)); h.tulang('badan', 'akar', (0, .45, 0))
for n_, z in (('depan', ZD), ('belakang', ZB)): h.pasang('roda_' + n_ + '_%s', 'akar', (XW, RW, z))
for q, x in LB: h.tulang('lampu_' + q, 'badan', (x, YL + .05, ZL))
KP = {'depan': .060, 'belakang': -1.300}
for n_, z in KP.items(): h.pasang('lengan_' + n_ + '_%s', 'badan', (.40, .375, z)); h.pasang('tapak_' + n_ + '_%s', 'lengan_' + n_ + '_%s', (.505, .375, z))
h.tulang('meja', 'badan', (0, 1.33, ZM)); h.tulang('tangga_1', 'meja', PV); h.tulang('tangga_2', 'tangga_1', PV + (0, .11, .2)); h.tulang('tangga_3', 'tangga_2', PV + (0, .12, .4)); h.tulang('moncong', 'tangga_3', MC)
h.tulang('dongkrak_a', 'meja', DA); h.tulang('dongkrak_b', 'dongkrak_a', DB); h.tulang('semburan', 'akar', (0, 0, 0)); NT = 14
for i in range(NT): h.tulang('tetes_%d' % i, 'akar', (0, .6, -.4))
# ---------------------------------------------------------------- bahan
kr, hp, bj, pth = logam('#d9dde0', .12, .03), polos('#17191c', .5, 0, .05, .01), polos('#26292d', .55, .4, .06, kotor=.4), polos(PT_, .32, 0, .03, .05, kotor=.3)
alm = logam('#c3c8cc', .30, .07, 2, kotor=.25)
# ---------------------------------------------------------------- kabin ganda
ZK = .215                                                                                  # dinding belakang kabin
SM = haluskan_jalur([(1.272, .330), (1.300, .420), (1.308, .640), (1.304, .860), (1.288, .985), (1.226, 1.400), (1.180, 1.530), (1.070, 1.578), (.700, 1.584), (ZK + .045, 1.566), (ZK + .008, 1.470), (ZK, .800), (ZK, .400), (ZK + .02, .330)], 4, True)
DP = haluskan_jalur([(.505, .32), (.540, .38), (.550, .60), (.550, .95), (.532, 1.25), (.500, 1.460), (.440, 1.552), (.300, 1.584), (0, 1.592)], 4); DP = np.vstack([DP, DP[::-1][1:] * (-1, 1)])
AT = haluskan_jalur([(0, 1.316), (.300, 1.308), (.450, 1.278), (.532, 1.186), (.554, 1.02), (.554, .40), (.537, .250), (.480, .215), (0, .210)], 4); AT = np.vstack([AT, AT[::-1][1:-1] * (-1, 1)])
B0 = Medan().tambah(prisma(SM, -.6, .6, 0, 'x')); B0.iris(prisma(DP, .1, 1.4, 0, 'z'), .05); B0.iris(prisma(AT, 0, 1.7, 0, 'y'), .045)
for sg in (-1, 1): F_ = Medan().tambah(torus((sg * .530, RW + .004, ZD), RA + .012, .022, (1, 0, 0))); F_.iris(kotak((sg * .53, RW + .30, ZD), (.3, .60, 1.), .02), .05); B0.tambah(bebas(lambda P, F_=F_: F_.nilai(P), np.array([sg * .53 - .05, .20, ZD - .31]), np.array([sg * .53 + .05, .54, ZD + .31])), .04)
K = KulitBodi(B0, .0135, 6000, (), .24); K.halus = .034; K.sisa = .25
s2 = lambda w, r=0.: (lambda P: d_poli(P[:, 2], P[:, 1], w) + r); dua_s = lambda f: (lambda P: np.maximum(f(P), .30 - np.abs(P[:, 0])))
JD = poli_bulat([(.735, .960), (1.150, .960), (1.215, 1.000), (1.140, 1.425), (.735, 1.445)], .035); JB = poli_bulat([(.290, .960), (.640, .960), (.640, 1.445), (.290, 1.440)], .035)
PT = poli_bulat([(.690, .590), (.800, .585), (1.010, .560), (1.105, .500), (1.215, .500), (1.235, .900), (1.165, 1.492), (.690, 1.498)], .03); PB = poli_bulat([(.255, .430), (.620, .430), (.680, .560), (.680, 1.498), (.255, 1.492)], .03)
def bidang(p0, p1, wa, wb, r=.04):
    a, b = np.array([0, p0[1], p0[0]]), np.array([0, p1[1], p1[0]]); u = satuan(b - a); L = np.linalg.norm(b - a); n = np.cross([1., 0, 0], u); w = poli_bulat([(-wa, 0), (wa, 0), (wb, L), (-wb, L)], r); return lambda P: np.maximum(d_poli(P[:, 0], (P - a) @ u, w), np.abs((P - a) @ n) - .10)
KD = bidang((1.286, 1.000), (1.222, 1.432), .468, .440)
dpn = lambda w, z0=1.0: (lambda P: np.maximum(d_poli(np.abs(P[:, 0]), P[:, 1], w), z0 - P[:, 2])); GR = poli_bulat([(-.300, .555), (.300, .555), (.325, .760), (-.325, .760)], .025); LD = poli_bulat([(.392, .548), (.502, .556), (.504, .770), (.400, .775)], .03); rod = lambda P: np.maximum(np.hypot(P[:, 1] - RW, P[:, 2] - ZD) - RA, .32 - np.abs(P[:, 0])); lub = [dua_s(s2(JD)), dua_s(s2(JB)), KD, dpn(GR, 1.1), dpn(LD), rod]
def cap_teks(teks, lebar, pusat, u, v=(0, 1, 0), px=150):
    im = tulisan(teks, px); t = lebar * im.height / im.width; u = np.asarray(u, float); return cap(im, u, v, np.asarray(pusat, float) - u * lebar / 2 - np.asarray(v, float) * t / 2, (lebar, t))
CT = cap_teks('PEMADAM', .44, (0, .868, 1.3), (1, 0, 0)); C113 = {1: cap_teks('113', .165, (.55, .760, .470), (0, 0, -1)), -1: cap_teks('113', .165, (-.55, .760, .470), (0, 0, 1))}
cp, ht, pu, kn = cat_mobil(MR_, .18, 0., kotor=.25), lin('#15171a'), lin(PT_), lin(KN_); G = [garis_poli(PT, lebar=.003, dalam=.005, syarat=lambda P: np.abs(P[:, 0]) > .3), garis_poli(PB, lebar=.003, dalam=.005, syarat=lambda P: np.abs(P[:, 0]) > .3), garis_poli([(-.6, .800), (.6, .800)], 0, 1, .003, .004, syarat=lambda P: P[:, 2] > 1.1, tutup=False)]; tg = lambda P: np.min([g[1](P) for g in G], 0)
def cat_b(P, N, px, info):
    r = cp(P, N, px, info); d = np.min([g[0](P) for g in G], 0); w = r['warna']; sb = ss((np.abs(P[:, 0]) - .47) / .02)
    w = campur(w, pu, topeng(np.abs(P[:, 1] - .645) - .034, px, 1.5) * sb); w = campur(w, kn, topeng(np.abs(P[:, 1] - .594) - .009, px, 1.5) * sb)                         # pita putih dan kuning di kedua sisi
    w = campur(w, pu, ss((P[:, 1] - 1.508) / .004) * 1.); w = campur(w, ht, ss((.0032 - d) / .002) * .88); w = campur(w, ht, ss((.405 - P[:, 1]) / .005)); w = campur(w, pu, CT(P, info) * (P[:, 2] > 1.2))
    for sg in (-1, 1): w = campur(w, pu, C113[sg](P, info) * (P[:, 0] * sg > .45))
    r['warna'] = w; return r
panel(h, K, lambda P: -np.min([f(P) for f in lub], 0), cat_b, 'badan', .020, polos('#4a4d52', .85, 0, .05), tg, .30, kepadatan=1.1); kc = lambda f, m=.008: K.ambil(lambda P: f(P) - .004, m)
h.kaca([kc(dua_s(s2(JD))), kc(dua_s(s2(JB))), kc(KD)], 'badan', '#a9c4ce', .27, .03, dua_sisi=True); [h.tambah(lubang_roda((RW, ZD), RA + .003, sg * .34, sg * .520, .345), polos('#17181a', .95), 'badan', kepadatan=.4) for sg in (-1, 1)]
h.tambah(K.ambil(lambda P: dpn(GR, 1.1)(P) - .003, .045), polos('#0b0c0e', .9), 'badan', kepadatan=.4); h.tambah([balok((.62 - .02 * i * 0, .020, .020), .006, 1, c=(0, .580 + .040 * i, 1.290)) for i in range(5)], kr, 'badan', kepadatan=.7)
for sg in (-1, 1):
    st = lambda P, s=sg: -s * P[:, 0]; h.kaca(K.ambil(lambda P: np.maximum(dpn(LD)(P) + .002, st(P)), .002), 'badan', '#eef6fa', .22, .03); h.tambah(K.ambil(lambda P: np.maximum(dpn(LD)(P) - .003, st(P)), .052), polos('#202327', .35, .3), 'badan', kepadatan=.6)
    for y in (.612, .706): h.tambah(ubah(bubut([(.042, 0), (.039, -.010), (.025, -.024), (0, -.029)], 24, tajam=60), rotx(np.pi / 2), (sg * .446, y, 1.262)), kr, 'badan', kepadatan=.8); h.nyala(bola(.011, (sg * .446, y, 1.248), 12, 8), 'badan', '#fffdf2', '#fff1c8')
    h.tambah(ubah(bola((.010, .030, .040), sisi=14, baris=9), None, (sg * .548, .700, 1.185)), polos('#e8861a', .2), 'badan')
    M = Medan().tambah(kotak((sg * .632, 1.180, 1.210), (.080, .240, .040), .016)); M.kurang(kotak((sg * .632, 1.180, 1.186), (.066, .224, .020), .010), .002); h.sdf(M, .0072, 380, hp, 'badan', kepadatan=.7); h.tambah(balok((.060, .216, .004), .001, 1, c=(sg * .632, 1.180, 1.1975)), logam('#e4eaee', .04, 0), 'badan', kepadatan=.6); h.tambah([pipa([(sg * .532, y, 1.170), (sg * .590, y + .01, 1.215), (sg * .628, y - .01, 1.220)], .0060, 7, 4) for y in (1.09, 1.28)], hp, 'badan', kepadatan=.5)
    h.tambah([balok((.016, .020, .100), .005, 1, c=(sg * .558, .880, z)) for z in (.770, .330)], kr, 'badan', kepadatan=.7)
    h.tambah([balok((.11, .018, .36), .005, 1, c=(sg * .500, .300, .435)), balok((.085, .016, .34), .005, 1, c=(sg * .510, .385, .435))], alm, 'badan', kepadatan=.6); h.tambah([pipa([(sg * .525, y0, z), (sg * .566, y0 + .01, z), (sg * .566, y1 - .01, z), (sg * .515, y1, z)], .0080, 8, 3) for z, y0, y1 in ((.688, .92, 1.36),)], kr, 'badan', kepadatan=.5)
h.tambah(sapu(haluskan_jalur([(-.550, .400, 1.140), (-.540, .400, 1.285), (-.460, .400, 1.365), (0, .400, 1.380), (.460, .400, 1.365), (.540, .400, 1.285), (.550, .400, 1.140)], 5), persegi(.066, .128, .016, 2), atas=(0, 1, 0)), pth, 'badan', kepadatan=.8); h.tambah(balok((.230, .062, .006), .003, 1, c=(0, .400, 1.4155)), polos('#1b1d20', .4, motif=[(lambda P, info: np.maximum(np.abs(P[:, 0]) - .103, np.abs(P[:, 1] - .400) - .021), '#f0efe9')]), 'badan')
for sg in (-1, 1): h.tambah(bubut([(.034, 0), (.034, .010), (.028, .014), (0, .016)], 22, (sg * .335, .400, 1.398), (0, 0, 1), tajam=40), polos('#f1e7b8', .16), 'badan', kepadatan=.7); h.tambah(ring((sg * .335, .400, 1.408), (0, 0, 1), .035, .005, 24, 6), kr, 'badan', kepadatan=.5)
WP = lambda x0, x1: [sapu([(x0, .990, 1.312), ((x0 + x1) / 2, 1.075, 1.296), (x1, 1.135, 1.284)], persegi(.010, .006, .0015, 1), atas=(0, .2, 1)), sapu([(x1 + .15, 1.115, 1.290), (x1, 1.135, 1.284), (x1 - .15, 1.155, 1.276)], persegi(.008, .008, .0015, 1), atas=(0, .2, 1))]; h.tambah(WP(.34, .22) + WP(-.06, -.18), hp, 'badan', kepadatan=.6)
# ---- isi kabin: dua baris jok, dasbor, setir
h.tambah(balok((.98, .016, .98), .004, 1, c=(0, .565, .740)), polos('#34383e', .9), 'badan', kepadatan=.4); [h.sdf(kursi((x, .820, z), w, .28, .40, .14, .07, True, .09), .0145, 620, cat_jok('#2f3a4a'), 'badan', kepadatan=.5) for x, w, z in ((-.255, .30, .740), (.255, .30, .740), (-.255, .36, .300), (.255, .36, .300))]; M = Medan().tambah(prisma(poli_bulat([(1.10, .57), (1.06, .85), (1.11, .945), (1.225, .940), (1.225, .57)], .03), -.44, .44, .012, 'x')); h.sdf(M, .0150, 460, polos('#33373d', .8), 'badan', kepadatan=.5); L_, J_ = setir((-.255, .985, 1.015), .85, .130, .0100); h.tambah(L_, karet('#1a1b1e', .6), 'badan', kepadatan=.6); h.tambah([J_, silin((-.255, .980, 1.020), (-.255, .865, 1.115), .016, bevel=.002, sisi=10)], polos('#3a3f46', .5), 'badan', kepadatan=.6)
# ---------------------------------------------------------------- lampu isyarat berputar: alas, kubah biru, pemantul di dalam
for q, x in LB:
    c = np.array([x, YL, ZL]); h.tambah([silin(c + (0, -.030, 0), c + (0, .016, 0), .064, .060, bevel=.006, sisi=28)], hp, 'badan', kepadatan=.7); h.tambah(ring(c + (0, .018, 0), (0, 1, 0), .058, .005, 28, 6), kr, 'badan', kepadatan=.5)
    h.kaca(bubut([(.054, .014), (.055, .060), (.050, .086), (.034, .104), (0, .111)], 28, c, tajam=60), 'badan', '#1747e0', .46, .05)
    b = np.linspace(-1.25, 1.25, 9); h.tambah(sapu([c + (np.sin(t) * .034, .050, .014 - np.cos(t) * .034) for t in b], persegi(.0025, .058, .001, 1), atas=(0, 1, 0)), logam('#f4f7fa', .05, 0), 'lampu_' + q, kepadatan=.7, bayang=False); h.nyala([silin(c + (0, .018, .004), c + (0, .078, .004), .012, bevel=.004, sisi=14)], 'lampu_' + q, '#dff0ff', '#9fd0ff'); h.nyala([balok((.046, .044, .003), .001, 1, c=c + (0, .050, .030))], 'lampu_' + q, '#9cc6ff', '#4f8dff')
for x in (-.13, 0, .13): h.tambah(balok((.060, .026, .040), .008, 1, c=(x, 1.592, 1.080)), hp, 'badan', kepadatan=.5); h.nyala(balok((.048, .016, .006), .002, 1, c=(x, 1.592, 1.101)), 'badan', '#ffd9a0', '#ffa63a')
c = np.array([0, 1.620, .965]); h.tambah([bubut([(.012, -.050), (.014, -.010), (.024, .030), (.040, .060), (.043, .062), (.037, .058), (.020, .028), (0, .022)], 24, c + (sg * .070, 0, 0), (0, 0, 1), tajam=50) for sg in (-1, 1)] + [balok((.020, .050, .020), .004, 1, c=c + (sg * .070, -.030, -.020)) for sg in (-1, 1)], kr, 'badan', kepadatan=.6)            # dua corong sirene
# ---------------------------------------------------------------- sasis
h.tambah([balok((.060, .100, 2.66), .010, 1, c=(sg * .200, .380, -.10)) for sg in (-1, 1)] + [balok((.36, .060, .060), .008, 1, c=(0, .380, z)) for z in (-1.38, -.40, .45)], bj, 'badan', kepadatan=.5); h.tambah([silin((-.40, RW, z), (.40, RW, z), .032, bevel=.004, sisi=14) for z in (ZD, ZB)] + [bola((.085, .085, .10), (0, RW, ZB), 16, 11), silin((0, .32, .30), (0, .24, ZB + .08), .022, bevel=.003, sisi=12)], bj, 'akar', kepadatan=.5); h.tambah([sapu(haluskan_jalur([(sg * .300, .330, z - .24), (sg * .300, .285, z), (sg * .300, .330, z + .24)], 5), persegi(.050, .018, .003, 1), atas=(0, 1, 0)) for sg in (-1, 1) for z in (ZD, ZB)], bj, 'akar', kepadatan=.5)
h.tambah(silin((-.30, .345, .28), (-.30, .345, -.24), .085, bevel=.012, sisi=26), alm, 'badan', kepadatan=.5)
# ---------------------------------------------------------------- kotak alat: lempeng samping berlubang roda
Z0, Z1, YA, YT, XB = .170, -1.440, .320, 1.290, .540; a = np.linspace(0, np.pi, 19); RL = .272
sisi_k = [(Z0, YA + .05), (Z0, YT), (Z1, YT), (Z1, YA + .05), (Z1 + .03, YA)] + [(ZB - RL, YA)] + [(ZB - RL * np.cos(t), max(RW + RL * np.sin(t), YA)) for t in a if RW + RL * np.sin(t) > YA + .004] + [(ZB + RL, YA), (Z0 - .03, YA)]
Rsx = np.array([[0, 0, 1.], [0, 1., 0], [1., 0, 0]])                                       # (z, y) poligon -> sumbu x
PG = {'a': (.130, -.215, .470, 1.130), 'b': (-.245, -.520, .470, 1.130), 'c': (-.550, -1.090, .560, 1.130), 'd': (-1.120, -1.400, .470, 1.130)}   # empat pintu gulung (z depan, z belakang, y bawah, y atas)
TP = {sg: cap_teks('PEMADAM KEBAKARAN', 1.02, (sg * XB, 1.210, -.600), (0, 0, -sg), px=120) for sg in (-1, 1)}; CV = lambda P: np.abs(((P[:, 0] * np.sign(P[:, 0]) + P[:, 1]) / .17) % 1. - .5) * .17 * .707 - .030
def cat_kotak(P, N, px, info):
    r = cat_mobil(MR_, .20, 0., kotor=.35)(P, N, px, info); w = r['warna']; sp = np.abs(P[:, 0]) > XB - .004; w = campur(w, pu, topeng(np.abs(P[:, 1] - .404) - .030, px, 1.5) * sp); w = campur(w, kn, topeng(np.abs(P[:, 1] - .357) - .009, px, 1.5) * sp)
    for sg in (-1, 1): w = campur(w, pu, TP[sg](P, info) * (P[:, 0] * sg > XB - .004))
    bl = (P[:, 2] < Z1 + .004) & (P[:, 1] < .74); w = campur(w, kn, topeng(CV(P), px, 1.5) * bl); r['warna'] = w; return r
def jeruji(P): return .0028 * np.abs(np.sin(np.pi * P[:, 1] / .0285)) ** .6
h.tambah(ubah(ekstrusi(np.array(sisi_k), 2 * XB, .012, n=2), Rsx), cat_kotak, 'badan', kepadatan=1.)
for n_, (za, zb, ya, yb) in PG.items():
    for sg in (-1, 1):
        zc, yc, lz, ly = (za + zb) / 2, (ya + yb) / 2, za - zb, yb - ya; h.tambah(balok((.010, ly, lz), .002, 1, c=(sg * (XB + .001), yc, zc)), polos('#c6ccd1', .34, .30, .03, .05, kotor=.25), 'badan', kepadatan=.8, tinggi=jeruji)
        h.tambah([balok((.018, ly + .030, .016), .004, 1, c=(sg * (XB + .004), yc, z)) for z in (za + .006, zb - .006)] + [balok((.022, .034, lz + .026), .006, 1, c=(sg * (XB + .006), yb + .012, zc)), balok((.020, .016, lz + .026), .004, 1, c=(sg * (XB + .005), ya - .004, zc))], kr, 'badan', kepadatan=.5)
        h.tambah([balok((.012, .018, lz * .46), .005, 1, c=(sg * (XB + .012), ya + .040, zc))], hp, 'badan', kepadatan=.6)
    for sg in (-1, 1): h.tambah(balok((.006, .020, .055), .003, 1, c=(sg * (XB + .002), 1.262, (za + zb) / 2)), polos('#e8861a', .2), 'badan', kepadatan=.5)
for sg in (-1, 1): P_ = [(sg * (XB + .004), RW + RL * np.sin(t), ZB - RL * np.cos(t)) for t in a if RW + RL * np.sin(t) > YA]; h.tambah(sapu(P_, persegi(.022, .030, .005, 1), atas=(1, 0, 0)), hp, 'badan', kepadatan=.5); h.tambah(balok((.17, .17, .008), .002, 1, c=(sg * .445, .235, ZB - .300)), karet('#1f2022'), 'badan', kepadatan=.5)
h.tambah(balok((1.03, .016, Z0 - Z1 - .04), .004, 1, c=(0, YT + .004, (Z0 + Z1) / 2)), logam('#aeb4b9', .42, .05, motif=[(lambda P, info: np.minimum(np.abs(((P[:, 0] + P[:, 2]) / .05) % 1 - .5) + 9 * ((np.floor((P[:, 0] - P[:, 2]) / .05) % 2) > .5), np.abs(((P[:, 0] - P[:, 2]) / .05) % 1 - .5) + 9 * ((np.floor((P[:, 0] - P[:, 2]) / .05) % 2) < .5)) * .05 - .004, '#d5dade')], kotor=.3), 'badan', kepadatan=.6)
for sg in (-1, 1): h.tambah([pipa([(sg * .505, YT, .130), (sg * .505, YT + .100, .115), (sg * .505, YT + .100, -.640), (sg * .505, YT, -.655)], .0095, 8, 4)] + [silin((sg * .505, YT, z), (sg * .505, YT + .098, z), .0085, bevel=.001, sisi=8) for z in (-.13, -.39)], kr, 'badan', kepadatan=.5); h.tambah([silin((sg * .385, YT + .060, .125), (sg * .385, YT + .060, -.600), .046, bevel=.005, sisi=22)], karet('#26282b', .8, relief=lambda P: .003 * np.sin(P[:, 2] * TAU / .018)), 'badan', kepadatan=.8); h.tambah([silin((sg * .385, YT + .060, z), (sg * .385, YT + .060, z + s * .030), .053, bevel=.004, sisi=20) for z, s in ((.120, 1), (-.595, -1))] + [balok((.120, .020, .026), .005, 1, c=(sg * .385, YT + .012, z)) for z in (-.05, -.44)], alm, 'badan', kepadatan=.6)           # pagar atap dan dua selang hisap
# ---- belakang: panel pompa, meter, katup, gulungan selang, lampu
zb_ = Z1; h.tambah(balok((.90, .44, .012), .004, 1, c=(0, 1.000, zb_ - .002)), logam('#c9ced2', .34, .05, 0, kotor=.3), 'badan', kepadatan=.9)
for x, t0 in ((-.345, .6), (-.215, 1.9)):
    c = np.array([x, 1.140, zb_ - .008]); JM = lambda P, info, c=c, t0=t0: np.maximum(np.abs((P[:, 0] - c[0]) * np.cos(t0) + (P[:, 1] - c[1]) * np.sin(t0)) - .0022, np.abs((-(P[:, 0] - c[0]) * np.sin(t0) + (P[:, 1] - c[1]) * np.cos(t0)) - .014) - .020)
    TK = lambda P, info, c=c: (lambda r, a: np.maximum(np.abs(r - .034) - .0045, np.where(np.abs(a) < 2.3, np.abs((a / (TAU / 16)) % 1. - .5) * .0134 * -1 + .0050, 1.)))(np.hypot(P[:, 0] - c[0], P[:, 1] - c[1]), np.arctan2(-(P[:, 0] - c[0]), P[:, 1] - c[1]))
    h.tambah(bubut([(0, .012), (.045, .012)][::-1], 30, c, (0, 0, -1)), polos('#fbfaf4', .35, 0, .01, motif=[(TK, '#22262b'), (JM, '#c4161c')]), 'badan', kepadatan=2.4); h.tambah(bubut([(.054, 0), (.055, .014), (.050, .019), (.045, .014), (.045, .008)], 30, c, (0, 0, -1), tajam=40), kr, 'badan', kepadatan=.7)
for x in (-.345, -.215): c = np.array([x, .960, zb_ - .008]); h.tambah([silin(c, c + (0, 0, -.055), .040, .036, bevel=.004, sisi=24), ring(c + (0, 0, -.045), (0, 0, 1), .039, .006, 24, 6)], logam('#c9a13a', .26, .06), 'badan', kepadatan=.7); h.tambah([silin(c + (0, 0, -.055), c + (0, 0, -.066), .030, bevel=.003, sisi=20)] + [silin(c + (np.cos(t) * .036, np.sin(t) * .036, -.040), c + (np.cos(t) * .055, np.sin(t) * .055, -.040), .006, bevel=.001, sisi=8) for t in (.5, .5 + np.pi)], polos('#b3121a', .3), 'badan', kepadatan=.6)
for i, x in enumerate((-.40, -.325, -.25, -.175)): h.tambah(silin((x, .850, zb_), (x, .850, zb_ - .030), .011, bevel=.002, sisi=12), kr, 'badan', kepadatan=.5); h.tambah(balok((.016, .060, .014), .005, 1, c=(x, .868, zb_ - .034), R=rotz(.35 * (i % 2))), polos(('#b3121a', '#1d4fa3', '#e8b52a', '#2f7d3c')[i], .35), 'badan', kepadatan=.6)
CG = np.array([.190, 1.005, zb_ - .012]); h.tambah([ring(CG + (0, 0, -.010 - .024 * j), (0, 0, 1), .078 + .0205 * i, .0108, 30, 6) for j in range(3) for i in range(4)], polos('#c9252b', .55, 0, .06, .01), 'badan', kepadatan=.6); h.tambah([silin(CG, CG + (0, 0, -.080), .066, bevel=.006, sisi=30), silin(CG + (0, 0, -.070), CG + (0, 0, -.098), .022, bevel=.004, sisi=18)], alm, 'badan', kepadatan=.6); h.tambah([ring(CG + (0, 0, -.084), (0, 0, 1), .160, .0075, 40, 7)] + [sapu([CG + (np.cos(t) * .060, np.sin(t) * .060, -.084), CG + (np.cos(t) * .160, np.sin(t) * .160, -.084)], persegi(.016, .008, .002, 1), atas=(0, 0, 1)) for t in np.arange(5) * TAU / 5 + .3], kr, 'badan', kepadatan=.5)
for sg in (-1, 1): h.tambah(balok((.070, .200, .020), .010, 2, c=(sg * .492, .860, zb_ - .006)), polos('#b3121a', .18, 0, .02, motif=[(lambda P, info: np.abs(P[:, 1] - .860) - .034, '#e8961a'), (lambda P, info: P[:, 1] - .792, '#f1efe8')]), 'badan', kepadatan=.9); h.tambah([pipa([(sg * .485, .640, zb_), (sg * .485, .645, zb_ - .034), (sg * .485, .735, zb_ - .034), (sg * .485, .740, zb_)], .0065, 7, 3)], kr, 'badan', kepadatan=.4)
h.tambah([balok((1.06, .050, .090), .012, 2, c=(0, .335, zb_ - .030))], alm, 'badan', kepadatan=.7); h.tambah(balok((.230, .062, .006), .003, 1, c=(0, .415, zb_ - .005)), polos('#1b1d20', .4, motif=[(lambda P, info: np.maximum(np.abs(P[:, 0]) - .103, np.abs(P[:, 1] - .415) - .021), '#f0efe9')]), 'badan')
# ---------------------------------------------------------------- kaki penyangga: selubung, lengan geser, tapak turun
for n_, z in KP.items():
    h.tambah([balok((.98, .070, .078), .006, 1, c=(0, .375, z))], bj, 'badan', kepadatan=.5)
    for q, sg in SISI.items():
        h.tambah([balok((.300, .046, .052), .005, 1, c=(sg * .380, .375, z))], pth, 'lengan_%s_%s' % (n_, q), kepadatan=.6, bayang=False); h.tambah([balok((.056, .210, .064), .007, 1, c=(sg * .530, .325, z)), silin((sg * .530, .435, z), (sg * .530, .450, z), .022, bevel=.003, sisi=16)], polos(KN_, .35, 0, .03, .03, kotor=.3, motif=[(lambda P, info, sg=sg: np.abs(((P[:, 1] + P[:, 2]) / .048) % 1 - .5) * .048 * .7 - .0085, '#1b1d20')]), 'lengan_%s_%s' % (n_, q), kepadatan=.8, bayang=False)
        h.tambah([silin((sg * .530, .196, z), (sg * .530, .424, z), .0165, bevel=.002, sisi=14)], logam('#e6eaed', .08, .02), 'tapak_%s_%s' % (n_, q), kepadatan=.5, bayang=False); h.tambah([silin((sg * .530, .180, z), (sg * .530, .198, z), .050, .040, bevel=.004, sisi=20)], bj, 'tapak_%s_%s' % (n_, q), kepadatan=.6, bayang=False)
# ---------------------------------------------------------------- meja putar dan kaki tangga
h.tambah([silin((0, YT, ZM), (0, YT + .050, ZM), .305, bevel=.008, sisi=44)], bj, 'badan', kepadatan=.6); h.tambah([mur((np.cos(t) * .288, YT + .050, ZM + np.sin(t) * .288), (0, 1, 0), .010) for t in np.arange(16) * TAU / 16], kr, 'badan', kepadatan=.4)
h.tambah([silin((0, YT + .052, ZM), (0, YT + .082, ZM), .270, bevel=.008, sisi=44)], pth, 'meja', kepadatan=.6, bayang=False)
for sg in (-1, 1):
    h.tambah(ubah(ekstrusi(poli_bulat([(ZM + .150, YT + .080), (PV[2] + .045, PV[1] + .050), (PV[2] - .040, PV[1] + .046), (ZM - .222, YT + .080)], .030), .026, .005, n=1), Rsx, (sg * .232 * .86, 0, 0)), pth, 'meja', kepadatan=.7, bayang=False)
h.tambah([silin((-.245, *PV[1:]), (.245, *PV[1:]), .020, bevel=.003, sisi=18)] + [mur((s * .245, *PV[1:]), (s, 0, 0), .026, .012) for s in (-1, 1)], bj, 'meja', kepadatan=.5, bayang=False)
h.tambah([balok((.030, .080, .060), .006, 1, c=(s * .078, DA[1] - .010, DA[2])) for s in (-1, 1)] + [balok((.260, .026, .320), .006, 1, c=(0, YT + .072, DA[2] - .100)), silin((-.100, *DA[1:]), (.100, *DA[1:]), .011, bevel=.002, sisi=12)], bj, 'meja', kepadatan=.5, bayang=False)
# ---- pos kendali di samping meja putar
CP = np.array([-.300, YT + .082, ZM - .040]); h.tambah([balok((.150, .018, .200), .005, 1, c=CP + (.02, 0, 0)), balok((.030, .170, .030), .006, 1, c=CP + (-.020, .090, .040)), balok((.100, .050, .070), .010, 1, c=CP + (-.020, .190, .040), R=rotx(.5))], bj, 'meja', kepadatan=.6, bayang=False); h.tambah([silin(CP + (x, .205, .030), CP + (x, .250, .018), .0045, bevel=.001, sisi=8) for x in (-.045, -.020, .005)], kr, 'meja', kepadatan=.5, bayang=False); h.tambah([bola(.009, tuple(CP + (x, .253, .017)), 12, 8) for x in (-.045, -.020, .005)], polos('#b3121a', .25), 'meja', kepadatan=.5, bayang=False)
# ---------------------------------------------------------------- tangga susun tiga
def ruas(w, y0, t, z0, z1, n, tulang, r=.011):
    """Satu ruas tangga: dua rel bawah, dua rel atas, tiang dan palang silang, anak tangga berlapis karet."""
    cat = logam('#d3d8db', .24, .05, 2, kotor=.15); Z = np.linspace(z0 + .03, z1 - .03, n); J = [balok((.020, .030, z1 - z0), .005, 1, c=(s * w, y0, (z0 + z1) / 2)) for s in (-1, 1)] + [balok((.016, .018, z1 - z0 - .06), .005, 1, c=(s * w, y0 + t, (z0 + z1) / 2)) for s in (-1, 1)]; h.tambah(J, cat, tulang, kepadatan=.7, bayang=False); B = []
    for s in (-1, 1):
        for i in range(0, n, 2): B.append(sapu([(s * w, y0, Z[i]), (s * w, y0 + t, Z[i])], lingkaran(r * .52, 5), ujung=False))
        for i in range(0, n - 2, 2): a, b = (0, t) if (i // 2) % 2 else (t, 0); B.append(sapu([(s * w, y0 + a, Z[i]), (s * w, y0 + b, Z[i + 2])], lingkaran(r * .46, 5), ujung=False))
    h.tambah(gabung(B), cat, tulang, kepadatan=.35, bayang=False); h.tambah(gabung([sapu([(-w, y0, z), (w, y0, z)], lingkaran(r * .86, 7), ujung=False) for z in Z]), logam('#aab0b5', .42, .05, 0), tulang, kepadatan=.45, bayang=False)
ruas(.196, 1.660, .150, -1.140, 1.030, 19, 'tangga_1', .013); ruas(.164, 1.684, .120, -1.020, 1.110, 19, 'tangga_2', .012); ruas(.134, 1.706, .092, -.900, 1.190, 19, 'tangga_3', .011)
h.tambah([ubah(ekstrusi(poli_bulat([(PV[2] - .045, PV[1] - .030), (PV[2] + .045, PV[1] - .030), (PV[2] + .150, 1.655), (PV[2] + .020, 1.672), (PV[2] - .010, 1.655)], .016), .022, .004, n=1), Rsx, (s * .168, 0, 0)) for s in (-1, 1)] + [balok((.050, .050, .060), .006, 1, c=(s * .078, DB[1] + .004, DB[2])) for s in (-1, 1)] + [balok((.400, .018, .060), .004, 1, c=(0, 1.650, z)) for z in (DB[2], -.02, .55)] + [silin((-.100, DB[1] - .012, DB[2]), (.100, DB[1] - .012, DB[2]), .010, bevel=.002, sisi=12)], bj, 'tangga_1', kepadatan=.5, bayang=False)
h.tambah([balok((.012, .110, .90), .004, 1, c=(s * .2125, 1.736, .020)) for s in (-1, 1)], polos(MR_, .22, 0, .02, .05, motif=[(lambda P, info: np.abs(np.abs(P[:, 1] - 1.736) - .043) - .004, PT_)]), 'tangga_1', kepadatan=.8, bayang=False)
# sandaran tangga di belakang kabin
h.tambah([sapu([(s * .170, YT, .095), (s * .170, 1.632, .095)], persegi(.036, .036, .006, 1), atas=(0, 0, 1)) for s in (-1, 1)] + [balok((.44, .022, .050), .006, 1, c=(0, 1.628, .095))], bj, 'badan', kepadatan=.5)
# ---- dongkrak kembar
dd = satuan(DB - DA); Ld = np.linalg.norm(DB - DA)
for s in (-1, 1): x = np.array([s * .045, 0, 0]); h.tambah([silin(DA + x - dd * .012, DA + x + dd * (Ld * .78), .026, bevel=.003, sisi=18), silin(DA + x + dd * (Ld * .76), DA + x + dd * (Ld * .82), .030, bevel=.003, sisi=18)], polos(MR_, .28, 0, .03), 'dongkrak_a', kepadatan=.6, bayang=False); h.tambah([silin(DA + x + dd * (Ld * .05), DB + x, .015, bevel=.002, sisi=14), silin(DB + x - (.018, 0, 0), DB + x + (.018, 0, 0), .020, bevel=.002, sisi=14)], logam('#e6eaed', .08, .02), 'dongkrak_b', kepadatan=.6, bayang=False)
# ---- pemancar air di ujung tangga
h.tambah([balok((.290, .016, .050), .004, 1, c=(0, MC[1] - .030, MC[2] - .030)), balok((.030, .060, .036), .006, 1, c=(0, MC[1] - .012, MC[2] - .010))], bj, 'tangga_3', kepadatan=.5, bayang=False); h.tambah([bola(.030, tuple(MC), 18, 11)] + [balok((.110, .012, .012), .004, 1, c=MC + (0, .030, -.020))], logam('#c9a13a', .24, .05), 'moncong', kepadatan=.7, bayang=False)
h.tambah(bubut([(0, .010), (.022, .012), (.022, .060), (.018, .070), (.016, .130), (.021, .136), (.021, .160), (.015, .162), (.013, .140), (0, .138)], 24, MC, (0, 0, 1), tajam=40), polos('#b3121a', .25, 0, .03, motif=[(lambda P, info: -np.abs(P[:, 2] - MC[2] - .100) + .028, '#d9dde0', .15, .9)]), 'moncong', kepadatan=.9, bayang=False)
# ---------------------------------------------------------------- roda
def roda_truk(nm, c, R, L, sg, ganda=False):
    c = np.asarray(c, float); rd, w = R * .60, L / 2; cbn, tbn = cat_ban(R=R, lebar=L, pusat=c, m=34, dalam=.0055, miring=.8); h.tambah(ubah(ban(R, L, rd, 36, 2), None, c), cbn, nm, tinggi=tbn, kepadatan=.9, bayang=False); an = np.arange(8) * TAU / 8 + .2
    lb = lambda P, info: np.min([np.hypot(P[:, 1] - c[1] - np.cos(b) * rd * .64, P[:, 2] - c[2] - np.sin(b) * rd * .64) for b in an], 0) - rd * .098
    pd = [(rd * .84, w * .10), (rd * .56, w * .30), (rd * .40, w * .34), (rd * .30, w * .36), (rd * .25, w * .80), (0, w * .84)] if not ganda else [(rd * .86, -w * .10), (rd * .78, -w * .34), (rd * .42, -w * .42), (rd * .30, -w * .40), (rd * .25, w * .46), (0, w * .50)]
    h.tambah(ubah(bubut([(0, -w * .6), (rd * .86, -w * .6), (rd * .90, -w * .88), (rd * 1.04, -w * .88), (rd * 1.04, w * .86), (rd * .985, w * .90), (rd * .95, w * .68)] + pd, 32, (0, 0, 0), (sg, 0, 0), tajam=38), None, c), polos('#dcdedd', .26, .45, .04, .05, kotor=.35, motif=[(lb, '#0c0d0e', .9, 0.)]), nm, kepadatan=1., bayang=False)
    h.tambah([mur(c + (sg * w * (.33 if not ganda else -.41), np.cos(b) * rd * .36, np.sin(b) * rd * .36), (sg, 0, 0), rd * .040) for b in an], logam('#8f959a', .3, .08), nm, kepadatan=.6, bayang=False)
for n_, z in (('depan', ZD), ('belakang', ZB)):
    for q, sg in SISI.items(): roda_truk('roda_%s_%s' % (n_, q), (sg * XW * (1. if n_ == 'depan' else .985), RW, z), RW, LW * (1. if n_ == 'depan' else 1.30), sg, n_ != 'depan')
# ---------------------------------------------------------------- pose
def pose(roda_=0., lampu=0., naik=0., yaw=0., keluar=0., kaki=(0., 0.), pitch=None, g=0.):
    """naik = sudut angkat tangga (rad); keluar = panjang tarikan tiap ruas (m); kaki = (geser keluar 0..1, turun 0..1)."""
    R = {'roda_%s_%s' % (x, q): rotx(roda_) for x in ('depan', 'belakang') for q in SISI}; T = {'badan': np.array([0, g, 0])}; R['lampu_kanan'], R['lampu_kiri'] = roty(lampu), roty(-lampu + .9)
    R['meja'] = roty(yaw); R['tangga_1'] = rotx(-naik); B = PV + rotx(-naik) @ (DB - PV); d0, d1 = DB - DA, B - DA; R['dongkrak_a'] = dari_ke(satuan(d0), satuan(d1)); T['dongkrak_b'] = satuan(d0) * (np.linalg.norm(d1) - np.linalg.norm(d0)); R['dongkrak_b'] = np.eye(3)
    T['tangga_2'] = np.array([0, 0, keluar]); T['tangga_3'] = np.array([0, 0, keluar]); R['moncong'] = rotx(0. if pitch is None else naik - pitch)
    for n_ in KP:
        for q, sg in SISI.items(): T['lengan_%s_%s' % (n_, q)] = np.array([sg * .190 * kaki[0], 0, 0]); T['tapak_%s_%s' % (n_, q)] = np.array([0, -.180 * kaki[1], 0])
    R['semburan'] = np.eye(3) * .001; T['semburan'] = np.array([0, 1.0, -.5]) - h.r.pos['semburan']
    for i in range(NT): tersembunyi(R, T, 'tetes_%d' % i)
    return R, T
# ---- semburan air: dibentuk untuk pose akhir klip Menyemprot (diam di dunia, memanjang dari mulut pemancar)
NS_, KS_, PS_ = np.radians(38), .62, np.radians(14); R_, T_ = pose(naik=NS_, keluar=KS_, pitch=PS_); W_ = h.fk(R_, T_); UJ = W_['moncong'][:3, :3] @ np.array([0, 0, .150]) + W_['moncong'][:3, 3]; V0 = 5.6; GV = 9.8 * .52
def lintas(t): t = np.asarray(t, float); return np.stack([0 * t, UJ[1] + V0 * np.sin(PS_) * t - .5 * GV * t * t, UJ[2] + V0 * np.cos(PS_) * t], -1)
h.r.pos['semburan'] = UJ.copy(); rg = np.random.default_rng(4); J = []; TS = .50
for i in range(18):
    q, a_ = np.sqrt(rg.random()), rg.random() * TAU; t = np.linspace(0, TS * (.72 + .28 * rg.random()), 11); P = lintas(t); s = .008 + .30 * (t / TS) ** 1.25 * .62; P[:, 0] += np.cos(a_) * q * s; P[:, 1] += np.sin(a_) * q * s; J.append(sapu(P, lingkaran(.0085, 6), skala=np.interp(t / TS, [0, .3, .85, 1], [.7, 1.1, 1.25, .25])))
h.kaca(gabung(J), 'semburan', '#bfe3f5', .55, .06, nama='air')
t = np.linspace(0, TS * .80, 12); h.kaca(sapu(lintas(t), lingkaran(1., 12), skala=np.interp(t / TS, [0, .1, .5, .8], [.013, .020, .060, .018])), 'semburan', '#d8f0fb', .40, .05, nama='air_inti')
for i in range(NT): h.kaca(bola((.020, .020, .034), tuple(h.r.pos['tetes_%d' % i]), 9, 6), 'tetes_%d' % i, '#bfe3f5', .55, .06)
h.rakit(1792, 1024); print('segitiga', sum(len(j.F) for j in h.jala))
# ---------------------------------------------------------------- gerak
gt = lambda t, a, f=8: a * np.sin(TAU * f * t + 1); mul = lambda t, a, b: (lambda x: float(x * x * x * (x * (6 * x - 15) + 10)))(np.clip((t - a) / (b - a), 0, 1))
klip(h, 'Diam', 2., lambda t, u: pose(g=gt(t, .0010)))
def maju(t, u): R, T = pose(TAU * 8 * u, TAU * 6 * u); T['badan'] = np.array([0, .006 * np.sin(TAU * 8 * u) + .002 * np.sin(TAU * 13 * u), 0]); R['badan'] = euler((.006 * np.sin(TAU * 4 * u), 0, .006 * np.sin(TAU * 3 * u + 1))); return R, T
klip(h, 'Melaju', 4., maju)
D1 = 16.
def tangga(t, u):
    k0 = mul(t, .3, 1.3) * (1 - mul(t, 14.6, 15.6)); k1 = mul(t, 1.2, 2.2) * (1 - mul(t, 13.8, 14.7)); n = mul(t, 2.2, 5.0) * (1 - mul(t, 11.2, 13.9)); y = mul(t, 4.0, 6.6) * (1 - mul(t, 9.6, 12.0)); e = mul(t, 5.0, 8.0) * (1 - mul(t, 8.8, 11.4))
    return pose(0., TAU * 14 * u, np.radians(58) * n, np.radians(70) * y, 1.35 * e, (k0, k1), g=gt(t, .0008))
klip(h, 'Tangga_Naik', D1, tangga); D2 = 14.
def semprot(t, u):
    k0 = mul(t, .3, 1.2) * (1 - mul(t, 12.7, 13.7)); k1 = mul(t, 1.1, 2.0) * (1 - mul(t, 11.9, 12.8)); n = mul(t, 1.8, 4.0) * (1 - mul(t, 9.8, 12.0)); e = mul(t, 2.8, 4.6) * (1 - mul(t, 9.2, 11.0)); R, T = pose(0., TAU * 12 * u, NS_ * n, 0., KS_ * e, (k0, k1), PS_ * n, gt(t, .0008)); s = ss((t - 4.9) / .55) * ss((8.95 - t) / .5)
    if s > .01:
        W = h.fk(R, T); uj = W['moncong'][:3, :3] @ np.array([0, 0, .150]) + W['moncong'][:3, 3]; T['semburan'] = uj - h.r.pos['semburan']; d = 1 + .03 * np.sin(TAU * 5 * t); R['semburan'] = np.diag([max(s, .05) ** .5 * d, s, s])
        for i in range(NT):
            f = ((t - 4.9) / 1.15 + i / NT) % 1.; x = TS * .74 + f * .42; p = lintas(x); a_ = i * 2.399; p = p + np.array([np.cos(a_), .6 * np.sin(a_), 0]) * .24 * (x / TS) ** 1.1; hid = float(ss((t - 5.5) / .3) * ss((9.1 - t) / .4) * ss(f / .12) * ss((1 - f) / .25)); n_ = 'tetes_%d' % i
            if hid > .02 and p[1] > .03: T[n_] = p - h.r.pos[n_]; R[n_] = np.eye(3) * hid * (.7 + .5 * ((i * .37) % 1))
    return R, T
klip(h, 'Menyemprot', D2, semprot); h.simpan('truk_pemadam', 'Truk Pemadam Kebakaran')
