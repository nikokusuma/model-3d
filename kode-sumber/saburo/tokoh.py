# Saburo (三郎) - pendekar pengelana berhaori tambal: rambut pirang pasir bergelombang dengan poni belah tengah dan ekor rendah bertali biru, mata ungu kelabu yang tenang, syal biru bermotif, haori tambalan hijau-jingga bermotif ombak dengan lambang gunung kecil, seragam gelap berkancing emas, sabuk putih berkantong, celana gembung, pembalut kaki bermotif bertali silang, tabi dan sandal, katana berlilit merah tua dengan pelindung bintang. Baju dari gambar turnaround (depan, samping, belakang); wajah dan rambut rancangan sendiri.
from baju_tempur import *; import tokoh_ukuran as TU; from lemari import pola
NAMA = "Saburo"; VERSI = "1.0"
UKURAN = dict(tinggi=1.63, kepala=.930, kaki=1.08, badan=1.02, lengan=1.06, bahu=1.03, pinggul=1.00)
EFEK = dict(utama="#e8743a", terang="#fff0c8", kedua="#4f9a63", percik="#ffcf7a", inti="#ffffff")
KULIT = "#eec9a6"; rad = math.radians; KN_, KR_ = "kanan", "kiri"; g_ = garis_tipis

# ================================================================= rambut: belah tengah, bergelombang sampai tulang pipi, ekor rendah di tengkuk
BLH = 7                                                                    # azimut belahan
def rambut_saburo():
    rambut_dasar((30, 24, 4, -12, -36, -46)); g = np.random.default_rng(44); j = lambda k=1.0: g.uniform(-1, 1) * k
    tengkuk(1.232, 11, .98, .008, 23, 96, 264); T0 = A(0, 1.224, -.134); TK.IKAT = T0
    for s, az in ((1, 150), (1, 168), (-1, 168), (-1, 150)): rambut("rambut_blk", [bl(s * az, 30, .0120), bl(s * az, 4, .0190), bl(180 - s * (180 - az) * .6, -12, .0200), T0 + A(s * .010, .010, .002), T0], [.016, .0250, .0210, .0120, .0060], [.008, .012, .012, .009, .005], 16, bobot_=kep)
    for i, az in enumerate(np.linspace(90, 270, 11)): duri(az + j(4), 30, -4 + j(6), (.048 if abs(az - 180) > 30 else .034) + j(.008), -.44, .90, .30 * j(), 0, .000, .46)
    for i, az in enumerate(np.linspace(78, 282, 11)): duri(az + j(4), 50, 15 + j(7), .054 + j(.010), -.26, 1.00, .32 * j(), 0, .005, .50)
    for i, az in enumerate(np.linspace(64, 296, 10)): duri(az + j(5), 70, 36 + j(7), .058 + j(.010), -.06, 1.04, .32 * j(), 0, .010, .52)
    for i, az in enumerate((72, 112, 150, 190, 228, 268, 300)): duri(az + j(6), 88, 59 + j(6), .056 + j(.010), .14, .98, .28 * j(), 0, .014, .50)
    # tirai poni terbelah: melengkung ke luar, ujung terangkat, kening terlihat
    z = lambda x, y, o=.010: z_poni(x, y) + o
    def helai_(P_, w, up=0.0, n=24): rambut("poni", [bl(BLH, 86, .012 + up)] + P_, [.006] + w, [.004] + [min(.0125, max(.0005, q * .54)) for q in w[:-1]] + [.0005], n, bobot_=kep)
    for s in (-1, 1):
        a = lambda d: BLH + s * d
        helai_([bl(a(46), 74, .0180), bl(a(62), 54, .0240), bl(s * 72, 32, .0255), (s * .1230, 1.338, .020), (s * .1270, 1.292, .022), (s * .1390, 1.262, .016)], [.0160, .0235, .0250, .0220, .0140, .0005], .002)
        helai_([bl(a(28), 74, .0185), bl(a(42), 55, .0245), bl(s * 55, 34, .0265), (s * .1160, 1.340, .0480), (s * .1200, 1.296, .0480), (s * .1330, 1.264, .0440)], [.0160, .0230, .0240, .0205, .0135, .0005], .005)
        helai_([bl(a(21), 76, .0165), bl(a(33), 57, .0220), bl(s * 44, 42, .0240), (s * .1010, 1.366, .0660), (s * .1160, 1.322, .0560), (s * .1230, 1.290, .0500)], [.0170, .0250, .0250, .0210, .0140, .0005], .000)
        helai_([bl(a(36), 76, .0165), bl(a(50), 56, .0215), bl(s * 62, 38, .0235), (s * .1170, 1.352, .0330), (s * .1230, 1.306, .0330)], [.0170, .0250, .0250, .0200, .0005], .000)
        helai_([bl(a(15), 74, .0190), bl(a(25), 56, .0250), (s * .0640, 1.404, z(.064, 1.404, .0200)), (s * .0920, 1.362, z(.092, 1.362, .0170)), (s * .1130, 1.326, .0640), (s * .1290, 1.306, .0560)], [.0155, .0220, .0220, .0185, .0115, .0005], .003)
        helai_([bl(a(6), 74, .0190), bl(a(11), 57, .0245), (s * .0330, 1.408, z(.033, 1.408, .0200)), (s * .0560, 1.376, z(.056, 1.376, .0160)), (s * .0800, 1.350, z(.080, 1.350, .0150)), (s * .0990, 1.340, z(.099, 1.340, .0150))], [.0140, .0195, .0185, .0150, .0095, .0005], .006)
    helai_([bl(BLH - 4, 66, .0210), bl(BLH - 8, 50, .0235), (-.0060, 1.388, z(-.006, 1.388, .0140)), (-.0120, 1.352, z(-.012, 1.352, .0100)), (-.0040, 1.326, z(-.004, 1.326, .0085))], [.0075, .0095, .0090, .0060, .0005], .007)
    for s in (-1, 1): rambut("rambut_smp", [bl(s * 72, 26, .006), bl(s * 80, 8, .0085), (s * .1160, 1.322, .014), (s * .1120, 1.274, .022), (s * .1050, 1.2340, .032)], [.008, .0135, .0130, .0095, .0005], [.003, .006, .006, .004, .0005], 15, bobot_=kep)
    # ekor rendah
    P_ = kurva([T0 + A(0, .004, .004), T0 + A(0, -.022, -.034), T0 + A(.004, -.066, -.056), T0 + A(.010, -.118, -.062), T0 + A(.018, -.166, -.050)], 30); w = tulang_rantai("ekor", P_, [2, 14, 29], "kepala", kaku=(40, 30), redam=3.8, berat=.6, maks=(40, 46), batas=("badan", -.012, -1)); u = np.linspace(0, 1, 30); lb = np.interp(u, [0, .10, .34, .62, .86, 1], [.010, .020, .0265, .0230, .0125, .0006])
    for k, (dx, dz, f, e) in enumerate(((0, 0, 1.0, 0), (-.016, .006, .74, -.020), (.016, .006, .74, .022), (0, -.014, .80, .006), (.006, .012, .62, -.010))): Q = P_ + np.stack([dx * np.sin(u * 2.6) + e * u ** 2, -.006 * (k % 3) * u, dz * np.sin(u * 2.4)], 1); rambut("ekor", [tuple(q) for q in Q[::4]] + [tuple(Q[-1])], list(np.interp(np.linspace(0, 1, len(Q[::4]) + 1), u, lb * f)), list(np.interp(np.linspace(0, 1, len(Q[::4]) + 1), u, lb * f * .62)), 24, bobot_=w, acuan=lambda p: A(0, .25, -1))
