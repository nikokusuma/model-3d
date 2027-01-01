"""Pompa air tangan (tanpa merek): badan besi cor hijau, tabung kaca yang memperlihatkan piston, katup, dan air di dalamnya, tuas panjang berporos pada
garpu, batang piston, pancuran, ember seng, dan lantai semen. Contoh tuas dan tekanan udara untuk pelajaran IPA. Klip: Diam, Memompa, Cara_Kerja."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mesin import *
h = Mesin('Pompa Air Tangan')
Y0 = .070                                                                                  # muka lantai semen
K0, K1, RK, RD = .385, .715, .088, .0800                                                    # tabung kaca: bawah, atas, jari-jari luar dan dalam
LA, PV = .118, np.array([0, 1.165, -.110]); AM = np.radians(27)                            # lengan tuas depan, poros tuas, ayunan
UD = PV + np.array([0, 0, LA]); YP = .560                                                  # ujung depan tuas, tengah piston pada pose ikat
ME = np.array([0, .772, .303]); ZE, RE0, RE1, HE = .303, .104, .140, .235                  # mulut pancuran, ember
h.tulang('akar', None, (0, 0, 0)); h.tulang('tuas', 'akar', PV); h.tulang('piston', 'akar', (0, YP, 0)); h.tulang('batang', 'piston', (0, YP + .020, 0)); h.tulang('katup_piston', 'piston', (.046, YP + .0215, 0)); h.tulang('katup_bawah', 'akar', (.046, K0 + .0165, 0))
h.tulang('air_bawah', 'akar', (0, K0 + .012, 0)); h.tulang('air_atas', 'akar', (0, K1, 0)); h.tulang('curah', 'akar', ME); h.tulang('air_ember', 'akar', (0, Y0 + .012, ZE)); h.tulang('gagang_ember', 'akar', (0, Y0 + HE - .020, ZE)); NP = 8
for i in range(NP): h.tulang('percik_%d' % i, 'akar', (0, Y0 + .1, ZE))
# ---------------------------------------------------------------- bahan
cor = polos('#1f6a4e', .36, .10, .05, .05, relief=lambda P: .0009 * fbm(P / .010, 3, 4), kotor=.45); besi = polos('#2a2d30', .46, .45, .06, .02, kotor=.35); kng = logam('#c79a3a', .26, .07, kotor=.2); baja = logam('#dfe3e6', .14, .04)
def baja_batang(P, N, px, info): info['ao'][...] = .92; return baja(P, N, px, info)                      # batang bergerak: tidak ikut gelap oleh tutup badan
def semen(P, N, px, info):
    n = len(P); v, g, b = fbm(P / .16, 4, 3), fbm(P / .018, 3, 6), derau(P / .0035, 8); w = np.tile(lin('#a9a69c'), (n, 1)) * (1 + .16 * v + .10 * g + .07 * b)[:, None]; d = np.hypot(P[:, 0], P[:, 2] - ZE); bs = ss((.285 + .10 * v - d) / .10) * (P[:, 1] > Y0 - .01); w = campur(w, lin('#5f605c'), .62 * bs); w = campur(w, lin('#5c6f3d'), .55 * ss((.022 + .05 * g - P[:, 1]) / .03)); return dict(warna=np.clip(w, 0, 1), kasar=np.clip(.92 - .50 * bs + .05 * g, .1, 1), logam=np.zeros(n))
# ---------------------------------------------------------------- lantai semen
M = Medan().tambah(kotak((0, Y0 / 2 - .004, .10), (.86, Y0 + .008, 1.06), .022)); M.kurang(torus((0, Y0 + .006, ZE), .190, .013, (0, 1, 0)), .006); M.iris(kotak((0, .5, 0), (3, 1., 3), .0), .0)
h.sdf(M, .012, 2600, semen, kepadatan=1.2, tinggi=lambda P: .0016 * fbm(P / .016, 4, 6) + .0007 * derau(P / .004, 8))
# ---------------------------------------------------------------- badan bawah, tabung kaca, badan atas
h.tambah(bubut([(.150, Y0 - .004), (.152, Y0 + .012), (.148, Y0 + .022), (.118, Y0 + .028), (.086, Y0 + .048), (.068, Y0 + .085), (.062, Y0 + .150), (.064, Y0 + .215), (.078, Y0 + .250), (.100, Y0 + .268), (.126, Y0 + .276), (.129, Y0 + .284), (.129, K0 - .006), (.126, K0), (.090, K0), (0, K0)], 52, tajam=34), cor, kepadatan=1.)
for y in (Y0 + .115, Y0 + .185): h.tambah(ring((0, y, 0), (0, 1, 0), .0640, .0052, 44, 8), cor, kepadatan=.6)
at = np.arange(4) * TAU / 4 + TAU / 8
h.tambah([baut((np.cos(a) * .130, Y0 + .0235, np.sin(a) * .130), (0, 1, 0), .0105) for a in at], besi, kepadatan=.7)
h.tambah(bubut([(.090, K1), (.126, K1), (.129, K1 + .006), (.129, K1 + .020), (.126, K1 + .026), (.108, K1 + .032), (.098, K1 + .050), (.096, K1 + .120), (.098, K1 + .200), (.108, K1 + .222), (.124, K1 + .228), (.127, K1 + .234), (.127, K1 + .250), (.124, K1 + .256), (.104, K1 + .262), (.082, K1 + .286), (.056, K1 + .302), (.040, K1 + .308), (.036, K1 + .326), (.030, K1 + .332), (.0125, K1 + .332), (.0125, K1 + .300)], 52, tajam=34), cor, kepadatan=1.)
h.tambah(balik(bubut([(.090, K1 + .004), (0, K1 + .004)][::-1], 40, tajam=30)), polos('#12201b', .9), kepadatan=.3)
h.tambah([bubut([(.026, K1 + .326), (.026, K1 + .344), (.022, K1 + .349), (.0115, K1 + .349), (.0115, K1 + .326)], 6, tajam=20)], kng, kepadatan=.8)                                            # mur penekan batang
h.tambah([baut((np.cos(a) * .114, K1 + .2545, np.sin(a) * .114), (0, 1, 0), .0078) for a in np.arange(6) * TAU / 6 + .3], besi, kepadatan=.6)
for a in at + 0.: p = np.array([np.cos(a) * .1135, 0, np.sin(a) * .1135]); h.tambah(silin(p + (0, K0 - .034, 0), p + (0, K1 + .050, 0), .0056, bevel=.001, sisi=12), baja, kepadatan=.5); h.tambah([baut(p + (0, K1 + .0265, 0), (0, 1, 0), .0095), baut(p + (0, K0 - .0235, 0), (0, -1, 0), .0095, cincin=False)], besi, kepadatan=.6)
h.tambah([ring((0, K0 + .004, 0), (0, 1, 0), .0865, .0052, 44, 8), ring((0, K1 - .004, 0), (0, 1, 0), .0865, .0052, 44, 8)], karet('#1b1c1d'), kepadatan=.6)
# ---- katup bawah
h.tambah(bubut([(.079, K0), (.079, K0 + .010), (.076, K0 + .013), (.034, K0 + .013), (.030, K0 + .010), (.030, K0), ], 40, tajam=40), kng, kepadatan=.8, bayang=False); h.tambah(bubut([(0, K0 + .002), (.031, K0 + .002)][::-1], 24), polos('#0c1a22', .5), kepadatan=.4)
def katup(c): return [silin(c + (-.046, 0, 0), c + (-.046, .0060, 0), .0395, .0380, bevel=.0012, sisi=34), silin(c + (-.046, .006, 0), c + (-.046, .011, 0), .014, .012, bevel=.001, sisi=20), balok((.024, .005, .022), .0015, 1, c=c + (-.006, .003, 0)), silin(c + (0, .003, -.014), c + (0, .003, .014), .0040, bevel=.0008, sisi=10)]
h.tambah(katup(h.r.pos['katup_bawah'] - (0, .0025, 0)), polos('#a5562c', .32, .55, .04), 'katup_bawah', kepadatan=.9, bayang=False); h.tambah([balok((.010, .012, .006), .0015, 1, c=h.r.pos['katup_bawah'] + (.001, .000, s * .017)) for s in (-1, 1)], kng, kepadatan=.5, bayang=False)
# ---- piston berlapis kulit
h.tambah(bubut([(.034, YP - .017), (.072, YP - .017), (.0765, YP - .013), (.0765, YP - .010), (.074, YP - .008), (.074, YP + .008), (.0765, YP + .010), (.0765, YP + .0135), (.072, YP + .018), (.034, YP + .018), (.030, YP + .014), (.030, YP - .014)], 44, tajam=40, tutup=True), kng, 'piston', kepadatan=.9, bayang=False)
h.tambah(bubut([(.072, YP - .0085), (.0785, YP - .0085), (.0790, YP + .004), (.0785, YP + .0090), (.072, YP + .0085)], 44, tajam=50, tutup=True), kulit('#6a3d20', .6), 'piston', kepadatan=.8, bayang=False); h.tambah(katup(h.r.pos['katup_piston'] - (0, .0025, 0)), polos('#a5562c', .32, .55, .04), 'katup_piston', kepadatan=.9, bayang=False)
b_ = np.linspace(-.046, .046, 9)                                                            # sengkang penghubung piston ke batang, di atas katup
h.tambah([sapu(haluskan_jalur([(0, YP + .014, s * .058), (0, YP + .050, s * .054), (0, YP + .078, s * .030), (0, YP + .086, 0)], 5), persegi(.016, .0065, .002, 1), atas=(1, 0, 0), putar_=np.pi / 2) for s in (-1, 1)] + [silin((0, YP + .078, 0), (0, YP + .100, 0), .0125, bevel=.002, sisi=18)] + [balok((.010, .012, .006), .0015, 1, c=h.r.pos['katup_piston'] + (.001, .000, s * .017)) for s in (-1, 1)], kng, 'piston', kepadatan=.7, bayang=False)
# ---- batang piston dan mata sambungnya
h.tambah(silin((0, YP + .086, 0), (0, UD[1] - .022, 0), .0090, bevel=.001, sisi=18), baja_batang, 'batang', kepadatan=.7, bayang=False)
h.tambah([ubah(ekstrusi(poli_bulat([(-.016, -.040), (.016, -.040), (.017, .010), (.010, .018), (-.010, .018), (-.017, .010)], .008), .0075, .0015, n=1), roty(np.pi / 2), (s * .0165, UD[1], 0)) for s in (-1, 1)] + [balok((.040, .014, .030), .003, 1, c=(0, UD[1] - .036, 0)), silin((-.026, UD[1], 0), (.026, UD[1], 0), .0070, bevel=.001, sisi=14)] + [silin((s * .0255, UD[1], 0), (s * .0300, UD[1], 0), .0115, bevel=.001, sisi=16) for s in (-1, 1)], besi, 'batang', kepadatan=.7, bayang=False)
# ---------------------------------------------------------------- garpu poros dan tuas
for s in (-1, 1): h.tambah(ubah(ekstrusi(poli_bulat([(-.118, K1 + .250), (-.040, K1 + .262), (-.066, PV[1] - .070), (PV[2] + .020, PV[1] + .004), (PV[2] + .010, PV[1] + .022), (PV[2] - .010, PV[1] + .022), (PV[2] - .020, PV[1] + .004), (-.128, PV[1] - .080)], .010), .012, .003, n=2), np.array([[0, 0, 1.], [0, 1., 0], [1., 0, 0]]), (s * .0290, 0, 0)), cor, kepadatan=.8)
h.tambah(balok((.070, .018, .078), .006, 2, c=(0, K1 + .262, -.080)), cor, kepadatan=.7); h.tambah([silin((-.042, *PV[1:]), (.042, *PV[1:]), .0085, bevel=.001, sisi=16)] + [baut((s * .0352, *PV[1:]), (s, 0, 0), .0125, .009) for s in (-1, 1)], besi, kepadatan=.7)
JT = haluskan_jalur([(0, PV[1], PV[2] - .010), (0, PV[1] + .006, PV[2] - .080), (0, PV[1] - .018, PV[2] - .190), (0, PV[1] - .090, PV[2] - .300), (0, PV[1] - .200, PV[2] - .385), (0, PV[1] - .330, PV[2] - .430)], 6); m = len(JT); tb = np.linspace(0, 1, m)
h.tambah(sapu(JT, persegi(1., 1., .30, 3), skala=np.stack([np.interp(tb, [0, 1], [.022, .018]), np.interp(tb, [0, .5, 1], [.040, .030, .022])], 1), atas=np.gradient(JT, axis=0) @ rotx(np.pi / 2).T * -1), cor, 'tuas', kepadatan=.9, bayang=False)
h.tambah([ubah(ekstrusi(poli_bulat([(PV[2] - .030, PV[1] - .020), (PV[2] + .030, PV[1] - .017), (UD[2] + .004, UD[1] - .0155), (UD[2] + .0155, UD[1]), (UD[2] + .004, UD[1] + .0155), (PV[2] + .030, PV[1] + .017), (PV[2] - .030, PV[1] + .024)], .008), .0215, .004, n=2), np.array([[0, 0, 1.], [0, 1., 0], [1., 0, 0]])), silin((-.0205, *PV[1:]), (.0205, *PV[1:]), .0250, bevel=.003, sisi=24)], cor, 'tuas', kepadatan=.8, bayang=False)
gz = satuan(JT[-1] - JT[-3]); p0 = JT[-1] - gz * .010; h.tambah(bubut([(0, 0), (.0150, .001), (.0165, .006), (.0155, .014), (.0175, .045), (.0190, .075), (.0175, .105), (.0160, .122), (.0195, .132), (.0200, .144), (.0150, .153), (0, .155)], 26, p0, gz, tajam=50), kayu('#a8703a', arah=1, skala=.6, kasar=.42), 'tuas', kepadatan=1.2, bayang=False); h.tambah(silin(p0 - gz * .012, p0 + gz * .010, .0185, bevel=.002, sisi=22), kng, 'tuas', kepadatan=.6, bayang=False)
# ---------------------------------------------------------------- pancuran
YS = K1 + .135; JP = haluskan_jalur([(0, YS, .070), (0, YS + .006, .135), (0, YS + .006, .200), (0, YS - .008, .262), (0, YS - .040, .295), (0, ME[1] + .012, ME[2])], 6); m = len(JP); tb = np.linspace(0, 1, m)
h.tambah(sapu(JP, lingkaran(1., 24), skala=np.interp(tb, [0, .18, .45, .85, 1], [.050, .040, .034, .032, .034]), ujung=False), cor, kepadatan=.9); gz2 = satuan(JP[-1] - JP[-2]); u_ = JP[-1]
h.tambah(bubut([(.034, -.016), (.040, -.012), (.042, .002), (.040, .012), (.035, .016), (.0285, .014), (.0270, .004), (.0270, -.016)], 32, u_, gz2, tajam=45, tutup=True), cor, kepadatan=.9); h.tambah(balik(bubut([(0, -.014), (.0300, -.014)], 28, u_, gz2)), polos('#0d1714', .8), kepadatan=.3)
h.tambah(ubah(ekstrusi(lingkaran(.060, 30), .016, .004, n=2), None, (0, YS, .092)), cor, kepadatan=.6); h.tambah([baut((np.cos(a) * .047, YS + np.sin(a) * .047, .100), (0, 0, 1), .0065, cincin=False) for a in np.arange(4) * TAU / 4 + TAU / 8], besi, kepadatan=.5)
h.tambah([sapu(haluskan_jalur([(0, YS + .036, .215), (0, YS + .052, .222), (0, YS + .054, .240), (0, YS + .030, .250)], 5), persegi(.014, .008, .0025, 1), atas=(1, 0, 0), putar_=np.pi / 2)], cor, kepadatan=.5)                                            # kait gantungan ember
# ---------------------------------------------------------------- ember seng
sg0 = logam('#cdd3d7', .36, .06, 1, kotor=.2)
def sg_(P, N, px, info): r = sg0(P, N, px, info); c = voronoi(P / .016, 5, .9)[2]; r['warna'] = np.clip(r['warna'] * (.90 + .20 * c)[:, None], 0, 1); r['kasar'] = np.clip(r['kasar'] + .10 * (c - .5), .1, 1); return r
re = lambda y: RE0 + (RE1 - RE0) * np.clip((y - Y0) / HE, 0, 1)
PE = [(0, .010), (RE0 - .006, .010), (RE0 - .002, .002), (RE0 + .004, .000), (RE0 + .005, .010)] + [(re(Y0 + y) + dy, y) for y, dy in ((.030, .000), (.066, .000), (.072, .0035), (.078, .000), (.150, .000), (.156, .0035), (.162, .000), (.222, .000))] + [(RE1 + .003, HE - .006), (RE1 + .0055, HE), (RE1 + .002, HE + .0045), (RE1 - .002, HE), (RE1 - .004, .222)]
h.tambah(bubut([(a, Y0 + b) for a, b in PE], 56, (0, 0, ZE), tajam=42), sg_, kepadatan=1.); h.tambah(balik(bubut([(0, Y0 + .012), (RE0 - .003, Y0 + .012), (RE1 - .004, Y0 + .222)], 48, (0, 0, ZE), tajam=42)), logam('#a8aeb3', .42, .08, kotor=.4), kepadatan=.7)
h.tambah([ubah(ekstrusi(poli_bulat([(-.018, -.024), (.018, -.024), (.014, .016), (-.014, .016)], .006), .005, .0015, n=1), roty(s * np.pi / 2), (s * (RE1 + .001), Y0 + HE - .026, ZE)) for s in (-1, 1)], sg_, kepadatan=.6); h.tambah([ring((s * (RE1 + .007), Y0 + HE - .020, ZE), (1, 0, 0), .0085, .0022, 16, 6) for s in (-1, 1)], baja, kepadatan=.5)
a = np.linspace(0, np.pi, 29); yg = Y0 + HE - .020; RG = RE1 + .0085; h.tambah(sapu([(np.cos(t) * RG, yg + np.sin(t) * .150, ZE) for t in a], lingkaran(.0028, 8)), baja, 'gagang_ember', kepadatan=.5, bayang=False); h.tambah(sapu([(np.cos(t) * RG, yg + np.sin(t) * .150, ZE) for t in np.linspace(np.pi * .37, np.pi * .63, 12)], lingkaran(.0085, 14)), kayu('#a8703a', arah=0, skala=.5, kasar=.45), 'gagang_ember', kepadatan=.8, bayang=False)
# ---------------------------------------------------------------- air (diletakkan sebelum kaca supaya terlihat di baliknya)
WA, WB = '#6fb7dc', '#a9d9ef'; HB = YP - .018 - (K0 + .012); HA = K1 - (YP + .018)
h.kaca(bubut([(0, K0 + .012), (RD - .0012, K0 + .012), (RD - .0012, YP - .018), (0, YP - .018)], 40, tajam=40), 'air_bawah', WA, .52, .05, nama='air_tabung'); h.kaca(bubut([(0, YP + .018), (RD - .0012, YP + .018), (RD - .0012, K1), (0, K1)], 40, tajam=40), 'air_atas', WA, .52, .05)
HC = ME[1] - (Y0 + .012); t = np.linspace(0, 1, 16); rgk = 1 + .07 * np.sin(t * 23); h.kaca(sapu([(0, ME[1] + .010 - (HC + .010) * q, ZE) for q in t], lingkaran(1., 18), skala=np.stack([np.interp(t, [0, .10, .5, 1], [.0262, .0235, .0165, .0140]) * rgk, np.interp(t, [0, .10, .5, 1], [.0262, .0215, .0150, .0135]) * rgk[::-1]], 1)), 'curah', WB, .62, .05, nama='air_curah')
def muka_air(R0, n=9, m=44):
    V = [(0, 0, 0)]; F = [(0, 1 + (k + 1) % m, 1 + k) for k in range(m)]
    for i in range(1, n + 1): r = i / n; V += [(np.cos(TAU * k / m) * R0 * r, .0030 * np.sin(r * 24) * np.exp(-r * 2.2), np.sin(TAU * k / m) * R0 * r) for k in range(m)]
    for i in range(n - 1): F += [q for k in range(m) for q in ((1 + i * m + k, 1 + i * m + (k + 1) % m, 1 + (i + 1) * m + (k + 1) % m), (1 + i * m + k, 1 + (i + 1) * m + (k + 1) % m, 1 + (i + 1) * m + k))]
    V, F = np.array(V), np.array(F); N = normal_jala(V, F); return Jala(V + h.r.pos['air_ember'], F, N, None) if N[:, 1].mean() > 0 else Jala(V + h.r.pos['air_ember'], F[:, ::-1].copy(), -N, None)
h.kaca(muka_air(RE0 - .002), 'air_ember', '#5aa6cc', .74, .04, nama='air_ember')
for i in range(NP): h.kaca(bola((.0050, .0065, .0050), tuple(h.r.pos['percik_%d' % i]), 9, 6), 'percik_%d' % i, WB, .70, .05)
h.kaca(bubut([(RK, K0 + .002), (RK, K1 - .002)], 48, tajam=40), 'akar', '#e3f2f6', .17, .03, nama='kaca_tabung')
h.rakit(1536, 1024); print('segitiga', sum(len(j.F) for j in h.jala))
# ---------------------------------------------------------------- gerak
def pose(p=1., kp=0., kb=0., alir=0., isi=.30, t=0., gg=.0):
    """p = letak piston 0 (bawah) .. 1 (atas); kp, kb = bukaan katup piston dan katup bawah 0..1; alir = deras pancuran 0..1; isi = tinggi air ember 0..1."""
    a = np.arcsin((1 - 2 * p) * np.sin(AM)); R, T = {}, {}; R['tuas'] = rotx(a); u = PV + rotx(a) @ (UD - PV); L = UD[1] - h.r.pos['batang'][1]; dy = u[1] - np.sqrt(L * L - u[2] ** 2) - h.r.pos['batang'][1]; T['piston'] = np.array([0, dy, 0]); R['batang'] = rotx(np.arcsin(np.clip(u[2] / L, -1, 1)))
    R['katup_piston'] = rotz(-.75 * kp); R['katup_bawah'] = rotz(-.75 * kb); R['air_bawah'] = np.diag([1, (HB + dy) / HB, 1]); R['air_atas'] = np.diag([1, (HA - dy) / HA, 1])
    yi = .012 + (HE - .050) * isi; T['air_ember'] = np.array([0, yi - .012, 0]); s = re(Y0 + yi) / RE0; gl = .25 + 1.3 * alir; R['air_ember'] = roty(.6 * np.sin(TAU * t)) @ np.diag([s, gl * (1 + .25 * np.sin(TAU * 4 * t)), s])
    H = ME[1] - (Y0 + yi); w = max(float(alir), 0.); R['curah'] = np.diag([max(w, .001) ** .5, max(H / HC * min(1., w * 4), .001), max(w, .001) ** .5]) @ np.eye(3); R['gagang_ember'] = rotx(-1.78 - .012 * gg)
    for i in range(NP):
        n = 'percik_%d' % i; f = (t * 3.0 + i / NP) % 1.; b = i * 2.399; q = float(ss((w - .25) / .3) * ss(f / .1) * ss((1 - f) / .2))
        if q < .02: tersembunyi(R, T, n); T[n] = np.array([0, -.02, 0])
        else: T[n] = np.array([np.cos(b) * (.015 + .060 * f), Y0 + yi + .004 + (.055 + .025 * np.sin(i * 3.)) * 4 * f * (1 - f), ZE + np.sin(b) * (.015 + .060 * f)]) - h.r.pos[n]; R[n] = np.eye(3) * q
    return R, T
klip(h, 'Diam', 2., lambda t, u: pose(1., 0., 0., 0., .30, 0.))
mul = lambda t, a, b: (lambda x: float(x * x * x * (x * (6 * x - 15) + 10)))(np.clip((t - a) / (b - a), 0, 1))
def langkah(f, diam=.0):
    """Satu putaran pompa: f 0..1, piston mulai di atas, turun (katup piston terbuka), lalu naik (katup bawah terbuka, air keluar)."""
    tr = .44; p = 1 - mul(f, .02, tr) + mul(f, tr + .04, .98); kp = ss((f - .03) / .07) * ss((tr + .01 - f) / .07); kb = ss((f - tr - .05) / .07) * ss((.985 - f) / .07); al = ss((f - tr - .12) / .10) * ss((1.02 - f) / .10) if f > .3 else ss((.02 - f) / .10) * 0; return p, float(kp), float(kb), float(al)
D1, N1, T1 = 10., 5, 1.5
def memompa(t, u):
    x = t / T1; sisa = .30 + .58 * mul(t, .8, N1 * T1) - .58 * mul(t, 8.0, 9.8)
    if x < N1: p, kp, kb, al = langkah(x % 1.)
    else: p, kp, kb, al = 1., 0., 0., 0.
    al = al if x < N1 else float(ss((.10 - (x - N1)) / .10)) * 0.
    return pose(p, kp, kb, al, sisa, t / D1 * 10, np.sin(TAU * t / D1 * 5))
klip(h, 'Memompa', D1, memompa); D2 = 8.
def cara(t, u): p, kp, kb, al = langkah(u); return pose(p, kp, kb, al * .8, .30 + .10 * mul(t, 4.4, 7.4) - .10 * mul(t, 0, 3.0) * 0 - .10 * mul(t, 7.4, 8.), u * 8)
klip(h, 'Cara_Kerja', D2, cara); h.simpan('pompa_air', 'Pompa Air Tangan')
