"""Layang-layang kertas (corak sendiri): kertas berangka bambu yang menggembung ditiup angin, tali kama, ekor panjang berpita dan berumbai,
benang, dan gulungan benang kayu berengkol pada dudukan. Klip: Diam, Terbang, Tarik_Ulur."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mesin import *
h = Mesin('Layang-Layang'); MI = np.radians(27); RK = rotx(MI); OK = np.array([0, 1.16, -.20]); lo2 = lambda p: OK + np.atleast_2d(np.asarray(p, float)) @ RK.T; lo1 = lambda *p: lo2(p)[0]; lokal = lambda P: (P - OK) @ RK
YT, YB, WX, YW = .310, -.420, .350, .055                                                    # pucuk atas, pucuk bawah, setengah lebar, tinggi sayap (koordinat lokal layang)
K = lo1(0, .030, .215)                                                                     # simpul tali kama
NE, LE = 12, 1.10; D0 = satuan((0, -.50, -.87)); E0 = lo1(0, YB, -.004)                    # ekor: jumlah ruas, panjang, arah
CG = np.array([0, .135, .520]); RG = .0455                                                 # pusat gulungan, jari-jari lilitan benang
h.tulang('akar', None, (0, 0, 0)); h.tulang('simpul', 'akar', K); h.tulang('layang', 'akar', K); h.pasang('sayap_%s', 'layang', (0, 0, 0))
for q, sg in SISI.items(): h.r.pos['sayap_' + q] = lo1(sg * .050, .03, 0)
EK = h.deret('ekor', 'layang', [E0 + D0 * LE * i / NE for i in range(NE)]); h.tulang('gulungan', 'akar', CG)
nb = len(h.r.nama); iw = {q: h.r.idx['sayap_' + q] for q in SISI}; il = h.r.idx['layang']
def bobot(V):
    x = lokal(V)[:, 0]; w = ss((np.abs(x) - .030) / .30) * .95; W = np.zeros((len(V), nb)); W[:, il] = 1 - w
    for q, sg in SISI.items(): W[:, iw[q]] += w * (x * sg > 0)
    return W
# ---------------------------------------------------------------- kertas
def lengkung(x, y):
    """Letak z lokal kertas: sayap melengkung ke belakang dan kertas menggembung di antara rangka."""
    w = np.where(y > YW, (YT - y) / (YT - YW), (y - YB) / (YW - YB)) * WX; a = np.clip(np.abs(x) / np.maximum(w, 1e-5), 0, 1); s = np.clip((YT - y) / (YT - YB), 0, 1); return -.070 * (np.abs(x) / WX) ** 1.7 - .030 * np.sin(np.pi * a) * np.sin(np.pi * s) ** .8
def lembar_(geser_z, balik_=False, n=34, m=22):
    ys = np.concatenate([np.linspace(YT, YW, n // 2 - 2, endpoint=False), np.linspace(YW, YB, n // 2 + 3)]); V = []
    for y in ys: w = ((YT - y) / (YT - YW) if y > YW else (y - YB) / (YW - YB)) * WX; x = np.linspace(-1, 1, 2 * m + 1) * w; V.append(np.stack([x, 0 * x + y, lengkung(x, 0 * x + y)], 1))
    V = np.vstack(V); k = 2 * m + 1; F = []
    for i in range(len(ys) - 1):
        for j in range(k - 1): a, b, c, d = i * k + j, i * k + j + 1, (i + 1) * k + j + 1, (i + 1) * k + j; F += [(a, d, c), (a, c, b)]
    F = np.array(F); A = np.linalg.norm(np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]), axis=1); F = F[A > 1e-9]; N = normal_jala(V, F); N[np.linalg.norm(N, axis=1) < .5] = (0, 0, 1); V = V + N * geser_z
    if balik_: F, N = F[:, ::-1].copy(), -N
    u, r = np.unique(F, return_inverse=True); V, N, F = V[u], N[u], r.reshape(-1, 3); return Jala(lo2(V), F, N @ RK.T, None)
MRH, KUN, BRU, PTH, TSK, JGA = '#d3262b', '#f7bd1f', '#1f56b5', '#fbf6ea', '#12857a', '#ee7a1c'
def corak(P, N, px, info, gelap=1.):
    """Matahari bersinar di tengah, sayap biru bergaris, ekor hijau bergaris, dan bingkai merah."""
    Q = lokal(P); x, y = np.abs(Q[:, 0]), Q[:, 1]; n = len(P); c = np.tile(lin(KUN), (n, 1)); T = lambda d: topeng(d, px, 1.3)
    e1 = ((YT - y) / (YT - YW) * WX - x) * np.cos(np.arctan2(WX, YT - YW)); e2 = ((y - YB) / (YW - YB) * WX - x) * np.cos(np.arctan2(WX, YW - YB)); tepi = np.minimum(e1, e2)
    s = .175 + .35 * np.abs(y - YW); c = campur(c, lin(BRU), T(s - x))                                                       # sayap biru
    for k in (.020, .052): c = campur(c, lin(PTH), T(np.abs(x - s - k) - .0065))
    b = -.205 + .55 * x; c = campur(c, lin(TSK), T(y - b))                                                                   # ujung bawah hijau berpita V
    for k in (.022, .055, .088): c = campur(c, lin(PTH if k != .055 else KUN), T(np.abs(y - b + k) - .0062))
    xs, ys = Q[:, 0], y - .035; r, a = np.hypot(xs, ys), np.arctan2(xs, ys); m = 12; u = np.abs((a / TAU * m) % 1. - .5) * 2; rs = .128 - .040 * (1 - u); c = campur(c, lin(JGA), T(r - rs - .010)); c = campur(c, lin(MRH), T(r - rs)); c = campur(c, lin(PTH), T(r - .074)); c = campur(c, lin(MRH), T(r - .062))
    b5 = np.abs((a / TAU * 8) % 1. - .5) * 2; c = campur(c, lin(KUN), T(r - (.046 - .026 * (1 - b5)))); c = campur(c, lin(BRU), T(r - .0125))
    c = campur(c, lin(PTH), T(tepi - .0195)); c = campur(c, lin(MRH), T(tepi - .0155))
    v = fbm(P / .05, 3, 4); g = derau(P / .0022, 6); rs_ = np.exp(-(Q[:, 0] / .0052) ** 2) * .22 + np.exp(-((y - ysp(Q[:, 0])) / .0052) ** 2) * .18; c = c * (1 + .05 * v + .05 * g - rs_ * (gelap != 1.))[:, None] * gelap      # bayangan bilah bambu samar
    return dict(warna=np.clip(c, 0, 1), kasar=np.clip(.62 + .05 * g, 0, 1), logam=np.zeros(n))
ysp = lambda x: YW + .050 * (1 - (x / WX) ** 2)
rel = lambda P: .0008 * fbm(P / .035, 4, 9)
h.tambah(lembar_(.0006), lambda P, N, px, info: corak(P, N, px, info, 1.), bobot, kepadatan=2.4, tinggi=rel, bayang=False); h.tambah(lembar_(-.0006, True), lambda P, N, px, info: corak(P, N, px, info, .86), bobot, kepadatan=1.3, tinggi=rel, bayang=False)
# ---- rangka bambu, benang tepi, ikatan
bb = bambu('#d4b36a', .16, 1); yy = np.linspace(YT + .012, YB - .010, 26); h.tambah(sapu(lo2(np.stack([0 * yy, yy, 0 * yy - .0062], 1)), persegi(.0105, .0070, .0025, 2), atas=RK @ np.array([0, 0, 1.])), bb, 'layang', kepadatan=1., bayang=False)
xx = np.linspace(-WX - .004, WX + .004, 39); xc = np.clip(xx, -WX, WX); zs = np.minimum(lengkung(xc, np.minimum(ysp(xc), np.where(np.abs(xc) < WX, (YT - np.abs(xc) / WX * (YT - YW)), YW))) - .0065, -.0130 + .0 * xc - .070 * (np.abs(xc) / WX) ** 1.7); h.tambah(sapu(lo2(np.stack([xx, ysp(xc), zs], 1)), persegi(.0085, .0060, .0022, 2), atas=RK @ np.array([0, 0, 1.])), bambu('#d9ba74', .14, 0), bobot, kepadatan=1., bayang=False)
TP = [(0, YT), (WX, YW), (0, YB), (-WX, YW)]; tepi = np.vstack([lerp(TP[i], TP[(i + 1) % 4], np.linspace(0, 1, 15, endpoint=False)[:, None]) for i in range(4)]); h.tambah(sapu(lo2(np.column_stack([tepi, lengkung(tepi[:, 0], tepi[:, 1])])), lingkaran(.0021, 6), tutup=True), kain_ := polos('#f4efe2', .8), bobot, kepadatan=.7, bayang=False)
mr = polos('#b3272a', .8, 0, .15, .004); h.tambah([lilitan(lo1(0, ysp(0) + s * .006 - .006, -.0100), lo1(0, ysp(0) + s * .006 + .006, -.0100), .0078, .0012, 3, 6, 12) for s in (-1, 1)] + [lilitan(lo1(0, y - .006, -.0062), lo1(0, y + .006, -.0062), .0062, .0012, 3, 6, 12) for y in (YT - .006, YB + .010)], mr, 'layang', kepadatan=.6, bayang=False); h.tambah([lilitan(lo1(s * (WX - .012), YW + .002, -.0765), lo1(s * (WX - .002), YW + .001, -.0785), .0052, .0011, 3, 6, 10) for s in (-1, 1)], mr, bobot, kepadatan=.6, bayang=False)
# ---- tali kama dan simpul
TK = [(0, .215, lengkung(0., .215)), (0, -.215, lengkung(0., -.215)), (.125, ysp(.125), float(lengkung(np.array(.125), np.array(ysp(.125))))), (-.125, ysp(.125), float(lengkung(np.array(.125), np.array(ysp(.125)))))]; wn = polos('#d8432c', .75, 0, .10, .004)
h.tambah([sapu([K, lo1(*p)], lingkaran(.0015, 6)) for p in TK], wn, bobot, kepadatan=.5, bayang=False); h.tambah([bola(.0050, tuple(K), 12, 8)] + [ubah(bubut([(0, 0), (.0062, .0004), (.0062, .0012), (0, .0016)], 14, tajam=40), RK @ rotx(np.pi / 2), lo1(p[0], p[1], p[2] + .0006)) for p in TK], wn, bobot, kepadatan=.6, bayang=False)
# ---------------------------------------------------------------- ekor: tali, pita kertas, rumbai
ek = lambda s: E0 + D0 * LE * s; fe = h.ruas_bobot(EK, ek(1.), .5); h.tambah(sapu([ek(s) for s in np.linspace(0, 1, 66)], lingkaran(.0020, 6)), wn, fe, kepadatan=.5, bayang=False); UX, UY, UZ = np.array([1., 0, 0]), -D0, np.cross((1., 0, 0), -D0); RE = np.stack([UX, UY, UZ], 1)
def pita(lebar=.072, tg=.032, n=9, m=11, lipat=4):
    """Setengah pita kertas berlipit: menyempit di simpul, melebar di ujung, dua sisi."""
    V = []
    for i in range(n):
        u = i / (n - 1); w = tg * (.16 + .84 * u ** .8)
        for j in range(m): v = j / (m - 1) * 2 - 1; V.append((lebar * u * (1 - .10 * v * v), w * v + .10 * lebar * u * 0, .0065 * (.25 + u) * np.sin(v * np.pi * lipat / 2 + .5) * (.4 + .6 * u)))
    V = np.array(V); F = np.array([q for i in range(n - 1) for j in range(m - 1) for q in ((i * m + j, (i + 1) * m + j, (i + 1) * m + j + 1), (i * m + j, (i + 1) * m + j + 1, i * m + j + 1))]); N = normal_jala(V, F); return [Jala(V + N * .0005, F, N, None), Jala(V - N * .0005, F[:, ::-1].copy(), -N, None)]
WP = [MRH, KUN, BRU, JGA, TSK, '#d6437e', KUN, BRU, MRH]
for i, s in enumerate(np.linspace(.075, .93, 9)):
    sk = 1.05 - .30 * s; c = ek(s); j_ = min(int(s * NE), NE - 1); q = RE @ roty(i * .9); kt = polos(WP[i], .60, 0, .06, .01, motif=[(lambda P, info, c=c, q=q, sk=sk: np.abs(np.abs((P - c) @ q[:, 0]) - .050 * sk) - .0042, PTH)])
    for a in (0, np.pi): h.tambah([ubah(x, q @ rotz(a + .12), c, sk) for x in pita()], kt, EK[j_], kepadatan=1.2, bayang=False)
    h.tambah(ubah(bola((.0062, .0085, .0062), sisi=12, baris=8), RE, c), polos(PTH, .7), EK[j_], kepadatan=.6, bayang=False)
rg = np.random.default_rng(3); ce = ek(1.); J = {}
for i in range(16):
    a = TAU * i / 16; L = .125 * rg.uniform(.85, 1.1); t = np.linspace(0, 1, 7); d = np.stack([np.cos(a) * .030 * t ** 1.3 + .003 * np.sin(t * 7 + i), -L * t, np.sin(a) * .030 * t ** 1.3], 1); J.setdefault(i % 4, []).append(sapu(ce + d @ RE.T, persegi(.0075, .0009, 0), atas=RE @ np.array([np.cos(a), .2, np.sin(a)])))
for k, js in J.items(): h.tambah(js, polos((MRH, KUN, BRU, TSK)[k], .62, 0, .08, .01), EK[-1], kepadatan=.8, bayang=False)
h.tambah(ubah(bubut([(0, -.014), (.0055, -.013), (.0070, -.006), (.0070, .004), (.0048, .010), (0, .011)], 16, tajam=50), RE, ce), polos(PTH, .7), EK[-1], kepadatan=.7, bayang=False)
# ---------------------------------------------------------------- benang dari gulungan ke simpul (ditarik dua tulang, sedikit melendut)
ub = satuan(K - CG); nq = satuan(np.cross((1., 0, 0), ub)); nq = nq if nq[2] < 0 else -nq; PQ = CG + nq * (RG + .0012); t = np.linspace(0, 1, 31); BN = lerp(PQ, K, t[:, None]) + np.outer(4 * t * (1 - t) * .045, satuan((0, -.8, -.6)) * .9); isi, ia = h.r.idx['simpul'], h.r.idx['akar']
def bobot_benang(V): w = np.clip(((V - PQ) @ (K - PQ)) / ((K - PQ) @ (K - PQ)), 0, 1); W = np.zeros((len(V), nb)); W[:, isi] = w; W[:, ia] = 1 - w; return W
h.tambah(sapu(BN, lingkaran(.0016, 6)), wn, bobot_benang, kepadatan=.5, bayang=False)
# ---------------------------------------------------------------- gulungan benang kayu dan dudukannya
ky, kt_, bs = kayu('#b9803f', arah=0, skala=.8, kasar=.42), kayu('#a06a34', arah=1, skala=.8, kasar=.46), logam('#b9bfc4', .28, .07)
h.tambah(balok((.300, .024, .200), .007, 2, c=(0, .020, CG[2])), ky, kepadatan=1.1); h.tambah([balok((.300, .010, .034), .004, 1, c=(0, .005, CG[2] + s * .076)) for s in (-1, 1)], kayu('#7d5026', arah=0, skala=.8), kepadatan=.7)
for s in (-1, 1): h.tambah(ubah(ekstrusi(poli_bulat([(-.046, .030), (.046, .030), (.026, CG[1] + .012), (.018, CG[1] + .030), (-.018, CG[1] + .030), (-.026, CG[1] + .012)], .012), .018, .004, n=2), np.array([[0, 0, 1.], [0, 1., 0], [1., 0, 0]]), (s * .0905, 0, CG[2])), kt_, kepadatan=1.); h.tambah([baut((s * .1000, .046, CG[2] + z), (s, 0, 0), .0052, segi=0, cincin=False) for z in (-.022, .022)], bs, kepadatan=.5); h.tambah(ring(CG + (s * .1000, 0, 0), (1, 0, 0), .0100, .0026, 22, 7), bs, kepadatan=.5)
x0, x1 = .052, .066; h.tambah(bubut([(.0062, -x1), (.060, -x1), (.064, -x1 + .003), (.064, -x0 - .003), (.060, -x0), (RG - .006, -x0), (RG - .006, x0), (.060, x0), (.064, x0 + .003), (.064, x1 - .003), (.060, x1), (.0062, x1)], 52, CG, (1, 0, 0), tajam=40), kayu('#c8924e', arah=0, skala=.7, kasar=.40, motif=[(lambda P, info: np.abs(np.hypot(P[:, 1] - CG[1], P[:, 2] - CG[2]) - .0575) - .0020, MRH)]), 'gulungan', kepadatan=1., bayang=False)
def cat_lilit(P, N, px, info): r = polos('#d8432c', .72, 0, .06, .01)(P, N, px, info); g = np.abs(np.sin(np.pi * (P[:, 0] + .004 * np.sin(np.arctan2(P[:, 1] - CG[1], P[:, 2] - CG[2]))) / .0034)); r['warna'] = np.clip(r['warna'] * (.70 + .42 * g)[:, None], 0, 1); return r
xl = np.linspace(-x0 + .0005, x0 - .0005, 13); h.tambah(bubut([(RG + .0012 * np.sin(x * 210) - .002 * (abs(x) > .049), x) for x in xl], 52, CG, (1, 0, 0), tajam=70), cat_lilit, 'gulungan', kepadatan=1.3, tinggi=lambda P: .0007 * np.abs(np.sin(np.pi * (P[:, 0] + .004 * np.sin(np.arctan2(P[:, 1] - CG[1], P[:, 2] - CG[2]))) / .0034)), bayang=False)
XE = .128; h.tambah([silin(CG + (-.112, 0, 0), CG + (XE + .004, 0, 0), .0065, bevel=.0012, sisi=18)], bs, 'gulungan', kepadatan=.6, bayang=False); h.tambah([ubah(ekstrusi(poli_bulat([(-.011, -.014), (.011, -.014), (.008, .070), (-.008, .070)], .007), .008, .0025, n=2), np.array([[0, 0, 1.], [0, 1., 0], [1., 0, 0]]), CG + (XE, 0, 0))], kt_, 'gulungan', kepadatan=.9, bayang=False); h.tambah([silin(CG + (XE, .058, 0), CG + (XE + .016, .058, 0), .0045, bevel=.001, sisi=12), silin(CG + (XE + .0035, 0, 0), CG + (XE + .0085, 0, 0), .0105, bevel=.0015, sisi=18)], bs, 'gulungan', kepadatan=.5, bayang=False); h.tambah(bubut([(0, .012), (.0100, .013), (.0118, .022), (.0125, .036), (.0115, .050), (.0080, .057), (0, .058)], 22, CG + (XE, .058, 0), (1, 0, 0), tajam=50), polos(MRH, .30, 0, .02), 'gulungan', kepadatan=.9, bayang=False)
h.rakit(1536, 1024); print('segitiga', sum(len(j.F) for j in h.jala))
# ---------------------------------------------------------------- gerak
def pose(t, D, geser=(0, 0, 0), sudut=(0, 0, 0), kepak=.05, ombak=.25, putar_=0., nf=4, condong=(0., 0.)):
    """geser = pindah simpul; sudut = angguk, geleng, guling; kepak = getar sayap; ombak = ayunan ekor; condong = arah ekor tambahan (x, y)."""
    R, T = {}, {}; g = np.asarray(geser, float); T['simpul'] = g; T['layang'] = g; Rl = euler(sudut); R['layang'] = Rl; w = TAU * t / D
    for q, sg in SISI.items(): a = kepak * (np.sin(nf * 2 * w + .6 * sg) + .5 * np.sin(nf * 3 * w + 1.3 * sg)); R['sayap_' + q] = putar(RK[:, 1], sg * a) @ putar(RK[:, 2], .25 * a)
    Rp = Rl
    for i, n in enumerate(EK):
        u = (i + 1) / NE; am = ombak * (.18 + .82 * u) ; ph = nf * w - i * .62; d = D0 + np.array([am * np.sin(ph) + condong[0] * u, .45 * am * np.cos(ph * 1. + .8) + condong[1] * u, 0]); Rw = dari_ke(D0, satuan(d)) @ putar(D0, .5 * am * np.sin(ph - .9)); b = ss(u * 2.2); Rw = campurR([Rl, Rw], [1 - b, b]) if b < 1 else Rw; R[n] = Rp.T @ Rw; Rp = Rw
    R['gulungan'] = rotx(putar_); return R, T
klip(h, 'Diam', 4., lambda t, u: pose(t, 4., (.030 * sn(u), .018 * sn(2 * u), 0), (.020 * sn(u + .1), .05 * sn(u + .2), -.05 * sn(u + .05)), .030, .42, nf=3))
def terbang(t, u):
    x, y = .38 * sn(u), .11 * sn(2 * u + .02) + .05; vx = cs(u); return pose(t, 6., (x, y, .06 * cs(2 * u) - .06), (.05 * cs(2 * u), .34 * vx * .6, -.42 * vx - .10 * sn(u)), .055, .62, nf=6, condong=(-.42 * vx, .10 * cs(2 * u)))
klip(h, 'Terbang', 6., terbang); D3 = 9.
mul = lambda t, a, b: (lambda x: float(x * x * x * (x * (6 * x - 15) + 10)))(np.clip((t - a) / (b - a), 0, 1)); ARAH = satuan(K - PQ)
def tarik(t, u):
    e = mul(t, .5, 3.7) * (1 - mul(t, 4.7, 8.5)); v = (mul(t + .05, .5, 3.7) * (1 - mul(t + .05, 4.7, 8.5)) - e) / .05; g = ARAH * .95 * e + np.array([.14 * sn(u), .02 * sn(3 * u), 0]); hnt = .05 * np.sin(TAU * 9 * u) * ss((t - 4.8) / .4) * ss((8.3 - t) / .4)
    return pose(t, D3, g, (-.16 * v + hnt * .5, .06 * sn(2 * u), -.10 * cs(u) + .10), .045, .52, TAU * 4 * e, nf=9, condong=(-.10 * cs(u), -.45 * v))
klip(h, 'Tarik_Ulur', D3, tarik); h.simpan('layang_layang', 'Layang-Layang')