def hiasan_kepala():
    """tali biru di ekor rambut dengan dua ujung berjuntai, jepit daun maple kecil di sisi kanan, tindik bulat kecil"""
    T0 = TK.IKAT; c = T0 + A(0, -.008, -.014); ax = nrm(A(0, -.55, -.84)); R = arah(ax); J = [(lambda V: V)(pipa([c + ax * s + R @ A(cos(a) * .0160, 0, sin(a) * .0135) for a in np.linspace(0, TAU, 20, endpoint=False)], .0042, m=7, acuan=lambda _: ax, tutup=True)) for s in (-.006, .002, .010)]; jaring("tali_rambut", gabung(*J), "kepala", "tali_biru", garis=.0009)
    for k, (dx, l) in enumerate(((-.014, .085), (.016, .070))): strip_kain(f"juntai_rambut_{k}", [c + A(dx * .4, .004, -.014), c + A(dx, -.018, -.030), c + A(dx * 1.5, -l * .6, -.040), c + A(dx * 1.8, -l, -.038)], [.0030, .0050, .0056, .0060], .0024, A(0, .2, -1), "kepala", "tali_biru", (f"juntai_rambut_{k}", (2, 12), (26,)), "lekuk", 16, 5, garis=.0008, batas=("badan", -.010, -1))
    p = bl(-58, 30, .0430); o = nrm(luar(p)); up = nrm(A(0, 1, 0) - o * o[1]); s = np.cross(up, o); U = nrm(up * .86 + s * .5); S_ = np.cross(U, o)
    D = [helai([p, p + (U * cos(rad(a)) + S_ * sin(rad(a))) * l * .55 + o * .0025, p + (U * cos(rad(a)) + S_ * sin(rad(a))) * l], [.0030, .0068 * k, .0005], [.0020, .0024, .0005], lambda _: o, 9, 6, .8) for a, l, k in ((0, .034, 1.0), (52, .030, .92), (-52, .030, .92), (106, .022, .75), (-106, .022, .75))]; jaring("daun_maple", gabung(*D, pipa([p, p - U * .018 + o * .002], .0013, 4, 5)), "kepala", "maple", garis=.0008)
    for s_ in (-1, 1): jaring("anting", elip_jaring(A(s_ * .1075, 1.2780, -.0060), (.0042, .0042, .0042), None, 7, 10), "kepala", "emas", garis=.0006)

# ================================================================= seragam, sabuk putih, syal
FB = dada_(False, .0095).atau(kerucut([(1.06, .125, .108, .006), (.97, .124, .1065, .007), (.90, .121, .1045, .008), (.84, .124, .108, .007), (.79, .131, .115, .004), (.74, .137, .121, .002)]), .02)
def seragam():
    atasan("seragam", perempuan=False, longgar=.0095, lengan=.345, r0=.0520, r1=.0385, leher="tegak", y_bawah=.765); TK.B[-1]["rapat"] = 1.5
    for y in (1.040, .950, .872): z = permukaan_z(FB, 0, y); jaring("kancing", putar_jaring([(0, -.003), (.0105, -.003), (.0110, .0012), (.0084, .0042), (.0040, .0050), (0, .0050)], A(0, y, z + .0030), 18, arah(nrm(A(0, .05, 1)))), lambda V: w_batang(V, .815, .955), "emas", 45, garis=.0010)
    p = A(.060, 1.072, permukaan_z(FB, .060, 1.072) + .0025); balok(p, tegak_(nrm(A(.35, .10, 1))), (.0165, .0090, .0022), BADAN, "papan_nama", .0015, "papan_nama", 160, garis=.0010)
