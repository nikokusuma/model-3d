"""Trenggiling Jawa: punggung, ekor, kaki, dan dahi tertutup ratusan sisik tanduk yang saling menindih (tiap sisik berbentuk sendiri dan mengikuti tulang),
muka dan perut berkulit pucat, mata kecil berkelopak tebal, daun telinga kecil, cakar depan panjang, lidah panjang, dan ekor lebar yang pipih.
Klip: Diam, Jalan, Makan, Menggulung."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mamalia import *; from inti import slerp, dari_ke
h = Mamalia('Trenggiling'); h.sigma = .010; rg = np.random.default_rng(8)
D = [(.056, .172, .092), (.076, .112, .060), (.070, .050, .086), (.068, .016, .104), (.068, .010, .134)]; B = [(.052, .170, -.150), (.078, .118, -.098), (.070, .046, -.160), (.069, .016, -.126), (.069, .010, -.088)]
EK = [(.150, -.222), (.122, -.300), (.097, -.382), (.077, -.466), (.062, -.552), (.053, -.636)]
h.rangka_std((.178, -.140), (.204, -.030), (.188, .070), [(.172, .130), (.160, .176)], (.150, .214), (.124, .246), EK, (.046, .196, .084), D, B, (.0375, .1560, .2240))
M = Medan(); h.tubuh(M, [((.150, -.222), .058, .050, .052), ((.172, -.165), .082, .076, .080), ((.192, -.085), .098, .090, .100), ((.198, -.010), .100, .090, .104), ((.190, .055), .090, .082, .092), ((.176, .115), .070, .066, .070)], [((.178, .095), .070, .066, .068), ((.164, .150), .054, .050, .052), ((.154, .195), .045, .042, .042), ((.151, .212), .043, .040, .038)],
    [((.050, .172, .088), .036, .056, .050), ((.066, .138, .074), .034, .042, .040), ((.075, .106, .064), .029, .031, .032), ((.073, .076, .074), .0245, .025, .026), ((.070, .050, .086), .0230, .022, .022), ((.068, .028, .096), .0240, .019, .017), ((.068, .019, .110), .0235, .015, .013)],
    [((.046, .172, -.152), .042, .066, .058), ((.066, .140, -.126), .042, .052, .050), ((.077, .108, -.112), .035, .037, .038), ((.074, .074, -.134), .0280, .028, .029), ((.070, .046, -.152), .0250, .023, .024), ((.069, .027, -.142), .0250, .019, .018), ((.069, .020, -.118), .0245, .016, .014)],
    k_badan=.020, k_leher=.034, k_kaki=.022, bulat=(.050, .040), bulat_kaki=(.010, .006), lebar_sendi=.36)
ekr = lorong([((.158, -.196), .060, .052, .050), ((.150, -.222), .064, .048, .044), ((.122, -.300), .066, .038, .034), ((.097, -.382), .061, .030, .027), ((.077, -.466), .052, .024, .021), ((.062, -.552), .040, .018, .016), ((.053, -.636), .026, .0125, .011), ((.050, -.690), .013, .0085, .008)], (.02, .012), n=90); te = h.ruas_bobot(['pinggul'] + h.ne, (0, .049, -.705), .5); M.tambah(ekr, .030, te)
h.tapak(M, 'd', .046, .020, r=.0078, tinggi=.026, k=.0045, n=3); h.tapak(M, 'b', .046, .026, r=.0058, tinggi=.024, k=.004, n=5, cakar=(.0150, .0034), warna_cakar='#b59d78')
A = Moncong(h, M, [((.152, .202), .0430, .0400, .0380), ((.150, .235), .0420, .0375, .0330, 2.1), ((.143, .272), .0350, .0310, .0250, 2.1), ((.133, .310), .0262, .0225, .0170, 2.2), ((.1245, .344), .0188, .0155, .0115, 2.2), ((.1200, .366), .0148, .0118, .0090, 2.2)], [((.1310, .232), .0215, .0080, .0130), ((.1262, .262), .0215, .0080, .0150), ((.1192, .300), .0170, .0072, .0118), ((.1140, .332), .0126, .0060, .0090), ((.1108, .351), .0094, .0046, .0066)], .26, .012, bulat=(.018, .009), bulat_b=(.010, .006),
    bibir_a=[(.0050, .1115, .3680), (.0098, .1110, .3580), (.0122, .1135, .3420), (.0150, .1175, .3240)], ra=(.0046, .0048, .0046, .0044), bibir_b=[(.0046, .1108, .3525), (.0086, .1120, .3400), (.0122, .1165, .3200)], rb=.0030, rongga_a=((0, .1120, .3420), (.0074, .0042, .022)), rongga_b=((0, .1110, .3340), (.0064, .0040, .020)), rapat=.055, kr=.0045)
dua(lambda sg: (M.tambah(elips((sg * .0270, .1520, .2780), (.0110, .0105, .0150)), .009, 'kepala'), M.tambah(elips((sg * .0220, .1580, .2860), (.0090, .0050, .0130), rotx(.28)), .006, 'kepala'), M.tambah(elips((sg * .0250, .1360, .2640), (.0140, .0150, .0220)), .012, 'kepala')))
A.hidung(M, (0, .1225, .3740), (.0108, .0088, .0060), (.0050, .1215, .3800), (.0022, .0018, .0024), k=.004); A.soket(M, (.0302, .1517, .2843), (.0058, .0056, .0058), roty(.85), .0015)
# ---------------------------------------------------------------- kulit telanjang: muka dan perut pucat, kulit gelap di sela sisik
pucat, merah, gelap, prt = lin('#ad9482'), lin('#bb8578'), lin('#4b3a2b'), lin('#c7ae9a')
TP = [(.300, .134), (.245, .150), (.205, .153), (.155, .165), (.100, .178), (.040, .193), (-.030, .199), (-.090, .192), (-.160, .173), (-.222, .150), (-.300, .122), (-.382, .097), (-.466, .077), (-.552, .062), (-.636, .053), (-.700, .049)]; ZT = np.array([a for a, _ in TP][::-1]); YT_ = np.array([b for _, b in TP][::-1]); yt = PchipInterpolator(ZT, YT_)
def warna(P, N, px, info):
    x, y, z = P.T; n = len(P); v, f = fbm(P / .030, 4, 3), fbm(P / .006, 3, 5); a = np.degrees(np.arctan2(np.abs(x), y - yt(np.clip(z, -.7, .3)))); w = np.tile(pucat, (n, 1)) * (1 + .14 * v + .10 * f)[:, None]
    bd = ss((np.interp(z, [-.2, .05, .13, .19, .225, .26, .31], [122, 116, 108, 98, 84, 62, 38]) - a + 6 * v) / 9) * ss((.318 - z) / .012) * (z > -.20); kk = ss((np.abs(x) - .062) / .010) * (y < .14) * (y > .030); ek = ss((-.205 - z) / .02); w = campur(w, prt * (1 + .12 * v)[:, None], ss((a - 110) / 15) * (z < .2)); w = campur(w, gelap * (1 + .2 * f)[:, None], np.clip(np.maximum.reduce([bd, kk, ek]), 0, 1)); w = campur(w, merah, .55 * ss((z - .335) / .03)); w = campur(w, lin('#6b5344'), .5 * ss((.0135 - np.hypot(np.abs(x) - .030, np.hypot(y - .1515, z - .285))) / .006))
    w = campur(w, lin('#7a6250'), ss((.030 - y) / .010) * .5); return A.cat(P, N, dict(warna=w, kasar=np.full(n, .66) + .08 * f, bulu=np.zeros(n)), hidung='#b47f74', dalam='#9a5055', bibir='#8a6558', tebal_bibir=.35)
cat, tg = kat_kulit(warna, sk=.0060, kasar=.66, relief=.0008, kontras=.20); kw = lambda V: ss((V[:, 2] - .236) / .03)[:, None]; jk = h.kulit(M, .0027, 13000, cat, tg, halus_bobot=8, fokus=[((0, .135, .300), .09, 1.8), ((.030, .1517, .284), .016, 5.), ((-.030, .1517, .284), .016, 5.)], sisa=.004, bobot=lambda V: h.bobot_medan(M, V, .010) * (1 - kw(V)) + h.bobot_medan(M, V, .0028) * kw(V), kunci_rahang=lambda V: .75 * kw(V)[:, 0])
ck = lambda P, N, px, info: np.tile(lin('#b8917f'), (len(P), 1)); luar_, dalam_ = telinga(np.array([.0375, .1560, .2240]), np.array([.0375, .1560, .2240]) + satuan((.70, .62, -.36)) * .025, [(0, .018), (.35, .030), (.7, .027), (1, .010)], [(0, 1.7), (.5, 1.1), (1, .7)], (.75, -.05, .75), .0032, lentik=.05); h.keras([luar_, dalam_], kat_kulit(ck, sk=.005, relief=.0004)[0], 'telinga_%s', dua=True)
h.mata((.0290, .1517, .2836), .0062, (.86, .16, .48), iris='#140c07', pupil='penuh', kelopak='#8f7462', tutup=.34, bawah=.28, sklera='#140c07', besar_iris=1.3, tepi='#4a372b')
# ---- cakar depan panjang melengkung (tiga besar) dan dua kecil di samping
for x, L, r in ((.0530, .034, .0062), (.0680, .042, .0074), (.0830, .034, .0062)):
    a = np.array([x, .0110, .1215]); h.keras(duri([a + (0, .002, -.010), a + (0, .0055, .010), a + (0, .0020, .010 + L * .48), a + (0, -.0086, .006 + L * .92)], r, .0010, 10, 5, elips=(.72, 1.)), cat_tanduk('#a98f6a', '#d9c69c', sk=.005, kasar=.36, titik=a, panjang=.05, arah=2), h.nd[3], dua=True, kepadatan=1.)
for x in (.0450, .0915): a = np.array([x, .0140, .1060]); h.keras(duri([a + (0, 0, -.006), a + (0, .001, .006), a + (0, -.007, .0150)], .0038, .0008, 8, 4, elips=(.7, 1.)), cat_tanduk('#a98f6a', sk=.005, kasar=.38), h.nd[2], dua=True, kepadatan=.7)
# ---------------------------------------------------------------- sisik tanduk
def tekstur_sisik(H=256, W=128):
    y, x = (np.mgrid[0:H, 0:W] + .5) / np.array([H, W]).reshape(2, 1, 1); u = x * 2 - 1; s = fbm(np.stack([(u * 11 * (1 - .35 * y)).ravel(), (y * 1.4).ravel(), np.zeros(H * W)], 1), 4, 4).reshape(H, W); g = fbm(np.stack([(u * 2.2).ravel(), (y * 4.).ravel(), np.ones(H * W)], 1), 3, 9).reshape(H, W); tp = np.maximum(y, np.abs(u) ** 3 * .92); c = campur(campur(np.tile(lin('#5a4024'), (H * W, 1)), lin('#93703f'), ss((y.ravel() - .22) / .45)), lin('#d2b27a'), .72 * ss((tp.ravel() - .80) / .16)); c = c.reshape(H, W, 3) * (1 + .36 * s + .16 * g)[..., None]; c *= (1 - .55 * ss((.30 - y) / .22))[..., None]; ht = nd.gaussian_filter(s, .6); gx, gy = np.gradient(ht, axis=1) * 3.2, np.gradient(ht, axis=0) * 3.2; N = np.stack([-gx, gy, np.ones_like(gx)], -1); N /= np.linalg.norm(N, axis=-1, keepdims=True); return jpeg(ke_srgb(np.clip(c, 0, 1)), 88, 0), jpeg(N * .5 + .5, 86, 0)
tc, tn = tekstur_sisik(); bs = Bahan('sisik', '#ffffff', .46, 0., t_warna=tc, t_normal=tn, dua_sisi=True); UU, VV = np.linspace(-1, 1, 5), np.array([0, .22, .45, .68, .86, 1.]); WV = np.interp(VV, [0, .22, .45, .68, .86, 1.], [.74, .95, 1., .86, .55, .10])
def satu_sisik(p, n, d, L, w, angkat=.14, lengkung=.10, cembung=.17, tint=1.):
    """Perisai tanduk: pangkal terbenam di kulit, ujung terangkat menindih sisik di belakangnya; berbibir tebal. d = arah tumbuh, n = arah keluar."""
    d = satuan(d - (d @ n) * n); s = np.cross(n, d); R0 = putar(s, angkat); d1, n1 = R0.T @ d, R0.T @ n                     # ujung terangkat keluar
    if (d1 @ n) < 0: d1, n1 = R0 @ d, R0 @ n
    U, V_ = np.meshgrid(UU, VV); wv = np.repeat(WV[:, None], 5, 1); X = U * wv * w / 2; Y = (V_ - .10 * (U ** 2) * (V_ > .5) * (1 - V_) * 2) * L; Z = cembung * w * (1 - U ** 2 * .95) * np.interp(V_, [0, .5, 1], [.9, 1., .35]) - lengkung * L * V_ ** 2; P = p - n * min(.0030, .060 * L) + X[..., None] * s + Y[..., None] * d1 + Z[..., None] * n1
    m, k = P.shape[:2]; P = P.reshape(-1, 3); i = np.arange((m - 1) * k).reshape(m - 1, k)[:, :-1].ravel(); F = np.vstack([np.stack([i, i + 1, i + k + 1], 1), np.stack([i, i + k + 1, i + k], 1)]); N = normal_jala(P, F)
    if (N @ n1).mean() < 0: F, N = F[:, ::-1].copy(), -N
    e = np.concatenate([np.arange(1, m) * k, (m - 1) * k + np.arange(1, k), (np.arange(1, m - 1) * k + k - 1)[::-1]]); c = P.mean(0); Q = P[e] - n1 * .055 * w + (c - P[e]) * .03; b = len(P); j = np.arange(len(e) - 1); F2 = np.vstack([np.stack([e[j], e[j + 1], b + j + 1], 1), np.stack([e[j], b + j + 1, b + j], 1)]); V = np.vstack([P, Q]); ot = satuan_baris((P[e] - c) - ((P[e] - c) @ n1)[:, None] * n1); N2 = np.vstack([N, satuan_baris(ot * .9 - n1 * .25)]); N2[e] = satuan_baris(N2[e] + ot * .45); fn = np.cross(V[F2[:, 1]] - V[F2[:, 0]], V[F2[:, 2]] - V[F2[:, 0]]); bd = (fn * N2[b + np.r_[j, j]]).sum(1) < 0; F2[bd] = F2[bd][:, ::-1]
    uv = np.column_stack([(U.ravel() + 1) / 2, V_.ravel()]); uv = np.vstack([uv, uv[e]]); C = np.ones((len(V), 3)) * np.asarray(tint); C[b:] *= .62; return Jala(V, np.vstack([F, F2]), N2, bs, uv, C=np.clip(C, 0, 1))
pohon = cKDTree(jk.V); S_ = []
def tempel_sisik(p, n, d, L, w, **k):
    t = rg.uniform(.74, 1.02) * np.array([1, rg.uniform(.94, 1.01), rg.uniform(.84, 1.)]); j = satu_sisik(p, n, d, L, w, tint=t, **k); i = pohon.query(p)[1]; j.J, j.W = np.repeat(jk.J[i][None], len(j.V), 0), np.repeat(jk.W[i][None], len(j.V), 0); S_.append(j)
def keluar(c, d, r0, r1):
    t = np.linspace(r0, r1, 140); P = c + t[:, None] * d; f = M.nilai(P, detail=False); i = int(np.argmax(f > 0)); a, b = P[max(i - 1, 0)], P[i]; fa, fb = f[max(i - 1, 0)], f[i]; p = a + (b - a) * np.clip(-fa / max(fb - fa, 1e-9), 0, 1); return p, M.normal(p[None], 3e-3, detail=False)[0], bool((f > 0).any())
# badan, leher, dahi, dan ekor: barisan melingkar berselang-seling sepanjang garis tengah
z = .314; baris = 0; LS = lambda z: np.interp(z, [-.70, -.60, -.45, -.25, -.05, .08, .15, .21, .26, .32], [.024, .034, .044, .052, .054, .047, .037, .028, .0215, .0150]); BT = lambda z: np.interp(z, [-.70, -.235, -.205, -.17, .05, .13, .19, .225, .26, .32], [180, 180, 150, 126, 120, 112, 102, 90, 70, 48])
while z > -.700:
    L = float(LS(z)); w = L * .92; c = np.array([0, float(yt(z)), z]); T_ = satuan((0, float(yt(z - .004) - yt(z + .004)), -.008)); up = satuan(np.cross(np.cross(T_, (0, 1., 0)), T_)); aw = np.radians(float(BT(z))); arc = []                                    # kelilingi penampang
    hh = np.linspace(-aw, aw, 73); Q = []
    for a in hh: d = np.sin(a) * np.array([1., 0, 0]) + np.cos(a) * up; q = keluar(c, d, .002, .20); Q.append(np.concatenate([q[0], q[1]]))
    Q = np.array(Q); s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(Q[:, :3], axis=0), axis=1))]); tutup = aw > np.pi - .01; jr = w * .80; n_ = max(int(round(s[-1] / jr)), 3); n_ = n_ if (n_ % 2 == 0) == bool(tutup) else n_ + 1; st = s[-1] / n_
    pos_ = (np.arange(n_) + (.5 if baris % 2 else 0.)) * st if tutup else s[-1] / 2 + (np.arange(-(n_ // 2), n_ // 2 + 1) + (.5 if baris % 2 else 0.)) * st
    for q in pos_:
        if q < -1e-6 or q > s[-1] + 1e-6: continue
        X = np.array([np.interp(q, s, Q[:, k]) for k in range(6)]); n = satuan(X[3:]); p = X[:3]
        if min(np.linalg.norm(p * np.sign(p[0] + 1e-9) * (1, 0, 0) + p * (0, 1, 1) - (.0284, .1535, .2810)) / .0135, np.linalg.norm(p * np.sign(p[0] + 1e-9) * (1, 0, 0) + p * (0, 1, 1) - (.0400, .1580, .2330)) / .0130, np.linalg.norm(p * np.sign(p[0] + 1e-9) * (1, 0, 0) + p * (0, 1, 1) - (.0335, .1555, .2650)) / .0110) < 1: continue                 # beri tempat bagi mata dan telinga
        sm = np.clip(1 - .30 * (abs(q - s[-1] / 2) / (s[-1] / 2)) ** 4, .6, 1) if not tutup else 1.; d = T_ + np.array([0, -.30 * (1 - abs(n[1])) * (z > -.18) * (z < .20), 0]); tempel_sisik(p, n, d, L * (1 + .24 * ss((z + .04) / .05) * ss((.15 - z) / .05)) * sm * rg.uniform(.95, 1.05), w * (1 + .10 * ss((z + .04) / .05) * ss((.15 - z) / .05)) * sm * rg.uniform(.96, 1.04), angkat=.13 if z < .20 else .15)
    z -= L * float(np.interp(z, [-.30, -.18, -.06, .0, .14, .20, .22], [.50, .47, .47, .40, .38, .50, .55])); baris += 1
# kaki: sisik di sisi luar, tumbuh ke bawah
def sisik_kaki(P5, y0, y1, L0, L1, ar):
    P5 = np.asarray(P5, float)[:4]; y = y0; b = 0
    while y > y1:
        f = (y0 - y) / (y0 - y1); L = L0 + (L1 - L0) * f; c = np.array([np.interp(y, P5[::-1, 1], P5[::-1, k]) for k in range(3)]); na = ar; w = L * .92
        for i in range(-na, na + 1):
            a = (i + (.5 if b % 2 else 0)) * .50
            if abs(a) > ar * .50 + .05: continue
            d = np.array([np.cos(a), 0, np.sin(a)])
            for sg in (1, -1):
                p, n, ok = keluar(c * (sg, 1, 1), d * (sg, 1, 1), .002, .09)
                if ok and p[0] * sg > .045: tempel_sisik(p, n, np.array([0, -1., -.25]), L * rg.uniform(.95, 1.05), w, angkat=.12)
        y -= L * .52; b += 1
sisik_kaki(D, .118, .034, .030, .019, 3); sisik_kaki(B, .128, .034, .033, .020, 3)
def satukan(js): o = 0; V, F, N, U, C, J, W = [], [], [], [], [], [], []; [(V.append(j.V), N.append(j.N), U.append(j.UV), C.append(j.C), J.append(j.J), W.append(j.W)) for j in js]; n = np.cumsum([0] + [len(j.V) for j in js]); F = np.vstack([j.F + k for j, k in zip(js, n)]); return Jala(np.vstack(V), F, np.vstack(N), bs, np.vstack(U), np.vstack(J), np.vstack(W), np.vstack(C))
h.jala.append(satukan(S_)); print('sisik', len(S_))
# ---------------------------------------------------------------- lidah panjang dan sarang semut (hanya saat makan)
NL = 4; l0, l1 = np.array(A.J((0, .1185, .272))), np.array(A.J((0, .1108, .346))); LD_ = h.deret('lidah', 'rahang', [l0 + (l1 - l0) * i / NL for i in range(NL)]); dl = satuan(l1 - l0); t = np.linspace(0, 1, 22); h.lentur(sapu(l0 + (l1 - l0) * t[:, None], lingkaran(1., 8, (1., .55)), skala=np.interp(t, [0, .5, .92, 1], [.0036, .0034, .0030, .0013])), polos('#c9737a', .28, 0, .08, .004), LD_, l1, kepadatan=.8)
ZS = .374; h.tulang('sarang', 'pinggul', (0, 0, ZS))
def gundukan(r=.085, tg_=.030, n=9, m=30):
    V = [(0, tg_, 0)] + [(np.cos(TAU * k / m) * r * i / n * (1 + .10 * np.sin(3 * TAU * k / m + 1)), tg_ * (.5 + .5 * np.cos(np.pi * i / n)) ** .85 * (1 + .12 * np.sin(5 * TAU * k / m) * (i / n)) - .0012 * (i == n), np.sin(TAU * k / m) * r * i / n) for i in range(1, n + 1) for k in range(m)]; F = [(0, 1 + (k + 1) % m, 1 + k) for k in range(m)] + [q for i in range(n - 1) for k in range(m) for q in ((1 + i * m + k, 1 + i * m + (k + 1) % m, 1 + (i + 1) * m + (k + 1) % m), (1 + i * m + k, 1 + (i + 1) * m + (k + 1) % m, 1 + (i + 1) * m + k))]; V, F = np.array(V, float), np.array(F); V[:, 1] += .003 * fbm(V / .012, 3, 4) * np.clip(V[:, 1] / .01, 0, 1); V = V + (0, 0, ZS); N = normal_jala(V, F); return Jala(V, F, N, None) if N[:, 1].mean() > 0 else Jala(V, F[:, ::-1].copy(), -N, None)
gk = gundukan(); tnh = lambda P, N, px, info: (lambda v, f: dict(warna=np.clip(np.tile(lin('#8a5a38'), (len(P), 1)) * (1 + .22 * v + .30 * f)[:, None], 0, 1), kasar=np.full(len(P), .95), logam=np.zeros(len(P))))(fbm(P / .02, 3, 3), derau(P / .0026, 6)); h.keras(gk, tnh, 'sarang', kepadatan=.7, tinggi=lambda P: .0012 * derau(P / .0026, 6)); sm = []
for i in range(15):
    a = i * 2.399; r = .012 + .060 * np.sqrt((i + .5) / 15); q = np.array([np.cos(a) * r, 0, np.sin(a) * r + ZS]); k = int(np.argmin(np.hypot(gk.V[:, 0] - q[0], gk.V[:, 2] - q[2]))); R = bingkai(gk.N[k], (np.cos(a * 1.7), 0, np.sin(a * 1.7))); c = gk.V[k] + gk.N[k] * .0016; sm += [ubah(bola(rr, cc, 8, 6), R, c) for rr, cc in (((.0013, .0012, .0017), (0, 0, .0036)), ((.0010, .0010, .0018), (0, 0, .0010)), ((.0016, .0015, .0024), (0, .0003, -.0026)))]
h.keras(sm, polos('#1c120d', .3), 'sarang', kepadatan=.4); h.rakit(1280, 896, q=80); print('segitiga', sum(len(j.F) for j in h.jala))
# ---------------------------------------------------------------- gerak
def simpan_lidah(R, T, k=0., goy=0., t=0.):
    """k 0..1 = panjang lidah terjulur."""
    T['lidah1'] = dl * (.092 * k - .006); R['lidah1'] = np.eye(3) * (1. if k > .03 else .001)
    for i, n in enumerate(LD_[1:]): R[n] = rotx(.16 * k + goy * np.sin(TAU * 5 * t - i * .9)) @ roty(goy * .8 * np.sin(TAU * 3 * t - i))
def sarang_(W, k): return {**W, 'sarang': np.block([[np.eye(3) * max(k, .001), np.array([[0.], [0. if k > .01 else .12], [ZS if k > .01 else 0.]])], [np.array([[0., 0., 0., 1.]])]])}
def endus(t, u, R, T): simpan_lidah(R, T); e = jendela(t, .6, 1.9, .3) + jendela(t, 2.7, 3.6, .3); R['kepala'] = R['kepala'] @ rotx(.030 * e * np.sin(TAU * 3 * t))
h.klip_diam(4., napas=.0030, ekor=.10, toleh=.24, kepala=(.07, .07), telinga=.3, extra=endus)
def jl(t, u, R, T): simpan_lidah(R, T); R['ekor1'] = R['ekor1'] @ rotx(-.06);
h.klip_jalan(1.4, .135, .022, naik=.0045, goyang=.10, angguk=.06, ekor=.14, guling=.06, depan=(0, .80, .60), belakang=(0, .50, .45), tapak=True, tumit=.70, dasar={'leher1': (.05, 0, 0)}, extra=jl)
ns = h.tunduk((.110, .362), .040, .50, bagi=[.55, .45], dasar={'dada': (.10, 0, 0), 'T:pinggul': (0, -.004, 0)})
def makan(t, u, R, T):
    b = float(ss((t - 1.0) / .3) * ss((5.2 - t) / .3)); k = b * float(np.clip(.5 - .62 * np.cos(TAU * 1.25 * (t - 1.)), 0, 1)); R['rahang'] = R['rahang'] @ rotx(.62 * h.buka_mulut * min(1., k * 1.6)); simpan_lidah(R, T, k, .05 * k, t); R['kepala'] = R['kepala'] @ rotx(.020 * b * np.sin(TAU * 1.25 * t))
h.klip_kunci('Makan', 6.4, [(0, {}), (1., ns), (2.4, {**ns, 'kepala': tuple(np.array(ns['kepala']) + (0, .08, .04)), 'leher2': tuple(np.array(ns['leher2']) + (0, .06, 0))}), (3.8, {**ns, 'kepala': tuple(np.array(ns['kepala']) + (0, -.08, -.04)), 'leher2': tuple(np.array(ns['leher2']) + (0, -.06, 0))}), (5.2, ns), (6.4, {})], extra=makan)
for i, (n, d, f, l) in enumerate(h.klip): h.klip[i] = (n, d, (lambda t, f=f: sarang_(f(t), float(ss(t / .45) * ss((6.4 - t) / .45)))) if n == 'Makan' else (lambda t, f=f: sarang_(f(t), 0.)), l)
# ---- menggulung menjadi bola: rebah ke sisi, kepala masuk ke perut, kaki terlipat, ekor membungkus muka
GL = dict(punggung=.72, dada=.60, leher1=.62, leher2=.68, kepala=.55, ekor1=.78, ekor2=.98, ekor3=.86, ekor4=.72, ekor5=.58, ekor6=.45)
LIPAT = {'d': (.35, -1.75, 1.55, .5), 'b': (-1.05, 1.75, -.95, .3)}
contoh = np.vstack([h.jala[i].V[::7] for i in range(len(h.jala)) if h.jala[i].W is not None and h.jala[i].bahan is bs] + [jk.V[::5]]); cJ = np.vstack([j.J[::7] for j in h.jala if j.W is not None and j.bahan is bs] + [jk.J[::5]]); cW = np.vstack([j.W[::7] for j in h.jala if j.W is not None and j.bahan is bs] + [jk.W[::5]]); nm_ = h.r.nama
def dasar_bawah(W): X = np.stack([W[n] @ np.block([[np.eye(3), -h.r.pos[n][:, None]], [np.zeros((1, 3)), np.ones((1, 1))]]) for n in nm_]); P = np.einsum('nkij,nj->nki', X[cJ][:, :, :3], np.column_stack([contoh, np.ones(len(contoh))])); return float((P * cW[..., None]).sum(1)[:, 1].min())
def gulung_pose(g, e, kk, goy=0., rebah=0.):
    """g = lengkung badan dan kepala, e = lengkung tiap ruas ekor (pangkal ke ujung), kk = kaki terlipat (0..1)."""
    R, T = {}, {'pinggul': np.zeros(3)}; R['pinggul'] = rotz(-rebah) @ rotx(-.45 * g + goy)
    for n in ('punggung', 'dada', 'leher1', 'leher2', 'kepala'): R[n] = rotx(GL[n] * g)
    for n, a in zip(h.ne, e): R[n] = rotx(-GL[n] * a)
    R['rahang'] = h.mulut(0)['rahang']; simpan_lidah(R, T); R1 = h.pose_kaki(dict(R), T, {k: (0., 0., 0., 0.) for k in h.kk}) if kk < .999 else dict(R)
    for kd, K_ in h.kk.items():
        for n, a in zip(K_.tl, LIPAT[kd[0]]): R[n] = slerp(R1[n], rotx(a), kk) if kk < .999 else rotx(a)
    return R, T
D4 = 8.; mul = lambda t, a, b: (lambda x: float(x * x * x * (x * (6 * x - 15) + 10)))(np.clip((t - a) / (b - a), 0, 1))
sx = lambda R: float(np.arctan2(R[2, 1], R[1, 1]))
def menggulung(t):
    rb = np.radians(74) * mul(t, .5, 2.0) * (1 - mul(t, 5.9, 7.4)); g = mul(t, .5, 2.7) * (1 - mul(t, 5.2, 7.2)); kk = mul(t, .5, 1.8) * (1 - mul(t, 6.1, 7.4)); w = jendela(t, 3.2, 5.0, .4)
    e = [mul(t, .9 + .14 * (5 - i), 2.3 + .14 * (5 - i)) * (1 - mul(t, 5.0 + .12 * i, 6.4 + .12 * i)) for i in range(6)]                             # ujung ekor menggulung lebih dulu, terbuka paling akhir
    R, T = gulung_pose(g, e, kk, .06 * w * np.sin(TAU * .95 * (t - 3.2)), rb); kd_ = h.kedip(float(ss(g * 2))) if g > .01 else h.kedipan(t, D4, [.25, 7.7])
    if kk < .999:
        R2, _ = gulung_pose(g, e, 0., 0., rb); T0 = {'pinggul': np.zeros(3), 'lidah1': T['lidah1']}; RK_ = h.pose_kaki(dict(R2), T0, {k: (0., 0., 0., 0.) for k in h.kk})
        for kd, K_ in h.kk.items():
            for i, (n, a) in enumerate(zip(K_.tl, LIPAT[kd[0]])): R[n] = slerp(RK_[n], rotx(a), kk) if i == 0 else rotx(sx(RK_[n]) * (1 - kk) + a * kk)
    R = gab(R, kd_); T['pinggul'] = np.array([0, -dasar_bawah(h.fk(R, T)) * float(ss(kk / .25)), 0]); return sarang_(h.fk(R, T), 0.)
h.tambah_klip('Menggulung', D4, menggulung); h.simpan('trenggiling', 'Trenggiling')