def syal_():
    """syal lebar bermotif: dua lilitan longgar, lipatan depan jatuh membentuk V"""
    W = lambda V: campur(BADAN(V), satu(len(V), "kepala"), .22 * sst(V[:, 1], 1.13, 1.21)); J = []; a = np.linspace(0, TAU, 60, endpoint=False); ft = np.cos(a)
    for q, (y0, rx_, rz_, r, dp, zf) in enumerate(((1.196, .0680, .0660, .0270, .020, .004), (1.168, .0850, .0800, .0310, .042, .014), (1.142, .0980, .0900, .0270, .066, .024))): P_ = np.stack([np.sin(a) * rx_, y0 - dp * np.maximum(0, ft) ** 2.2 + .006 * np.sin(2 * a + 1.3 * q), -.012 + ft * rz_ + zf * np.maximum(0, ft)], 1); V, T, U = pipa(P_, r * (1 + .08 * np.sin(5 * a + q) + .05 * np.sin(9 * a + 2 * q)), m=12, acuan=lambda p: nrm(A(p[0], .05, p[2] + .012)), tutup=True, pipih=.60); jaring("syal", (V, T, U), W, "syal", garis=.0016, rapat=2.0, lapis=q)
FSB = None
def sabuk_():
    """sabuk putih bergesper di depan (di bawah haori), di belakang melingkari haori dengan dua kantong dan tali menyilang"""
    W = lambda V: w_batang(V, .815, .955); Y = lambda t: .806 - .003 * cos(t); lilit("sabuk", FB, Y, .0500, .0016, .0064, "putih_kulit", W, 46, dari=(-1.50, 1.50), rapat=1.7); p, o = titik_lilit(FB, 0, .806, .0115); R = tegak_(o); jaring("gesper", gesper_(p, R, .0270, .0240, .0042), W, "besi_putih", 50, garis=.0012); balok(p - A(.011, 0, 0) + o * .001, R, (.0150, .0026, .0022), W, "besi_putih", .001, "gesper", 140)
    for t in (-.44, -.62, .50): p, o = titik_lilit(FB, t, .806, .0090); balok(p, tegak_(o), (.0060, .0280, .0034), W, "putih_tua", .002, "simpai", 220)
    PI = math.pi
    lilit("sabuk_blk", hbs, lambda t: .806, .0460, lambda t: -.016 + .018 * float(sst(abs(PI - t), 1.72, 1.50)), .0064, "putih_kulit", W, 60, dari=(PI - 1.72, PI + 1.72), rapat=1.7)
    for t, dy, h, rr in ((PI - .30, -.010, .0420, 4), (PI - .50, .004, .0300, -3), (PI - .16, -.050, .0480, 0)): p, o = titik_lilit(hbs, t, .806 + dy, .0095); balok(p, tegak_(o) @ rz(rr), (.0100, h, .0032), W, "putih_kulit", .002, "simpai", 260, rapat=1.3)
    a, oa = titik_lilit(hbs, PI - .34, .786, .0140); b, ob = titik_lilit(hbs, PI + .44, .822, .0140); m, om = titik_lilit(hbs, PI + .05, .806, .0150); jaring("tali_silang", helai([a, m, b], [.0120] * 3, [.0034] * 3, lambda p: nrm(A(p[0] * .6, 0, -1)), 20, 8, .1), W, "putih_kulit", 60, garis=.0013)
    for t, y, uk in ((PI - .66, .758, (.0320, .0360, .0150)), (PI + .74, .792, (.0420, .0440, .0180))): p, o = titik_lilit(hbs, t, y, .0070); kantong_kulit(p, nrm(o + A(0, .04, 0)), uk, W, "putih_kulit", "putih_tutup", "besi_putih")

# ================================================================= haori tambalan berlengan lebar
def _bulat(m, r, p): return kapsul(m, p, r, r)
HAO = [(1.175, .054, .064, -.018), (1.14, .102, .090, -.016), (1.10, .132, .108, -.010), (1.04, .144, .124, -.007), (.97, .150, .130, -.006), (.90, .155, .137, -.006), (.855, .158, .141, -.006), (.806, .152, .133, -.005), (.765, .164, .147, -.005), (.70, .190, .172, -.006), (.60, .222, .204, -.008), (.45, .262, .244, -.012), (.34, .292, .272, -.015)]
_s0 = TU.MULUT + TU.T_SARUNG * .10; hb = kerucut(HAO).atau(kapsul((-.108, 1.100, -.006), (.108, 1.100, -.006), .064), .05).atau(kapsul(_s0, TU.MULUT + TU.T_SARUNG * .66, .030, .040), .055)
LGN = [(.050, 1.168), (.118, 1.167), (.165, 1.146), (.266, 1.030), (.402, .872), (.402, .872), (.262, .716), (.262, .716), (.226, .790), (.206, .860), (.190, .915), (.160, .962), (.100, .988), (.050, 1.03)]
def lempeng_l(sd, poli):
    g = poli2(halus2(poli, 2)); c0 = A(.118, 1.112); q_ = np.array(poli)
    def f(P): x, y, z = sd * P[..., 0], P[..., 1], P[..., 2] + .002; s = (x - c0[0]) * ARAH["kiri"][0] + (y - c0[1]) * ARAH["kiri"][1]; t = .060 + .012 * sst(s, .12, .34); rr = .034; q = g(x, y) + rr; u = np.abs(z) - (t - rr) + .0040 * np.sin(60 * s + 14 * (x - y)) * sst(s, .10, .22); return np.minimum(np.maximum(q, u), 0) + np.hypot(np.maximum(q, 0), np.maximum(u, 0)) - rr
    a, b = q_.min(0), q_.max(0); return Bentuk(f, (a[0] if sd > 0 else -b[0], a[1], -.088), (b[0] if sd > 0 else -a[0], b[1], .088))
_L = {sd: lempeng_l(sd, LGN) for sd in (-1, 1)}
def lengan_h(sd): return _L[sd]
def lipatan(P): x, y, z = P[..., 0], P[..., 1], P[..., 2]; th = np.arctan2(x, z + .01); u = sst(-y, -.78, -.50); return u * (.0070 * np.sin(6 * th + .6) + .003 * np.sin(11 * th + 2.0)) * (np.abs(x) < .32)
hs = hb.atau(_L[1], .012).atau(_L[-1], .012); hsol = Bentuk(lambda P: hs(P) - lipatan(P), hs.lo - .01, hs.hi + .01)
hbs = Bentuk(lambda P: hb(P) - lipatan(P), hb.lo - .01, hb.hi + .01)
def xk(y): return np.interp(y, [.45, .60, .76, .806, .90, .97, 1.05, 1.12, 1.17], [.150, .134, .112, .104, .092, .082, .072, .068, .064])
def d_buka(P): return mx(np.abs(P[..., 0]) - xk(P[..., 1]), -P[..., 2])
def bukaan(P): x, y, z = P[..., 0], P[..., 1], P[..., 2]; return smin(d_buka(P), mx(np.hypot(x / 1.12, z + .012) - .070, 1.09 - y), .02)
def hem_haori(P): x, z = P[..., 0], P[..., 2]; return .462 + .006 * np.cos(6 * np.arctan2(x, z)) + .010 * sst(z, .0, .12)
WB_ = lambda y: np.interp(y, [.45, .580, .598, .606], [.030, .0165, .0080, -.004])
def belah_blk(P): return mx(np.abs(P[..., 0]) - WB_(P[..., 1]), P[..., 2], P[..., 1] - .606)
UJ_ = {}
def mulut_lengan(sd):
    a, b = A(.402, .872), A(.262, .716); c = (a + b) / 2; u = (a - b) / np.linalg.norm(a - b); m = A(-u[1], u[0]); m = m if m @ ARAH["kiri"][:2] > 0 else -m; UJ_[sd] = (c, u, m)
    def f(P): x, y = sd * P[..., 0] - c[0], P[..., 1] - c[1]; q = x * m[0] + y * m[1]; return mx(-(q + .004), _L[sd](P) - .030)
    return f
ml = {sd: mulut_lengan(sd) for sd in (-1, 1)}; 
def WH(V):
    """bobot haori: lengan lebar berkantong, tetapi panel dada di dekat bukaan tetap ikut badan saat lengan maju"""
    W = w_jubah(V, lengan_h, hb, kantong=True, ketiak=.090); x, y, z = V.T; k = sst(z, .015, .060) * (1 - sst(np.abs(x), .098, .142)) * (1 - sst(y, 1.11, 1.165)); return campur(W, lebarkan(w_jubah(V)), k)
def haori():
    a, d = kain_tipis("haori", hsol, [bukaan, lambda P: P[..., 1] - hem_haori(P), belah_blk, ml[1], ml[-1]], WH, "haori", "haori_dalam", rapat=2.3); buang_ketiak(d); sembunyikan(hsol, d_buka, ("seragam", "atasan"), y_min=.84)
    C0 = lambda x, y: (lambda C, d: C + d * (cari_luar(hbs, C, d) + .0012))(A(x, y, 0), A(0, 0, -1)); ys = np.linspace(.474, .602, 22); Q = [C0(-float(WB_(y)), y) for y in ys] + [C0(0, .606)] + [C0(float(WB_(y)), y) for y in ys[::-1]]
    jaring("tepi_belahan", pipa(np.array(Q), .0026, 70, 6, halus=False), WH, "tepi_belahan", garis=.0007); cat_polos(tepi_belahan="#3f3430")
    for sd in (-1, 1):                                                      # pita tepi depan dari leher sampai ujung bawah
        def pt(u, v, sd=sd): y = 1.128 - (1.128 - .470) * v; x = xk(y) + .0125 + u * .0135; z = permukaan_z(hsol, sd * x, y); return A(sd * x, y, z + .0024 + .0008 * (1 - u * u)), nrm(A(sd * .35, .05, 1))
        papan("pita_haori", pt, 7, 49, .0060, WH, "pita_haori", 60, uk=(.0135, .66), garis=.0016, rapat=1.9)

# ================================================================= katana: gagang berlilit merah tua, pelindung bintang emas
def katana():
    T = TU.TSU; B_ = TU.BIL; zc = TU.lengkung_z; bil = bilah_([(.008, -.0160, .0160, .0034), (B_ * .5, -.0155, .0155, .0032), (B_ * .90, -.0135, .0135, .0028), (B_ * .965, -.0105, .0072, .0020), (B_, -.0088, -.0078, .0005)], T, zc); E_ = lambda pr, seg=16: (lambda J: (J[0] * A(.86, 1, 1.12), J[1], J[2]))(putar_jaring(pr, (0, 0, 0), seg))
    gag = E_([(0, -.136), (.0136, -.135), (.0132, -.08), (.0122, -.02), (.0130, .04), (.0142, .080), (0, .081)]); em = [E_([(0, -.162), (.0105, -.161), (.0152, -.154), (.0162, -.134), (.0144, -.130), (0, -.129)], 14), E_([(.0100, .072), (.0168, .073), (.0168, .084), (.0100, .085)], 14), E_([(.006, T + .004), (.0138, T + .004), (.0128, T + .018), (.004, T + .019)], 10)]
    n = 48; a = np.linspace(0, TAU, n, endpoint=False); k = np.abs(((a / TAU * 6) % 1) - .5) * 2; r = .0270 + .0205 * k ** 1.15
    def cinc(s, h): return np.stack([np.sin(a) * r * s * .96, np.full(n, h), np.cos(a) * r * s], 1)
    q = np.concatenate([cinc(.30, T - .0040), cinc(.62, T - .0062), cinc(.90, T - .0040), cinc(1.0, T - .0012), cinc(1.0, T + .0012), cinc(.90, T + .0040), cinc(.62, T + .0062), cinc(.30, T + .0040)]); T_ = kisi(8, n, True); pel = (q, pal(q - q.mean(0), T_), np.zeros((len(q), 2))); tb = gabung(*[helai([A(0, T + s * .0058, 0) + A(sin(t), 0, cos(t)) * .014, A(0, T + s * .0066, 0) + A(sin(t), 0, cos(t)) * .030, A(0, T + s * .0036, 0) + A(sin(t), 0, cos(t)) * .0455], [.0016, .0022, .0006], [.0014, .0018, .0006], lambda _, s=s: A(0, s, 0), 6, 5, 1.0) for s in (-1, 1) for t in np.arange(6) * TAU / 6])
    y = np.linspace(T + .006, T + .720, 18); rr = np.interp(y, [y[0], y[-1] - .02, y[-1]], [.0210, .0196, .0160]); S_ = lambda a, b, k=1.0, n=10: (lambda J: (J[0] * A(.80, 1, 1), J[1], J[2]))(pipa(np.stack([0 * (q := np.linspace(a, b, n)), q, zc(q)], 1), np.interp(q, y, rr) * k, n, 14, acuan=lambda p: Z_, halus=False))
    pasang_pedang(TU, [("bilah", bil, "bilah", 25, False), ("gagang", gag, "gagang", 180, True), ("emas", gabung(*em), "emas_tua", 45, True), ("pelindung_bintang", pel, "emas", 40, True), ("garis_bintang", tb, "emas_tua", 60, True)], [("sarung_pedang", S_(y[0], y[-1] - .050, 1, 26), "sarung_hitam"), ("emas_tua", gabung(S_(y[0] - .001, y[0] + .014, 1.12, 4), S_(y[0] + .052, y[0] + .060, 1.10, 4), S_(y[-1] - .060, y[-1] + .003, 1.12, 6)), "emas_tua")])

# ================================================================= celana gembung, pembalut kaki bertali silang, tabi dan sandal
CL = bentuk_celana([(.002, .73, 0, .0790), (.014, .60, .003, .0830), (.024, .48, .005, .0880), (.026, .385, .006, .0870), (.020, .330, .004, .0760), (.006, .286, -.002, .0560)], gabung_=.005, kerut=((.330, .030, .0060, 110), (.420, .045, .0030, 80), (.640, .05, .0024, 60)))
def bawahan():
    pasang_celana(CL, .276, "celana", geser=.006, lubang=(.052, .046), rapat=1.5); telapak("tabi"); sandal("sandal", "tali_sandal")
    for n, sd in SISI:
        X = titik_kaki(sd); w = lambda V, sd=sd: w_kaki(V, sd); c = (sd * LP, -.006); f = kapsul(X(0, .34, -.002), X(.002, .26, -.009), .0500, .0510).atau(kapsul(X(.002, .26, -.009), X(0, .10, -.004), .0510, .0400), .02); padat("pembalut", f.dan(medan(lambda P: mx(P[..., 1] - .318, .100 - P[..., 1]), (-1, .09, -1), (1, .33, 1))), .0042, 1900, w, "pembalut", rapat=1.9)
        # dua tali cokelat menyilang empat kali, simpul pita di sisi dalam
        for s in (-1, 1): a = np.linspace(0, 1, 84); th = s * (a * TAU * 2.0) + sd * 1.2; P_ = np.array([titik_lilit(f, t, .262 - .118 * q, .0026 + (.0016 if s > 0 else 0), c)[0] for t, q in zip(th, a)]); jaring("tali_kaki", pipa(P_, .0034, 84, 6, halus=False, acuan=lambda p, sd=sd: nrm(A(p[0] - sd * LP, 0, p[2] + .006)), pipih=.8), w, "tali_cokelat", garis=.0009)
        for y0 in (.262, .144):
            jaring("tali_kaki", pipa(np.array([titik_lilit(f, t, y0, .0030, c)[0] for t in np.linspace(0, TAU, 32, endpoint=False)]), .0036, m=6, acuan=lambda p, sd=sd: nrm(A(p[0] - sd * LP, 0, p[2] + .006)), tutup=True, pipih=.8), w, "tali_cokelat", garis=.0009); p, o = titik_lilit(f, sd * 1.25, y0, .0070, c); s = nrm(np.cross(A(0, 1, 0), o)); J = [elip_jaring(p, (.0060, .0060, .0050), bingkai(o), 6, 9)]
            for k in (-1, 1): J += [helai([p, p + s * k * .016 + A(0, .010, 0) + o * .006, p + s * k * .030 + A(0, .003, 0) + o * .005], [.0030, .0075, .0060], [.0022, .0026, .0020], lambda _, o=o: o, 7, 6, .8), helai([p, p + s * k * .010 + A(0, -.018, 0) + o * .005, p + s * k * .014 + A(0, -.036, 0) + o * .004], [.0026, .0046, .0050], [.0020, .0022, .0018], lambda _, o=o: o, 7, 6, .8)]
            jaring("pita_kaki", gabung(*J), w, "tali_cokelat", garis=.0009)
def balut_tangan():
    for n in (KN_, KR_): tabung_lengan(n, [(.300, .0300), (.303, .0372), (.330, .0366), (.350, .0350), (.372, .0330), (.394, .0318), (.398, .0270)], "balut_lengan", "balut_lengan", .0014, 30, rapat=1.8)

# ================================================================= warna
HJ, JG, KT, TT = rgb("#4f6955"), rgb("#95523f"), rgb("#4a403c"), rgb("#1a1614"); GO, GH = rgb("#c2916c"), rgb("#9aaa88")
def seigaiha(u, v, T=.088):
    """garis ombak bersusun: 0-1 kepekatan garis"""
    u, v = np.asarray(u, float), np.asarray(v, float); R = T / 2; h = T / 4; k0 = np.ceil((v - R) / h); k = np.zeros(len(u)); ok = np.zeros(len(u), bool)
    for q in range(5): kk = k0 + q; cx = (kk % 2) * .5 * T; du = (u - cx + T / 2) % T - T / 2; dv = v - kk * h; r = np.hypot(du, dv); m = (~ok) & (r < R) & (dv > -R); t = np.maximum.reduce([np.clip(1.3 - np.abs(r - R * a) / (T * .0145), 0, 1) for a in (.97, .76, .55, .34)]); k = np.where(m, t, k); ok |= m
    return k
def warna():
    lukis.acak(367); g = g_
    def tanda(K): K.garis([(.0530, 1.2885), (.0536, 1.2880)], [.0016, .0016], "#5a4038", .95)
    wajah(kulit=KULIT, iris="#77708f", iris_bawah="#c9c0dc", mata="lebar", bentuk=(.0846, 2.62, .79, 1.1975), pola="kelopak", sorot="lonjong", alis="#6f573c", alis_gaya="lurus", alis_tebal=1.55, alis_miring=.02, hidung="mancung", mulut="senyum", rona_pipi=.12, garis_mata="#3a2b28", tinggi_mata=.84, lebar_mata=.98, miring=.06, tanda=tanda)
    warna_rambut("#9a8464", ujung="#7a6148", y_ujung=1.27, lembut=.10, kilau="#cdbb98", y_bawah=1.10, sorot="#b49b74", serat=.42)
    cat_polos(emas="#a88e50", emas_tua="#83693a", papan_nama="#dfe0de", besi_putih="#b9babb", putih_tua="#c2bfb6", haori_dalam="#7b4030", tali_biru="#4a6a8c", maple="#b0553c", tali_cokelat="#4f4037", sandal="#7c6650", tali_sandal="#57463b", kulit_lengan_dalam=KULIT); bahan("kilap", "emas", "emas_tua", "bilah", "besi_putih"); bahan("licin", "sarung_hitam")
    KW = pola("kawung", "#a79b82", "#7d8796", jarak=.027, a=.70); SG = pola("truntum", "#a79b82", "#b5a98e", jarak=.030, a=.75); SR, SR2 = rgb("#3b424c"), rgb("#4c545f")
    def seragam_c(P, N, b):
        x, y, z = P.T; f = np.sin(6 * np.abs(np.arctan2(x, z)) + 20 * y + 1.4 * np.sin(22 * y)); c = lipat_kain(np.tile(SR, (len(P), 1)), f, .78, 1.18, .6); dp = z > 0; c = lerp(c, TT, .8 * dp * g(x - .0005, .0012)); k = np.exp(-(((np.abs(x) - .055) / .020) ** 2 + ((y - .92 - .8 * (np.abs(x) - .055)) / .014) ** 2)); c = lerp(c, SR2, .6 * k * dp)
        for n, s, a, j, il in ruas_lengan(P): fa = np.sin(a * 3 + s * 44 + 1.4 * np.sin(s * 60)); c = np.where((il & (s > .01))[:, None], lipat_kain(np.tile(SR, (len(P), 1)), fa, .76, 1.18), c)
        return c
    def syal_c(P, N, b):
        x, y, z = P.T; a = np.arctan2(x, z + .012); q = b.get("lapis", 0); u = a * (.085 + .010 * q); v = y + (.030 + .020 * q) * np.maximum(0, np.cos(a)) ** 2; f = np.sin(7 * a + 50 * y + 2 * q); c = lipat_kain(np.tile(rgb("#46597a"), (len(P), 1)), f, .80, 1.12, .6); bl_ = np.floor(u / .046 + 40).astype(int) % 2; c = np.where((bl_ == 0)[:, None], c * .86, c); c1, a1 = KW(u, v); c2, a2 = SG(u, v); c = lerp(c, np.where((bl_ == 0)[:, None], c1, c2), .85 * np.where(bl_ == 0, a1, a2)); return c * (1 - .04 * (np.sin((x + y) * 900) > .3))[:, None]
    def kain_h(P, N):
        x, y, z = P.T; ax = np.abs(x); n = len(P); sg = np.where(x < 0, -1, 1); dp = z > np.where(ax > .085, -.052, -.004); jingga = np.zeros(n, bool); ombak = np.ones(n, bool); u, v = np.arctan2(x, z + .006) * .165, y.copy()
        # badan depan: tambalan miring berselang
        t = y + .62 * (ax - .09) * np.where(x < 0, 1.0, -.35) + np.where(x < 0, 0, .020); ky = np.digitize(t, [.600, .800, .930, 1.060]); jingga = np.where(dp, (ky % 2) == 0, jingga)
        # badan belakang: lihat gambar; kiri tokoh = +x
        kr = x > 0; b1 = y > np.where(kr, 1.060 - .80 * ax, 1.095 - .80 * ax); atas_ = y > .806
        blk_j = np.where(atas_, np.where(kr, ~b1, b1), np.where(kr, y > .50 + .55 * ax + .06, y < .535 + .45 * ax)); jingga = np.where(dp, jingga, blk_j); ombak = np.where(dp, ombak, ~(~kr & atas_ & ~b1) & ~(~kr & ~atas_ & ~blk_j))
        # lengan
        L_ = {}
        for nn, sd in SISI:
            b0, d = SENDI[nn][0], ARAH[nn]; s = (P - b0) @ d; o = (P - b0) @ NORM[nn]; il = (_L[sd](P) < hb(P) - .004) & (sd * x > .10); q = s + .30 * o; dpn = z > -.036; jl = np.where(dpn, np.where(sd < 0, (q < .070) | (q > .185), (q < .060) | (q > .215 - .5 * o)), np.where(sd > 0, q < .150, q > .165)); jingga = np.where(il, jl, jingga); ombak = np.where(il, True, ombak); u = np.where(il, o + .9 * z + .5, u); v = np.where(il, -s + 2, v); L_[sd] = (il, s, o)
        return jingga, ombak, u, v, L_
    def haori_c(P, N, b):
        x, y, z = P.T; jg, ob, u, v, L_ = kain_h(P, N); c = np.where(jg[:, None], JG, HJ); wl = seigaiha(u, v) * ob; c = lerp(c, np.where(jg[:, None], GO, GH), .78 * wl); th = np.arctan2(x, z + .01); lp = np.sin(6 * th + .6) + .5 * np.sin(11 * th + 2); c = c * (1 + .11 * lp * sst(-y, -.78, -.50) * (np.abs(x) < .30))[:, None]
        # garis sambungan: beda warna terhadap titik tetangga kecil
        for e in (A(.0016, 0, 0), A(0, .0016, 0)): j2 = kain_h(P + e, N)[0]; c = lerp(c, TT, .70 * (j2 != jg))
        bk = z < -.03; il = L_[1][0] | L_[-1][0]; c = lerp(c, TT, .75 * g(np.where(bk & ~il, x, 9), .0011) * (y > .60))
        # lambang gunung kecil di punggung kanan
        X_, Y_ = -x - .088, y - .962; k1 = np.abs(X_) * .95 + Y_; gn = (k1 < .0130) & (k1 > .0130 - .0105 - .0055 * np.sin(X_ * 420)) & (np.abs(X_) < .0300) & (Y_ > -.022); c = np.where((gn & bk & ~il)[:, None], rgb("#aab79a"), c)
        for sd in (-1, 1):
            il, s, o = L_[sd]; cc, uu, m = UJ_[sd]; q = (sd * x - cc[0]) * m[0] + (y - cc[1]) * m[1]; c = np.where((il & (q > -.036))[:, None], KT * (1 + .08 * np.sin(o * 90))[:, None], c); c = lerp(c, TT, .8 * g(np.where(il, q + .036, 9), .0012)); fl = np.sin(60 * s + 30 * o); c = np.where(il[:, None], c * (1 + .07 * fl * sst(s, .05, .15))[:, None], c)
        return c
    def pita_c(P, N, b): u, v = b["uvp"].T; v = v % 2; c = np.tile(KT, (len(P), 1)) * (1.06 - .10 * v + .05 * np.sin(v * 40))[:, None]; return lerp(c, TT, .55 * g((1 - np.abs(u)) * .0135 - .0028, .0008))
    def dalam_c(P, N, b): f = np.sin(7 * np.arctan2(P[:, 0], P[:, 2])); return lipat_kain(np.tile(rgb("#7b4030"), (len(P), 1)), f, .78, 1.06)
    def celana_c(P, N, b):
        x, y, z = P.T; sd = np.sign(x); u = np.abs(x) - LP; a = np.arctan2(u, z); f = np.sin(5 * a + 13 * y + 1.3 * np.sin(18 * y)); c = lipat_kain(np.tile(rgb("#434a54"), (len(P), 1)), f, .68, 1.16, .7); c = lerp(c, rgb("#2b3038"), .40 * sst(y, .56, .80)); dp = z > 0
        for a0 in (-.62, .05, .70): c = lerp(c, TT, .65 * g((a - a0 - .4 * np.maximum(0, .74 - y)) * .075, .0011) * dp * (y > .60) * (y < .76))
        c = lerp(c, TT, .8 * g(x, .0011) * (y > .655)); c = lerp(c, TT, .55 * g(np.where(~dp, u - .012, 9), .0010) * (y < .72) * (y > .34)); return lerp(c, TT, .5 * np.clip(np.sin(a * 16) - .72, 0, 1) * 3 * np.exp(-((y - .305) / .020) ** 2))
    def pembalut_c(P, N, b):
        sd = np.sign(P[:, 0].mean()); a = np.arctan2(P[:, 0] - sd * LP, P[:, 2] + .006); y = P[:, 1]; u = a * .047; T = .034; p, q = (u / T) % 1 - .5, (y / .030) % 1 - .5; d = np.abs(p) + np.abs(q); c = np.tile(rgb("#a8705c"), (len(P), 1)); k = np.maximum.reduce([np.clip(1.3 - np.abs(d - r) / .050, 0, 1) for r in (.16, .30, .44)] + [np.clip(1.3 - np.abs(d - .60) / .050, 0, 1)]); c = lerp(c, rgb("#d9b496"), .75 * k)
        for y0, y1 in ((.282, .330), (.090, .122)): c = np.where(((y > y0) & (y < y1))[:, None], rgb("#7c3b36"), c)
        for y0 in (.282, .122, .242, .164): c = lerp(c, rgb("#5a2b28"), .7 * g(y - y0, .0012))
        return c * (1.02 - .10 * np.cos(a * 2))[:, None]
    def balut_c(P, N, b): n = "kanan" if P[:, 0].mean() < 0 else "kiri"; q = P - SENDI[n][0]; s = q @ ARAH[n]; a = np.arctan2(q[:, 2], q @ NORM[n]); f = ((s + .010 * np.sin(a + .6)) / .0155) % 1; c = np.tile(rgb("#5b4a3e"), (len(P), 1)) * (1.08 - .22 * f)[:, None]; return lerp(c, rgb("#2e241e"), .8 * g(np.minimum(f, 1 - f) * .0155, .0011))
    def tangan_c(P, N, b): n = "kanan" if P[:, 0].mean() < 0 else "kiri"; c = cat_tangan(KULIT, .44, "#57473c")(P, N, b); c = c[0] if isinstance(c, tuple) else c; q = (P - SENDI[n][2]); s = q @ ARAH[n]; f = ((s + .25 * q[:, 2]) / .0135) % 1; m = (np.abs(c - rgb("#57473c")).sum(1) < .12); return np.where(m[:, None], lerp(c, rgb("#2e241e"), .6 * g(np.minimum(f, 1 - f) * .0135, .0010)), c)
    def putih_c(w): 
        W1 = rgb(w)
        def f(P, N, b): return np.tile(W1, (len(P), 1)) * (1 + .05 * N[:, 1] + .025 * np.sin(P @ A(60, 90, 70)) - .04 * (np.sin(P @ A(210, 340, 190)) > .93))[:, None]
        return f
    def bilah_c(P, N, b): q = lokal_(b, P); zz = q[:, 2] - TU.lengkung_z(q[:, 1]); y = q[:, 1]; c = np.tile(rgb("#d3d8dd"), (len(P), 1)); h = zz - .0035 - .0026 * np.sin(y * 74) - .0014 * np.sin(y * 171); c = lerp(c, rgb("#f3f6f8"), sst(h, -.0006, .0012)); return lerp(c, rgb("#9aa4ae"), .6 * sst(-zz, .0055, .0075))
    def gagang_c(P, N, b): q = lokal_(b, P); a = np.arctan2(q[:, 0], q[:, 2]); y = q[:, 1]; w = .0230; p = np.abs(((y / w + a / math.pi * .5) % 1) - .5); r = np.abs(((y / w - a / math.pi * .5) % 1) - .5); lb = (p < .30) | (r < .30); c = np.where(lb[:, None], rgb("#6e2a33"), rgb("#c0a57c")); return lerp(c, rgb("#33141a"), .75 * np.clip(g((np.minimum(np.abs(p - .30), np.abs(r - .30))) * w, .0011), 0, 1))
    def sarung_c(P, N, b): q = lokal_(b, P); c = np.tile(rgb("#33303a"), (len(P), 1)) * (1 + .22 * np.exp(-((np.arctan2(q[:, 0], q[:, 2]) - 1.2) / .25) ** 2))[:, None]; return c
    def tabi_c(P, N, b): x, y, z = P.T; u = np.abs(x) - LP; c = np.tile(rgb("#3a3f48"), (len(P), 1)) * (1 + .08 * np.sin(z * 90 + 3 * np.sin(u * 60)))[:, None]; return lerp(c, TT, .85 * g(u + .0125, .0012) * (z > .064))
    for n_, f in dict(seragam=seragam_c, syal=syal_c, haori=haori_c, pita_haori=pita_c, haori_dalam=dalam_c, celana=celana_c, pembalut=pembalut_c, balut_lengan=balut_c, tangan=tangan_c, putih_kulit=putih_c("#d6d4cd"), putih_tutup=putih_c("#dedcd5"), bilah=bilah_c, gagang=gagang_c, sarung_hitam=sarung_c, tabi=tabi_c).items(): cat_fungsi(n_, f)

def kepala_(): kulit(); rambut_saburo(); hiasan_kepala()
def bentuk(): warna(); kepala_(); seragam(); haori(); syal_(); sabuk_(); bawahan(); balut_tangan(); tangan(warna="tangan"); katana()
try: from jurus import gerak, EFEK_SENDIRI
except ImportError:
    def gerak(): klip_siap("Diam")
