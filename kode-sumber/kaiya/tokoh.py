# Kaiya (海夜, malam di laut) - penjaga pantai siber: bob miring biru laut ke ungu dengan kepang di pelipis kiri, mikrofon rahang, rompi putih pendek berkerah tinggi, baju tempur nila bergaris toska, pelindung bahu abu, jubah setengah badan toska di bahu kiri dengan tali silang dan radio, pelat punggung, pelindung lengan putih, sabuk taktis, sarung paha, pelat lutut, bot bertali. Dibuat dari gambar turnaround (depan, samping, belakang).
from baju_tempur import *
NAMA = "Kaiya"; VERSI = "1.0"
UKURAN = dict(tinggi=1.70, kepala=.815, kaki=1.25, badan=1.05, lengan=1.12, bahu=1.05, pinggul=1.00, tebal=.98)
EFEK = dict(utama="#35c9d6", terang="#d9fbff", kedua="#7a5cd0", percik="#9fe6f2", inti="#ffffff")
KULIT = "#f3cdb4"; rad = math.radians

# ================================================================= rambut: belahan di kiri, poni menyapu ke kanan, kepang di pelipis kiri, bob membulat di belakang
BLH = 25
def rambut_kaiya():
    rambut_dasar((34, 13, -5, -10, -32, -46)); g = np.random.default_rng(47); c = lambda az, k, y: A(sin(rad(az)) * .1165 * k, y, -.010 + cos(rad(az)) * .124 * k)
    tengkuk(1.250, 12, .94, .006, 23, 118, 250)
    for az, y, k1, w in ((112, 1.262, 1.02, .0195), (128, 1.256, 1.00, .0205), (144, 1.252, .98, .0210), (160, 1.250, .97, .0210), (176, 1.250, .97, .0210), (192, 1.250, .97, .0210), (208, 1.250, .98, .0210), (224, 1.246, 1.02, .0210), (240, 1.236, 1.08, .0200)): j = g.uniform(-1, 1, 3); y += .004 * j[0]; rambut("rambut_blk", [bl(az, 52, .004), bl(az, 32, .0120), bl(az + 3 * j[1], 10, .0190), bl(az, -8, .0215), c(az, 1.15, y + .030), c(az, k1 + .02, y)], [.010, .022, .0285, w * 1.30, w * .95, .0005], [.005, .010, .013, .012, .009, .0005], 20, bobot_=kep)
    # lapisan atas membulat dan licin
    for i, (az, el1, w) in enumerate(((-40, 8, .0240), (-58, 4, .0245), (-76, 2, .0250), (-94, 0, .0250), (-112, 2, .0250), (-130, -2, .0250), (-148, 2, .0250), (-166, -2, .0250), (176, 2, .0250), (158, -2, .0250), (141, 2, .0245), (126, 4, .0235))): j = g.uniform(-1, 1, 3); rambut("rambut_ats", [bl(az * .55 + BLH * .45 if az < 0 else az * .8 + 12, 84, .0150), bl(az + (8 if az < 0 else -4), 70, .0215), bl(az + 2 * j[0], 50, .0250 + .001 * (i % 2)), bl(az + 1.5 * j[2], 28, .0255 + .001 * (i % 2)), *((bl(az, el1 + 6, .0220), bl(az + 4 * j[1], el1 - 10, .0195)) if abs(az) < 90 else (bl(az, 2, .0250), c(az, 1.17, 1.316), c(az + 3 * j[1], 1.10, 1.270 + .006 * j[2])))], [.007, .0170, w, w * 1.12] + ([w * .84, .0005] if abs(az) < 90 else [w * 1.10, w * .86, .0005]), [.004, .009, .012, .012] + ([.009, .0005] if abs(az) < 90 else [.012, .010, .0005]), 22, bobot_=kep)
    for az, e0, e1, L_, nk, ss, w in ((-98, 12, -16, .068, -.10, -.10, .70), (-116, 8, -18, .050, -.34, .0, .68), (112, 8, -18, .046, -.34, .0, .66)): duri(az, e0, e1, L_, nk, w, ss, 0, .005, .62)
    def sapu(P_, w, d=1.0, up=0.0, n=24, W=kep, **x): rambut("poni", [bl(BLH + 10, 80, .012 + up)] + P_, [.007] + w, [.004] + [min(.012, max(.0005, q * .52)) * d for q in w[:-1]] + [.0005], n, bobot_=W, **x)
    z = lambda x, y, o=.010: z_poni(x, y) + o
    t_ = tulang("untai_panjang", "kepala", A(-.100, 1.316, .060), A(.022, -.150, .024), 60, 4.2, .6, 24, batas=("kepala", .0, 1)); Wp = lambda V: campur(kep(V), satu(len(V), t_), sst(-V[:, 1], -1.318, -1.205) * .95)
    sapu([bl(16, 64, .0215), bl(4, 47, .0240), (-.0060, 1.394, z(-.006, 1.394, .0170)), (-.0110, 1.350, z(-.011, 1.350, .0110)), (-.0060, 1.2960, z(-.006, 1.296, .0080))], [.0150, .0190, .0160, .0100, .0005], up=.004)
    sapu([bl(20, 62, .0185), bl(13, 46, .0200), (.0200, 1.392, z(.020, 1.392, .0120)), (.0140, 1.3420, z(.014, 1.342, .0075))], [.0140, .0170, .0118, .0005])
    sapu([bl(6, 64, .0210), bl(-12, 47, .0240), (-.0360, 1.388, z(-.036, 1.388, .0150)), (-.0410, 1.352, z(-.041, 1.352, .0110)), (-.0330, 1.3200, z(-.033, 1.320, .0090))], [.0150, .0205, .0165, .0100, .0005], up=.002)
    sapu([bl(-6, 64, .0220), bl(-28, 47, .0250), (-.0680, 1.384, z(-.068, 1.384, .0160)), (-.0760, 1.352, z(-.076, 1.352, .0140)), (-.0730, 1.3210, z(-.073, 1.321, .0140))], [.0155, .0220, .0190, .0125, .0005], up=.003)
    sapu([bl(-20, 62, .0215), bl(-44, 44, .0240), (-.0960, 1.368, .0620), (-.1020, 1.322, .0600), (-.0960, 1.272, .0700), (-.0850, 1.2100, .0850), (-.0740, 1.1400, .0940)], [.0155, .0225, .0225, .0205, .0180, .0115, .0005], up=.002, n=30, W=Wp)       # helai panjang melewati dagu
    sapu([bl(-34, 60, .0195), bl(-60, 40, .0220), (-.1150, 1.350, .0250), (-.1190, 1.312, .0230), (-.1170, 1.262, .0320), (-.1100, 1.2040, .0460)], [.0150, .0225, .0235, .0215, .0155, .0005], n=26, W=Wp)
    sapu([bl(-28, 61, .0205), bl(-52, 42, .0230), (-.1070, 1.358, .0440), (-.1120, 1.312, .0420), (-.1080, 1.256, .0520), (-.0970, 1.1720, .0680)], [.0155, .0225, .0225, .0200, .0150, .0005], n=28, up=.0005, W=Wp)
    for a1, a2, w in ((60, 72, .0230), (92, 104, .0230)): rambut("rambut_ats", [bl(BLH, 88, .0100), bl(a1 * .8, 82, .0150), bl(a1, 72, .0215), bl(a2, 58, .0245), bl(a2 + 14, 44, .0200)], [.010, .0180, w, w, .0005], [.005, .009, .011, .010, .0005], 18, bobot_=kep)
    # sisi kiri: disisir ke belakang telinga; kepang dari pelipis sampai belakang telinga
    for e0, az1, w, y1 in ((68, 62, .0200, 50), (62, 80, .0210, 43), (56, 96, .0210, 37)): rambut("rambut_ats", [bl(BLH + 4, e0 + 8, .010), bl(BLH + 16, e0, .0200), bl(az1 * .72 + 8, (e0 + y1) / 2 + 6, .0250), bl(az1 + 8, y1 + 4, .0245), bl(az1 + 28, y1 - 8, .0230), bl(az1 + 46, y1 - 24, .0190)], [.008, .0165, w, w * 1.02, w * .78, .0005], [.004, .008, .010, .010, .008, .0005], 20, bobot_=kep)
    P_ = kurva([bl(BLH + 10, 50, .0120), bl(46, 42, .0165), bl(62, 34, .0185), bl(80, 27, .0195), bl(98, 17, .0200), bl(112, 4, .0190), c(118, 1.12, 1.302), c(122, 1.05, 1.262)], 60); kepang("rambut_kepang", P_, 17, .285, .215, kep, luar, inti=(.0078, .0060))
    P_ = kurva([bl(BLH + 16, 38, .0085), bl(52, 30, .0110), bl(68, 22, .0120), bl(84, 15, .0125), bl(100, 6, .0130), bl(110, -5, .0130)], 46); kepang("rambut_kepang", P_, 15, .190, .150, kep, luar, inti=(.0052, .0042))
    for P_, w in (([bl(BLH + 3, 62, .010), bl(32, 46, .0130), bl(38, 32, .0110), bl(43, 18, .0070), bl(44, 8, .0050)], (.0110, .0115, .0085, .0050, .0005)), ([bl(100, 30, .012), bl(104, 6, .0150), c(100, 1.06, 1.302), c(96, 1.05, 1.262), c(90, 1.00, 1.214)], (.0140, .0200, .0190, .0140, .0005)), ([bl(112, 24, .014), bl(114, 2, .0180), c(112, 1.12, 1.300), c(108, 1.10, 1.258), c(102, 1.05, 1.226)], (.0150, .0210, .0200, .0145, .0005))): rambut("rambut_smp", P_, list(w), [.005, .008, .007, .005, .0005], 20, bobot_=kep)
    for az, el, y1, w in ((62, 15, 1.330, .0055), (70, 12, 1.316, .0050)): rambut("rambut_smp", [bl(az - 6, el + 14, .003), bl(az, el, .0045), (sin(rad(az)) * .1140, (1.366 + y1) / 2 + .002, cos(rad(az)) * .118 - .010), (sin(rad(az)) * .1085, y1, cos(rad(az)) * .112 - .008)], [.005, w, w * .8, .0005], [.002, .004, .004, .0005], 12, bobot_=kep)
def mikrofon():
    """alat bicara: cangkang di telinga kiri, lengan mikrofon mengikuti rahang"""
    Q = [(.1075, 1.2880, -.0060), (.1055, 1.2640, .0000), (.0985, 1.2400, .0100), (.0880, 1.2190, .0280), (.0740, 1.2060, .0480), (.0610, 1.2000, .0630)]
    Q = [A(*Q[0])] + [tempelkan(q, muka_, .0050) for q in Q[1:]]
    jaring("mikrofon", helai(Q, [.0070, .0074, .0056, .0052, .0060, .0040], [.0046, .0050, .0040, .0040, .0044, .0030], lambda p: nrm(A(p[0], -.02, p[2] * .6)), 24, 8, .2), "kepala", "mik", 45, garis=.0009)
    jaring("mikrofon", elip_jaring(A(*Q[0]) + A(.0030, .0060, 0), (.0060, .0135, .0105), None, 8, 12), "kepala", "logam_tua", garis=.0009); jaring("mikrofon", elip_jaring(A(*Q[2]) + A(.0040, 0, .0010), (.0020, .0060, .0020), None, 5, 8), "kepala", "toska_nyala", garis=.0005)

# ================================================================= baju tempur, rompi putih, pelat punggung
FB = dada_(True, .0022); OB = [(.90, .1165, .1045, .009), (.86, .1215, .1080, .007), (.82, .1270, .1120, .006), (.785, .1310, .1145, .004), (.74, .1335, .1150, .003), (.70, .1310, .1100, .001)]; FO = kerucut(OB); CK = bentuk_ketat(.0035); KK = {sd: satu_kaki(CK, sd) for sd in (-1, 1)}
FV = dada_(True, .0130).atau(kerucut([(1.06, .132, .117, .007), (1.00, .1420, .1290, .011), (.95, .1420, .1290, .012), (.90, .1380, .1240, .012), (.86, .1360, .1210, .012)]), .02); YV = .884
Wl = lambda V: campur(BADAN(V), satu(len(V), "kepala"), .55 * sst(V[:, 1], 1.13, 1.20))
xv = lambda y: np.interp(y, [.88, .95, 1.03, 1.09, 1.14, 1.18], [.060, .052, .047, .047, .052, .060])                # setengah bukaan depan rompi
def baju():
    atasan("baju", perempuan=True, longgar=.0022, lengan=.375, r0=.0455, r1=.0290, leher="bulat", y_bawah=.768, y_leher=1.158); TK.B[-1]["nama"] = "baju"; TK.B[-1]["rapat"] = 2.1; celana_ketat("celana", .175, .0035, y1=.800, rapat=1.9)
    lh = lambda u, v: (lambda t2, a: (A(a * sin(t2), 1.204 - .068 * v - .014 * max(0, 1 - abs(t2) / .5) * (1 - v), -.008 + a * 1.05 * cos(t2)), nrm(A(sin(t2), .1, cos(t2)))))(math.pi * u, .0485 + .0060 * v); papan("leher_baju", lh, 61, 11, .0042, Wl, "leher_baju", 60, garis=.0011, uk=(.15, .068), rapat=3.0)
    # tali dada di bawah rompi dengan gesper klip
    lilit("tali_dada", FB, .964, .0235, .0022, .0046, "tali", WP, 34, dari=(-.72, .72), rapat=1.4); p, o = titik_lilit(FB, 0, .964, .0105); klip_plastik(p, o, (.0225, .0135, .0050), WP)
def rompi():
    pt = [lambda P: P[..., 1] - YV, lambda P: np.where(P[..., 2] > 0, np.abs(P[..., 0]) - xv(P[..., 1]), 9.0), lambda P: mx(np.hypot(P[..., 0] / 1.05, P[..., 2] + .006) - .062, 1.10 - P[..., 1]), lambda P: .1070 - np.abs(P[..., 0]) + .55 * np.maximum(0, 1.000 - P[..., 1]), lambda P: 1.165 - P[..., 1]]
    kain_tipis("rompi", FV, pt, lambda V: w_batang(V, .815, .955), "rompi", "rompi_dalam", rapat=2.2, tebal=.0075); sembunyikan(FV, pt[1], ("atasan", "baju"), y_min=.93) if False else None
    for sd in (-1, 1):
        Q = [A(sd * (xv(y) - .0006), y, permukaan_z(FV, sd * (xv(y) + .001), y) - .0020) for y in np.linspace(1.128, YV + .002, 34)]; jaring("ritsleting", pipa(Q, .0034, 60, 7, halus=False), BADAN, "ritsleting", garis=.0008, jalur=np.array(Q))
        if sd > 0: balok(Q[-1] + A(.0, -.010, .003), np.eye(3), (.0036, .0120, .0024), BADAN, "logam_tua", .002, "ritsleting", 160)
        # saku kargo bertali di kedua sisi depan
        p, o = titik_lilit(FV, sd * .72, .9300, .0020); W = lambda V: w_batang(V, .815, .955); kantong_kulit(p, nrm(o + A(0, .02, 0)), (.0250, .0285, .0105), W, "putih_saku", "putih_saku", None, "saku_rompi", .006); R = tegak_(o); balok(p + o * .0235 - A(0, .0010, 0), R, (.0046, .0150, .0022), W, "tali", .0015, "tali_saku", 160); balok(p + o * .0250 - A(0, .0080, 0), R, (.0070, .0048, .0024), W, "logam_tua", .0015, "tali_saku", 140)
    lilit("kelim_rompi", FV, YV + .0075, .0150, .0012, .0060, "putih_kelim", lambda V: w_batang(V, .815, .955), 76, dari=(.50, TAU - .50), rapat=1.5)
    # kerah tinggi melebar: luar putih, dalam toska
    def kr(u, v):
        k = abs(u); gp = .78; t2 = math.pi + u * (math.pi - gp); ft = .5 + .5 * cos(t2); dp = float(sst(k, .52, 1)); yt = 1.236 - .020 * ft ** 1.2 - .010 * max(0, k - .90) / .10; yb = 1.140 - .016 * ft; w = (1 - v); ax = .0720 + .0190 * w ** 1.2 + .0250 * dp * w ** 1.1; az = .0690 + .0190 * w ** 1.2 + .0140 * dp * w; return A(ax * sin(t2), yt + (yb - yt) * v, -.008 + az * cos(t2) + .006 * ft), nrm(A(sin(t2), -.35 * w, cos(t2)))
    papan("kerah", kr, 65, 13, .0072, lambda V: campur(BADAN(V), satu(len(V), "kepala"), .10 * sst(V[:, 1], 1.15, 1.22)), "kerah", 60, uk=(.225, .100), garis=.0017, rapat=2.2)
    for s in (-1, 1): p, o = kr(s * .90, .46); jaring("kancing_kerah", putar_jaring([(0, -.003), (.0070, -.003), (.0074, .0010), (.0056, .0030), (.0036, .0018), (0, .0028)], p + o * .0046, 16, arah(o)), BADAN, "logam_tua", 45, garis=.0008)
def zirah_punggung():
    """pelat punggung berbentuk perisai, ruas bawah bersayap kecil, lampu di bawah kerah"""
    PI = math.pi; W = lambda V: w_batang(V, .815, .955); rt = dict(W=W, rapat=2.0)
    pelat_badan("punggung_atas", FV, PI - .60, PI + .60, lambda u: 1.098 - .020 * max(0, .5 - abs(u)) * 2 * .6 - .004 * abs(u), lambda u: 1.004 + .066 * max(0, abs(u) - .22) ** 1.1 / .78, "pelat_punggung", g=.0060, tonjol=.0130, tebal=.0090, nu=23, nv=15, **rt)
    pelat_badan("punggung_gagang", FV, PI - .26, PI + .26, lambda u: 1.112 - .002 * abs(u), lambda u: 1.090, "pelat_gelap", g=.0110, tonjol=.0050, tebal=.0090, nu=11, nv=5, **rt)
    pelat_badan("punggung_tengah", FV, PI - .25, PI + .25, lambda u: 1.012, lambda u: .962 + .006 * abs(u), "pelat_punggung2", g=.0090, tonjol=.0060, tebal=.0090, nu=13, nv=9, **rt)
    pelat_badan("punggung_bawah", FV, PI - .35, PI + .35, lambda u: .966 - .020 * abs(u) ** 3, lambda u: .900 + .030 * max(0, abs(u) - .35) / .65, "pelat_gelap", g=.0070, tonjol=.0080, tebal=.0085, nu=15, nv=9, **rt); pelat_badan("punggung_isi", FV, PI - .14, PI + .14, .958, lambda u: .912, "pelat_punggung2", g=.0170, tonjol=.0030, tebal=.0060, nu=9, nv=7, **rt)
    for s in (-1, 1): h = pelat_badan("tali_sisi", FV, *((PI + .44, PI + .98) if s < 0 else (PI - .98, PI - .44)), lambda u: .946, lambda u: .918, "tali", g=.0030, tonjol=.0016, tebal=.0056, nu=11, nv=5, **rt); p, o = h(0, .5); balok(p + o * .005, tegak_(o), (.0090, .0170, .0034), di(W, p), "bantalan", .002, "gesper", 200)
    p, o = titik_lilit(FV, PI, 1.136, .0060); balok(p, tegak_(nrm(o + A(0, .5, 0))), (.0190, .0042, .0030), BADAN, "lampu_ungu", .002, "lampu_kerah", 200)

# ================================================================= tali silang, bantalan bahu, radio
def tali_():
    tl = dict(rapat=1.5, tempel=True); F = lambda x, y, g=.004: (x, y, permukaan_z(FV, x, y) + g)
    def pg_(x, y): C = A(x, y, 0); d = A(0, 0, -1); return C + d * cari_luar(FV, C, d)
    FT_ = FV.atau(FB.tebal(.004), .012); W = lambda V: w_batang(V, .815, .955); TK.FT = FT_; G = lambda x, y, g=.004: (x, y, permukaan_z(FT_, x, y) + g)
    tali_jalur("tali_dada", FT_, [(-.136, .985, -.010), (-.132, .992, .040), G(-.104, 1.010), G(-.066, 1.032), G(-.020, 1.052), G(.030, 1.070), G(.066, 1.092), (.086, 1.130, .060), (.090, 1.156, .010)], .0240, .0056, "tali", W, n=64, g=.0042, **tl)
    for x, y, a in ((-.086, 1.022, 24), (.020, 1.066, 22)): q = A(*G(x, y, .0140)); klip_plastik(q, A(x * 3, .18, 1), (.0230 if x > 0 else .0130, .0150, .0054), BADAN, miring=a)
    # bantalan di kedua bahu: dari kerah depan lewat bahu ke pelat punggung
    for sd in (-1, 1):
        tali_jalur("harnes", FV, [pg_(sd * .050, 1.080), pg_(sd * .066, 1.108), (sd * .080, 1.140, -.070), (sd * .084, 1.160, -.020), (sd * .085, 1.156, .020), F(sd * .084, 1.122), F(sd * .082, 1.086)], .0310, .0100, "harnes", BADAN, n=50, g=.0034, **tl)
        for (x, y, z, h) in ((.084, 1.128, .060, .0130), (.083, 1.098, .090, .0120)): q = tempelkan(A(sd * x, y, z), FV, .0165); e = nrm(np.array([float(FV((q + d)[None])[0] - FV((q - d)[None])[0]) for d in np.eye(3) * 1e-3])); balok(q, tegak_(e), (.0150, h * .62, .0050), BADAN, "bantalan", .003, "gesper", 240)
        for (x, y, z) in ((.060, 1.098, -.10), (.074, 1.126, -.08)): q = tempelkan(A(sd * x, y, z), FV, .0165); e = nrm(np.array([float(FV((q + d)[None])[0] - FV((q - d)[None])[0]) for d in np.eye(3) * 1e-3])); balok(q, tegak_(e) @ rz(sd * 24), (.0170, .0090, .0050), BADAN, "bantalan", .003, "gesper", 240)
def radio():
    q = A(.084, 1.110, permukaan_z(FV, .084, 1.110) + .0340); R = ry(20) @ rz(-20) @ rx(-14); balok(q, R, (.0180, .0270, .0120), BADAN, "bantalan", .005, "radio", 420, garis=.0014); balok(q + R @ A(0, .004, .0126), R, (.0100, .0100, .0024), BADAN, "logam_tua", .002, "radio", 160); balok(q + R @ A(.0, -.013, .0128), R, (.0100, .0026, .0018), BADAN, "toska_nyala", .001, "radio", 120)
    a = q + R @ A(.0080, .0255, 0); d = nrm(A(.34, 1, -.10)); jaring("antena", pipa([a - d * .004, a + d * .020, a + d * .022, a + d * .100, a + d * .104], [.0048, .0046, .0030, .0024, .0028], 14, 8, halus=False), BADAN, "antena", 50, garis=.0010)

# ================================================================= jubah setengah badan di bahu kiri
def jubah_():
    n = "kiri"; BK, DK, OK_ = SENDI[n][0], ARAH[n], NORM[n]
    FP = FV.atau(kapsul(BK + A(0, .004, 0), BK + DK * .130, .0700, .0680), .03)                    # bahu dan pelindungnya
    WM = lambda V: (lambda s: campur(BADAN(V), campur(satu(len(V), "bahu_kiri"), satu(len(V), "lengan_atas_kiri"), .92 * sst(s, .02, .10)), sst(V[:, 0], .085, .135)))((V - BK) @ DK)
    # mantel bahu: dari tali dada, menutup bahu sampai tengah lengan atas
    def mt(u, v):
        # u -1 depan (dekat tali dada) .. +1 belakang; v 0 leher .. 1 ujung bawah
        a = (u + 1) / 2; p0 = [(.064, 1.104, .100), (.096, 1.158, .045), (.100, 1.168, -.010), (.094, 1.150, -.070), (.060, 1.090, -.125)]; p1 = [(.100, .985, .150), (.186, .968, .112), (.240, .900, -.006), (.205, .872, -.200), (.050, .895, -.240)]; k = a * 4; i = min(3, int(k)); f = k - i; f = f * f * (3 - 2 * f) * .5 + f * .5
        q0 = A(*p0[i]) * (1 - f) + A(*p0[i + 1]) * f; q1 = A(*p1[i]) * (1 - f) + A(*p1[i + 1]) * f; p = q0 * (1 - v) + q1 * v + (A(.040 * sin(math.pi * a), .026, 0) + A(0, 0, -.030) * sst(a, .55, .85)) * sin(math.pi * v) * (.35 + .65 * sin(math.pi * a)); lp = (.0016 + .0060 * v) * (1 - .55 * sst(a, .5, .8)) * sin(a * TAU * 2.6 + .8 + 1.2 * v); return keluarkan(p, FP, .0090 + .0100 * v ** 2 + max(0, lp + .004 * v))
    nu, nv = 47, 21; G = np.array([[mt(2 * i / (nu - 1) - 1, j / (nv - 1)) for i in range(nu)] for j in range(nv)])
    for _ in range(3): G[1:-1] = (G[:-2] + 2 * G[1:-1] + G[2:]) / 4; G[:, 1:-1] = (G[:, :-2] + 2 * G[:, 1:-1] + G[:, 2:]) / 4
    nk = np.cross(G[1:, :-1] - G[:-1, :-1], G[:-1, 1:] - G[:-1, :-1]); c = (G[1:, 1:] - A(.10, 1.05, -.01)); ar = (nk * c).sum(); lembar("mantel_bahu", G if ar > 0 else G[:, ::-1], .0060, WM, "mantel_bahu", garis=.0016, rapat=2.0); TK.MT = G
    # tali melintang di atas mantel dengan dua gesper
    Q = [G[int(round((.16 + .22 * t) * (nv - 1))), int(round(1 + 25 * t))] for t in np.linspace(0, 1, 9)]; L_ = []
    for k, q in enumerate(Q): e = nrm(np.array([float(FP((q + d)[None])[0] - FP((q - d)[None])[0]) for d in np.eye(3) * 1e-3])); L_.append((q + e * .0070, e))
    Pq = np.array([q for q, e in L_]); jaring("tali_mantel", helai(Pq, [.0125] * 9, [.0040] * 9, lambda p: L_[int(np.argmin(np.linalg.norm(Pq - p, axis=1)))][1], 40, 8, .1), WM, "tali", 60, garis=.0013)
    for k in (2, 5): q, e = L_[k]; tg = nrm(Pq[k + 1] - Pq[k - 1]); s = nrm(np.cross(e, tg)); jaring("gesper", gesper_(q + e * .0055, np.stack([tg, s, nrm(np.cross(tg, s))], 1), .0130, .0150, .0026), WM, "logam_tua", 50, garis=.0009)
    # jubah panjang di belakang lengan kiri
    at = lambda u: A(.040 + .165 * u + .020 * u ** 2, 1.100 - .030 * u - .050 * u ** 2, -.122 + .052 * u + .030 * u ** 2); bw = lambda u: A(.004 + .420 * u, .500 - .085 * u ** 2.2, -.285 + .185 * u)
    jubah_bahu("jubah", at, bw, "jubah", nu=37, nv=35, tebal=.0060, lipat=2.5, dalam=(.0040, .0190), punggung=.030, kaku=(30, 27, 25), garis=.0017, atas=lambda V: BADAN(V), mulai=((.04, .18), (.28, .46), (.60, .78)), rapat=1.5)

# ================================================================= lengan: pelindung bahu abu, pita, kantong lengan, pelat siku, sarung lengan putih
def bahu_():
    for n, sd in SISI:
        BK, DK, OK_ = SENDI[n][0], ARAH[n], NORM[n]; t = tulang(f"zirah_bahu_{n}", f"bahu_{n}", BK); TK.KAKU.add(t); W = lambda V, n=n, t=t, BK=BK, DK=DK: campur(satu(len(V), t), satu(len(V), f"lengan_atas_{n}"), .90 * sst((V - BK) @ DK, .00, .10)); FBH = FV.atau(kapsul(BK, BK + DK * .16, .0500, .0480), .012)
        def cap(u, v, BK=BK, DK=DK, OK_=OK_, sd=sd, FBH=FBH): k = abs(u); a = u * 1.50; q = OK_ * cos(a) + Z_ * sin(a); s = (.118 - .030 * k ** 2.4) * v - .008; e = BK + DK * s + q * (.0630 + .0060 * sin(math.pi * min(1, v * 1.1)) - .0110 * v ** 3); pk_ = A(sd * (.118 + .004 * k), 1.146 - .030 * k ** 1.8, .056 * u - .004); h_ = float(sst(v, 0, .50)); p = keluarkan(pk_ * (1 - h_) + e * h_, FBH, .0100); return p, nrm(q * (.4 + .6 * v) + A(0, 1 - v, .2 * u))
        papan("zirah_bahu", cap, 27, 17, .0090, W, "pelat_bahu", 60, garis=.0018, uk=(.084, .118), rapat=2.3); jaring("paku", gabung(*[elip_jaring(cap(u, v)[0] + cap(u, v)[1] * .005, (.0052, .0052, .0026), bingkai(cap(u, v)[1]), 5, 10) for u, v in ((-.62, .58), (.62, .58))]), W, "logam_tua", garis=.0008)
        gelang(n, .150, .170, (.0500, .0490), "tali", .0042, .010, "tali_lengan", rapat=1.3); wa = lambda V, n=n: satu(len(V), f"lengan_atas_{n}")
        def kt(u, v, n=n): s = .126 + .056 * v; return di_lengan(n, s, .10 + u * .46 * (1 - .18 * v), .0560 + .0030 * (1 - u * u))
        papan("kantong_lengan", kt, 13, 9, .0110, wa, "kantong_lengan", 55, uk=(.028, .056), garis=.0015, rapat=1.8)
        def sk(u, v, n=n): s = .168 + .070 * v; k = 1 - .46 * abs(2 * v - 1) ** 1.4; return di_lengan(n, s, -1.62 + u * .62 * k, .0430 + .0060 * (1 - u * u) * (1 - (2 * v - 1) ** 2))
        papan("siku", sk, 13, 11, .0075, lambda V, n=n: campur(satu(len(V), f"lengan_atas_{n}"), satu(len(V), f"lengan_bawah_{n}"), np.full(len(V), .45)), "pelat_siku", 45, uk=(.030, .070), garis=.0014, rapat=1.6)
def sarung_(k_=1.0):
    """sarung lengan putih berujung lancip, gelang layar, sarung tangan taktis; k_ = pengali jari-jari supaya muat di atas lengan baju kostum"""
    for n, sd in SISI:
        w = kaku(n); d = ARAH[n]; gelang(n, .246, .264, (.0410 * k_, .0400 * k_), "tali", .0042, .010, "tali_lengan", rapat=1.3)
        def ck(u, v, n=n): k = abs(u); s0 = .202 + .040 * k ** 1.5; s1 = .342 - .012 * k; s = s0 + (s1 - s0) * v; a = .08 + u * (1.12 - .22 * v); pr = .0490 + .0050 * sin(math.pi * min(1, v * 1.5)) * (v < .67) - .0105 * v; f_ = (abs(cos(a)) ** 3.0 + abs(sin(a)) ** 3.0) ** (-1 / 3.0); return di_lengan(n, s, a, k_ * pr * (1 + .40 * (f_ - 1)))
        papan("cangkang_lengan", ck, 25, 21, .0085, w, f"layar_{n}", 60, uk=(.052, .138), garis=.0017, rapat=3.0)
        selubung_lengan("gelang_tangan", n, [(s, a * k_, c * k_) for s, a, c in ((.346, .0340, .0345), (.350, .0376, .0380), (.374, .0371, .0375), (.379, .0330, .0335))], "gelang_nila", 3.4, rapat=1.5)
        p, o = di_lengan(n, .3620, .05, .0392 * k_); balok(p, np.stack([nrm(np.cross(d, o)), d, o], 1), (.0125, .0070, .0030), w, "toska_nyala", .002, "lampu_gelang", 200)
        papan("pelat_tangan", lambda u, v, n=n, d=d: (SENDI[n][2] + d * (.012 + .037 * v) + NORM[n] * (.0150 - .0045 * u * u - .0010 * v) + Z_ * (u * (.0195 - .0035 * abs(2 * v - 1)) + .002), nrm(NORM[n] + Z_ * u * .45)), 11, 7, .0055, f"tangan_{n}", "pelat_tangan", 50, uk=(.0195, .040), garis=.0012, rapat=1.6); buku_jari(n, "buku_jari", (.0066, .0060, .0055), .0605, .0100, .0115)

# ================================================================= sabuk, kantong, sarung paha
YS = lambda t: .778 - .004 * cos(t)
def sabuk_():
    lilit("sabuk", FO, YS, .0340, .0050, .0064, "sabuk", WP, 84, rapat=1.5); p, o = titik_lilit(FO, 0, YS(0), .0155); klip_plastik(p, o, (.0270, .0195, .0060), WP)
    for t in (-.42, -.56, .42, -2.72, 2.72): p, o = titik_lilit(FO, t, YS(t), .0120); balok(p, tegak_(o), (.0060, .0215, .0030), WP, "tali", .002, "simpai", 240)
    PI = math.pi; sabuk_kantong(FO, YS, [(.80, -.012, (.0170, .0390, .0140)), (1.13, -.012, (.0200, .0390, .0160)), (1.50, -.012, (.0195, .0370, .0155)), (-1.06, -.010, (.0250, .0370, .0165)), (-1.52, -.012, (.0210, .0350, .0150)), (PI - .62, -.012, (.0265, .0360, .0160)), (PI - 1.10, -.012, (.0230, .0360, .0155)), (PI + .62, -.012, (.0265, .0360, .0160)), (PI + 1.10, -.012, (.0230, .0360, .0155))], WP, g=.0140, kancing="logam_tua")
    p, o = titik_lilit(FO, .80, YS(.8) - .006, .0440); balok(p, tegak_(o), (.0085, .0165, .0024), di(WP, p), "toska_nyala", .002, "lampu_kantong", 200); balok(p - A(0, .024, 0) + o * .001, tegak_(o), (.0085, .0035, .0020), di(WP, p), "toska_nyala", .001, "lampu_kantong", 120); balok(titik_lilit(FO, PI, .778, .0130)[0], ry(180), (.0300, .0150, .0036), WP, "sabuk_pelat", .003, "sabuk_pelat", 260)
def paha_():
    for n, sd in SISI:
        c = A(sd * (LP + .004), 0, .004); w = lambda V, sd=sd: w_kaki(V, sd); T_l = (.624, .562) if sd < 0 else (.618,)
        def fk(a, y, g, sd=sd, c=c): q = A(sin(sd * a), 0, cos(sd * a)); C = c + A(0, y, 0); return C + q * (cari_luar(KK[sd], C, q) + g), q
        def pl(u, v): k = 1 - .34 * max(0, v - .55) / .45 - .30 * max(0, .22 - v) / .22; y = .712 - .172 * v; return fk(rad(86) + u * rad(41) * k, y, .0050 + .0030 * (1 - u * u))
        papan("pelat_paha", pl, 19, 13, .0065, w, "pelat_paha", 55, uk=(.050, .172), garis=.0015, rapat=1.7)
        y0, h = (.628, (.0200, .0760, .0165)) if sd < 0 else (.622, (.0270, .0720, .0160)); p, o = fk(rad(92 if sd > 0 else 96), y0, .0270); Wp = di(w, p); R = tegak_(o); balok(p, R, h, Wp, "sarung_senjata", .006, "sarung_senjata", 760, .0034, garis=.0016, rapat=1.4); balok(p + A(0, h[1] * .66, 0) + o * .0026, R, (h[0] * 1.06, h[1] * .36, h[2] * 1.05), Wp, "sarung_senjata", .005, "sarung_senjata", 460, .0032, garis=.0014, rapat=1.4)
        balok(p + A(0, h[1] * .60, 0) + o * (h[2] + .0045), R, (h[0] * .44, .0100, .0026), Wp, "logam_tua", .002, "kancing_sarung", 200); balok(p + A(0, h[1] * .60, 0) + o * (h[2] + .0072), R, (h[0] * .28, .0040, .0016), Wp, "logam", .001, "kancing_sarung", 120)
        if sd < 0: balok(p + A(0, h[1] + .010, 0) - R[:, 0] * .002, R @ rz(8), (.0110, .0160, .0100), Wp, "logam_tua", .004, "gagang_alat", 260)
        for y in T_l:
            lilit("tali_paha", KK[sd], y, .0225, .0060, .0046, "tali", w, 54, c=(c[0], c[2]), rapat=1.4); q, oq = fk(-.05, y, .0150); klip_plastik(q, oq, (.0165, .0125, .0044), di(w, q)); q, oq = fk(-.62, y, .0128); balok(q, tegak_(oq), (.0042, .0135, .0026), di(w, q), "tali", .0015, "simpai", 160)
        # tali penahan dari sabuk ke sarung paha: depan dan belakang
        for a0, a1, a2 in (((.42, .84, 1.28), (math.pi - .58, math.pi - .98, math.pi - 1.36)) if sd < 0 else ()):
            pt = [titik_lilit(FO, sd * a0, .760, .004)[0], titik_lilit(CK, sd * (a0 * .5 + a1 * .5), .738, .003)[0], titik_lilit(CK, sd * a1, .722, .003)[0], titik_lilit(CK, sd * a2, .690, .005)[0]]; tali_jalur("tali_pinggul", CK, pt, .0200, .0046, "tali", lambda V, sd=sd: campur(satu(len(V), "pinggul"), w_kaki(V, sd), .9 * sst(-V[:, 1], -.755, -.70)), g=.0040, n=26, rapat=1.4, tempel=True); q = pt[0] + A(0, -.010, 0); oq = nrm(A(sin(sd * a0), .05, cos(a0))); jaring("gesper", gesper_(q + oq * .0085, tegak_(oq) @ rz(-sd * 45 * np.sign(cos(a0))), .0080, .0130, .0026), "pinggul", "logam", 50, garis=.0009)

# ================================================================= lutut dan bot
def kaki_():
    sepatu(.208, "bot", "sol", None, longgar=.0075)
    for n, sd in SISI:
        w = lambda V, sd=sd: w_kaki(V, sd); ck = A(sd * LP, 0, .002); lr = lambda y, a, g, f=KK[sd], ck=ck: (lambda C, d: (C + d * (cari_luar(f, C, d) + g), d))(ck * A(1, 0, 1) + A(0, y, 0), A(sin(a), 0, cos(a)))
        g0 = -sd * .12; wl_ = lambda V, n=n: campur(satu(len(V), f"paha_{n}"), satu(len(V), f"betis_{n}"), np.full(len(V), .52)); r0 = cari_luar(KK[sd], ck + A(0, .402, 0), A(sin(g0), 0, cos(g0)))
        def lt(u, v, g0=g0, r0=r0, ck=ck): y = .457 - .110 * v; k = 1 - .50 * max(0, abs(2 * v - 1) - .40) / .60; a = u * .56 * k + g0; q = A(sin(a), 0, cos(a)); return ck * A(1, 0, 1) + A(0, y, 0) + q * (r0 + .0105 + .0095 * (1 - (2 * v - 1) ** 2) * (1 - .5 * u * u)), nrm(q + A(0, .45 * (1 - 2 * v), 0))
        papan("lutut", lt, 15, 13, .0095, wl_, "lutut", 40, uk=(.56 * .085, .110), garis=.0016, rapat=1.7); jaring("paku", gabung(*[elip_jaring(lt(u, v)[0] + lt(u, v)[1] * .005, (.0040, .0040, .0024), bingkai(lt(u, v)[1]), 5, 8) for u, v in ((-.62, .20), (.62, .20), (-.62, .80), (.62, .80))]), wl_, "logam_tua", garis=.0007)
        papan("panel_lutut", lambda u, v: lr(.492 - .040 * v - .004 * u * u, g0 + u * (.58 - .05 * v), .0060), 15, 7, .0060, f"paha_{n}", "panel_nila", 55, uk=(.036, .040), garis=.0014, rapat=1.6)
        p, o = lr(.476, g0, .0125); balok(p, tegak_(o), (.0130, .0036, .0022), di(w, p), "toska_nyala", .001, "lampu_lutut", 160)
        papan("pelat_kering", lambda u, v: lr((.372 - .030 * abs(u) ** 2 * -1) + (.318 + .030 * abs(u) - .372) * v, g0 + u * .74, .0070 + .0040 * (1 - u * u)), 17, 7, .0070, f"betis_{n}", "pelat_kering", 55, uk=(.050, .050), garis=.0014, rapat=1.7)
        # bot: manset bertali di atas, tali menyilang di punggung kaki, ujung dan tumit
        f = bentuk_bot(sd, .208, .0075); c = (sd * LP, -.008); lilit("manset_bot", f, .190, .0330, .0016, .0070, "manset_bot", w, 48, c=c, rapat=1.5); lilit("manset_bot", f, .176, .0130, .0080, .0046, "tali", w, 48, c=c, rapat=1.3)
        q = lambda a, y, g, f=f, c=c: (lambda C, d: (C + d * (cari_luar(f, C, d) + g), d))(A(c[0], y, c[1]), A(sin(a), 0, cos(a)))
        p, o = q(sd * .12, .196, .0110); balok(p, tegak_(o), (.0170, .0165, .0046), di(w, p), "manset_bot", .004, "blok_bot", 300); balok(p + o * .0046, tegak_(o), (.0100, .0078, .0020), di(w, p), "toska_redup", .002, "blok_bot", 160)
        pelat_punggung_kaki(sd, f, .040, .060, "tali_bot", 90, .0038, .0060); mk = muka_bot(sd, f); p, o = mk(.050, 64, .0095); balok(p, np.stack([A(0, 0, 1), nrm(np.cross(o, A(0, 0, 1))), o], 1), (.0085, .0026, .0020), di(w, p), "toska_nyala", .001, "lampu_bot", 140)
        pelat_ujung(sd, f, "ujung_bot", .066, 40, 96, .0026, .0044, rapat=1.5); pelat_tumit(sd, f, "ujung_bot", .096, 66, .0030, .0050)

# ================================================================= warna
def warna():
    lukis.acak(91)
    def tanda(K): K.garis([(.0585, 1.3010), (.0700, 1.2930)], [.0009, .0017], "#3c4a56", .9); K.garis([(.0560, 1.2945), (.0610, 1.2910)], [.0003, .0010], "#3c4a56", .7)
    wajah(kulit=KULIT, iris="#6a3f9a", iris_bawah="#c79af0", mata="tajam", bentuk=(.0822, 2.42, .82, 1.2000), pola="bintang" if False else "cincin", sorot="ganda", alis="#223043", alis_gaya="tegas", alis_tebal=1.25, alis_miring=.30, hidung="mancung", mulut="datar", rona_pipi=.06, garis_mata="#1a1c2c", tinggi_mata=.90, lebar_mata=1.00, bulu_mata=1.20, bibir="#b9786e", tanda=tanda)
    warna_rambut("#2b4352", ujung="#413a63", y_ujung=1.31, lembut=.09, kilau="#6f9aa8", y_bawah=1.16, sorot="#3d6071", serat=.50)
    cat_polos(logam="#7b828c", logam_tua="#4d5058", mik="#3f474d", rompi_dalam="#8f9196", antena="#26282c", lampu_ungu="#8d93b8", buku_jari="#3c4047", toska_redup="#2f7d90"); bahan("licin", "logam", "klip", "pelat_bahu", "pelat_punggung", "pelat_punggung2", "pelat_gelap", "layar_kanan", "layar_kiri", "pelat_tangan", "lutut", "pelat_kering", "pelat_siku", "buku_jari", "mik", "antena"); g = g_
    TT = rgb("#12161c"); TS = rgb("#45cdd4"); DK, NL, NT, PR = rgb("#2c2e35"), rgb("#3e4351"), rgb("#525968"), rgb("#2b2d34"); PT, PB = "#c3c1bd", rgb("#9c9b9b"); AB, AG = "#50545b", "#3e4147"
    H = lambda X, Y, a, b_, r: np.hypot(np.maximum(np.abs(X) - a + r, 0), np.maximum(np.abs(Y) - b_ + r, 0)) + np.minimum(np.maximum(np.abs(X) - a + r, np.abs(Y) - b_ + r), 0) - r
    def nyala(c, pj, d, w_, k=.55):                                       # pita toska menyala selebar 2w di sekitar d = 0
        m = np.clip((w_ + .0006 - np.abs(d)) / .0009, 0, 1); hl = np.exp(-(np.abs(d) / (w_ * 3.0)) ** 2); c = lerp(c, TS, m); c = lerp(c, rgb("#2a7a84"), .30 * hl * (1 - m)); return lerp(c, TT, .75 * g(np.abs(d) - w_ - .0009, .0009) * (1 - m)), pj + (m * k + hl * .07 * (1 - m))[:, None] * TS
    def nyala_isi(c, pj, k, kk=.55): m = np.clip(-k / .0008, 0, 1); c = lerp(c, TS, m); return lerp(c, TT, .85 * g(k - .0008, .0010)), pj + (m * kk)[:, None] * TS
    def toska(P, N, b): c = np.tile(TS, (len(P), 1)); return c, c * .55
    def baju_c(P, N, b):
        x, y, z = P.T; ax = np.abs(x); th = np.arctan2(x, z); at = np.abs(th); dp = z > 0; f = np.sin(5 * at + 22 * y + 1.5 * np.sin(26 * y)); tl = lambda w, a=.5: lipat_kain(np.tile(w, (len(P), 1)), f, .78, 1.16, a); c = tl(NL); pj = np.zeros_like(c)
        # kerah dada gelap berbentuk V, resleting tengah, lekuk di bawah dada
        kv = (1.096 + .30 * np.maximum(0, ax - .012)) - y; m = dp & (kv < 0); c = np.where(m[:, None], tl(DK), c); c = lerp(c, TT, .8 * g(np.where(dp, kv, 9), .0012)); hl = np.exp(-(((ax - .040) / .022) ** 2 + ((y - 1.046) / .014) ** 2)); c = lerp(c, NT * 1.10, .55 * hl * dp); c = lerp(c, NL * .70, .6 * sst(-y, -1.008, -.975) * (y > .95) * dp)
        pr = (y < .948) & (y > .70); xp = np.where(dp, np.interp(y, [.76, .82, .88, .948], [.060, .070, .088, .100]), np.interp(y, [.76, .82, .88, .948], [.052, .060, .080, .100])); c = np.where((pr & (ax < xp))[:, None], tl(PR, .35), c); c = lerp(c, TT, .8 * g(np.where(pr, ax - xp, 9), .0012)); c = lerp(c, TT, .8 * g(y - .9485, .0012))
        c = np.where((dp & (ax < .0042) & (y < 1.16))[:, None], rgb("#565c6a"), c); c = lerp(c, TT, .8 * g(ax - .0044, .0009) * dp); c = lerp(c, TT, .5 * g(ax - .0300, .0009) * dp * (y < .93))
        # garis toska di pinggang: depan dan belakang
        xl = np.where(dp, np.interp(y, [.77, .830, .880, .925], [.0560, .0600, .0690, .0800]), np.interp(y, [.77, .830, .880, .925], [.0420, .0460, .0560, .0660])); c, pj = nyala(c, pj, np.where((y < .925) & (y > .70), (ax - xl) * .96, 9.0), .0017, .5)
        for n, s, a, j, il in ruas_lengan(P):
            fa = np.sin(a * 3 + s * 44 + 1.4 * np.sin(s * 60)); wn = lipat_kain(np.tile(NL, (len(P), 1)), fa, .76, 1.18); dk = np.cos(a - 1.5) < -.2; wn = np.where((dk & (s < .24))[:, None], lipat_kain(np.tile(DK, (len(P), 1)), fa, .76, 1.15), wn); wn = lerp(wn, TT, .6 * g(np.where(s < .24, (np.cos(a - 1.5) + .2) * .045, 9), .0011)); rs = (s > .176) & (s < .236); k2 = ((s - .176) / .0120) % 1; wn = lerp(wn, TT, .6 * g(np.minimum(k2, 1 - k2) * .0120, .0011) * rs * (np.cos(a - 1.5) > -.1)); wn = lerp(wn, TT, .7 * g(s - .305, .0012))
            pa = np.zeros_like(wn); a3 = (a - .98) * .047
            for s0, s1 in ((.085, .142), (.178, .222)): wn, pa = nyala_isi(wn, pa, np.maximum(np.abs(a3 - .10 * (s - s0)) - .0020, np.maximum(s0 - s, s - s1)), .5)
            a3 = (np.abs(a) - 2.2) * .047
            for s0, s1 in ((.090, .140), (.178, .215)): wn, pa = nyala_isi(wn, pa, np.where(a < 0, np.maximum(np.abs(a3) - .0020, np.maximum(s0 - s, s - s1)), 9.0), .5)
            m = il & (s > .006); c = np.where(m[:, None], wn, c); pj = np.where(m[:, None], pa, pj)
        return c, pj
    def leher_c(P, N, b): u, v = b["uvp"].T; v = v % 2; c = np.tile(DK * .96, (len(P), 1)) * (1.12 - .2 * v)[:, None]; pj = np.zeros_like(c); a = np.abs(u) * math.pi; c = lerp(c, TT, .8 * g(np.where(v < .98, a * .05, 9), .0010)); return nyala(c, pj, np.where((v > .05) & (v < .99), (a - .30 - .16 * (1 - v)) * .050, 9.0), .0017, .42)
    def celana_c(P, N, b):
        x, y, z = P.T; sd = np.sign(x); u = np.abs(x) - LP; a = np.arctan2(u, z); f = np.sin(4 * a + 15 * y + 1.2 * np.sin(20 * y)); tl = lambda w, k=.5: lipat_kain(np.tile(w, (len(P), 1)), f, .78, 1.16, k); c = tl(NL * .96); pj = np.zeros_like(c); dp = z > 0; GS = rgb("#6a7080")
        # jahitan: lipit depan, garis saku abu, tutup resleting, panel bokong
        c = lerp(c, TT, .55 * g(u - .004, .0010) * dp * (y > .49) * (y < .70)); c = lerp(c, TT, .8 * g(x, .0011) * (y > .655)); fl = dp & (y > .700); c = lerp(c, TT, .75 * g(H(x, y - .760, .0090, .0420, .009), .0010) * fl)
        ys = .700 + .85 * (np.abs(x) - .060); c = lerp(c, GS, .75 * g(y - ys, .0013) * dp * (np.abs(x) > .060) * (np.abs(x) < .125)); q = (a - 1.02 - 2.2 * np.maximum(0, .60 - y)) * .066; c = lerp(c, GS, .65 * g(np.where(dp & (y > .52) & (y < .700), q, 9), .0012))
        yb = .742 - .10 * np.abs(np.abs(x) - .066); c = lerp(c, GS, .6 * g(np.where(~dp & (np.abs(x) > .020), y - yb, 9), .0012)); c = lerp(c, TT, .55 * g(np.where(~dp, u - .012, 9), .0010) * (y < .69) * (y > .46))
        # belakang lutut berlipit gelap dengan dua garis menyala
        ab = np.abs(np.abs(a) - math.pi) * .055; kn = (ab < .062) & (y < .452) & (y > .352); c = np.where(kn[:, None], tl(rgb("#22252d"), .4), c); q = ((y + .10 * ab) / .0160) % 1; c = lerp(c, rgb("#0e1014"), .7 * g(np.minimum(q, 1 - q) * .016, .0016) * kn); kp = H(ab, y - .402, .062, .050, .014); c = lerp(c, TT, .8 * g(kp, .0013)); k = np.maximum(np.minimum(np.abs(y - .470 + .20 * ab), np.abs(y - .336 - .20 * ab)) - .0018, ab - .030); c, pj = nyala_isi(c, pj, k)
        # garis toska di sisi luar betis
        xl = (a - 1.05 + 1.1 * np.maximum(0, .262 - y)) * .052; c, pj = nyala(c, pj, np.where((y < .338) & (y > .222), xl, 9.0), .0017, .5); c = lerp(c, TT, .5 * g((a - 1.75) * .052, .0010) * (y < .44)); return c, pj
    def rompi_c(P, N, b):
        x, y, z = P.T; th = np.arctan2(x, z); ax = np.abs(x); dp = z > 0; W1 = rgb(PT); c = lipat_kain(np.tile(W1, (len(P), 1)), np.sin(5 * np.abs(th) + 24 * y + 1.4 * np.sin(24 * y)), .88, 1.06, .5); c = lerp(c, PB, .45 * sst(-(y - .955 - .05 * np.cos(th * 3)), 0, .004) * (y > .90))
        e = .1070 - ax + .55 * np.maximum(0, 1.000 - y); c = np.where(((e > -.0085) & (y > .97))[:, None], W1 * 1.06, c); c = lerp(c, TT, .7 * g(e + .0090, .0010) * (y > .965)); ys = np.where(dp, 1.075 + .30 * (ax - .07), 1.066 + .05 * ax); c = lerp(c, TT, .6 * g(y - ys, .0010) * (ax > .052)); c = lerp(c, TT, .5 * g(y - (1.000 - .35 * (ax - .06)), .0010) * dp * (ax > .066)); c = lerp(c, TT, .55 * g(ax - np.interp(y, [.90, .96, 1.02, 1.09], [.082, .096, .078, .076]), .0010) * ~dp * (y > .90)); d = ax - xv(y); c = lerp(c, TT, .6 * g(np.where(dp, d - .0095, 9), .0010)); return lerp(c, W1 * .72, .5 * sst(-y, -.905, -.890))
    def kelim_c(P, N, b): v = b["uvp"][:, 1]; return lerp(np.tile(rgb(PT) * .98, (len(P), 1)), TT, .55 * g((np.abs(v) - .62) * .008, .0008))
    def kerah_c(P, N, b):
        u, v = b["uvp"].T; v = v % 2; hw, hh = b["uk"]; t = math.pi + u * (math.pi - .78); dl = (N[:, 0] * np.sin(t) + N[:, 2] * np.cos(t)) < 0; d = np.minimum((1 - np.abs(u)) * hw, v * hh); lr_ = np.tile(rgb(PT) * 1.03, (len(P), 1)) * (1.08 - .16 * v)[:, None]; lr_ = lerp(lr_, TT, .6 * g(d - .0080, .0010)); lr_ = lerp(lr_, TT, .5 * g(v * hh - .060, .0010)); dm = ramp(np.clip(v, 0, 1), [(0, "#3f858c"), (.55, "#2f6f78"), (1, "#234f58")]); dm = lerp(dm, TT, .7 * g(d - .0060, .0011)); return np.where(dl[:, None], dm, lr_)
    def kain_toska(P, k=.75): x, y, z = P.T; return rgb("#3a5a63") * (1 - .05 * (np.sin((x + y) * 900) > .3))[:, None]
    def jubah_c(P, N, b):
        u, v = b["uvp"].T; bk = v > 1.5; v = v % 2; lp = np.sin(u * TAU * 2.5 + .6 + .7 * v); c = kain_toska(P) * (1 + .10 * lp * (.3 + .7 * v) - .10 * (lp < -.55) * sst(v, .1, .5))[:, None] * (1.06 - .10 * v)[:, None]; dl = lerp(c * .70, rgb("#243a42"), .35); c = np.where(bk[:, None], dl, c); d = np.minimum(np.minimum(u, 1 - u) * .32, (1 - v) * .62); c = np.where((d < .0070)[:, None], c * .78, c); return lerp(c, TT, .7 * g(d - .0074, .0011))
    def mantel_c(P, N, b): u, v = b["uvp"].T; v = v % 2; lp = np.sin(u * TAU * 2.6 + .8 + 1.2 * v); c = kain_toska(P) * (1.06 + .09 * lp * v - .10 * (lp < -.6) * v)[:, None]; d = np.minimum(np.minimum(u, 1 - u) * .42, (1 - v) * .20); c = np.where((d < .0070)[:, None], c * .80, c); return lerp(c, TT, .7 * g(d - .0074, .0011))
    def putih(pola=None, tepi=.0042, w=PT): return cat_pelat(w, None, None, tepi, .50, pola)
    def layar(isi):
        def f(P, N, b):
            u, v = b["uvp"].T; v = v % 2; hw, hh = b["uk"]; X_, Y_ = u * hw, v * hh; c = putih(None, .0044)(P, N, b); pj = np.zeros_like(c); X2 = X_ + .004; c = lerp(c, PB * 1.02, .75 * sst(np.abs(X_) - .036 + .10 * Y_, 0, .003)); c = lerp(c, TT, .6 * g(np.abs(X_) - .036 + .10 * Y_, .0010)); k0 = H(X2, Y_ - .0240, .0068, .0078, .003); c = np.where((k0 < .0030)[:, None], PB * .9, c); c = lerp(c, TT, .8 * g(k0 - .0030, .0010)); c, pj = nyala_isi(c, pj, k0)
            if not isi:
                k = H(X2, Y_ - .090, .0026, .0440, .002); c, pj = nyala_isi(c, pj, k); kb = np.hypot(X2 + .0200, Y_ - .046) - .0044; c = lerp(c, TT, .85 * g(kb, .0011)); c = lerp(c, TT, .8 * g(np.hypot(X2 + .0200, Y_ - .046) - .0016, .0009)); return c, pj
            w_ = np.interp(Y_, [.046, .054, .066, .126, .136], [.0080, .0135, .0150, .0120, .0070]); k = np.maximum(np.abs(X2) - w_, np.abs(Y_ - .0910) - .0450); c = np.where((k < .0034)[:, None], PB * .78, c); c = lerp(c, TT, .8 * g(k - .0034, .0010)); m = k < 0; sc = ramp(np.clip((Y_ - .046) / .09, 0, 1), [(0, "#3fb6c6"), (.5, "#57cfdb"), (1, "#3aa6b8")]); c = np.where(m[:, None], sc, c); pj = np.where(m[:, None], sc * .42, pj); WT = rgb("#d8fbff")
            def putihkan(q, r=.0009, kk=.8): nonlocal c, pj; t = np.clip(1.4 - np.abs(q) / r, 0, 1) * m * kk; c = lerp(c, WT, t); pj = pj + (t * .35)[:, None] * WT
            for y0 in (.0730, .1020): putihkan(H(X2, Y_ - y0, .0060, .0060, .002)); putihkan(np.where(H(X2, Y_ - y0, .0024, .0024, .001) < 0, 0, 9))
            putihkan(np.where(np.abs(X2) < .0070, Y_ - .0875, 9)); putihkan(np.where((np.abs(X2 + .002) < .0055) & (np.abs(Y_ - .1180) < .006), ((Y_ / .0034) % 1 - .5) * .0034, 9), .0006); putihkan(np.where(np.abs(X2) < .0055, Y_ - .0590, 9), .0008); c = lerp(c, TT, .8 * g(k, .0010)); return c, pj
        return f
    def bot_(P, N, b): x, y, z = P.T; sd = sd_kaki(P); u = x - sd * LP; c = lipat_kain(np.tile(rgb("#383f49"), (len(P), 1)), np.sin(y * 140 + 30 * z) * np.exp(-((y - .110) / .03) ** 2), .70, 1.25); k = np.maximum(np.abs(u) - .021, np.abs(z - .052) - .013); c = lerp(c, TT, .75 * g(k, .0011) * (y < .11)); return lerp(c, TT, .7 * g(z + .030 - .25 * (y - .05), .0012) * (y < .12))
    def sarung_s(P, N, b): R, c0 = b["lokal"]; q = (P - c0) @ R; a_, h, _ = b["uk"]; c = np.tile(rgb("#45474a"), (len(P), 1)) * (1.0 + .14 * q[:, 1] / h + .05 * np.sin(P @ A(120, 90, 140)))[:, None]; d = np.minimum(a_ - np.abs(q[:, 0]), h - np.abs(q[:, 1])); return lerp(c, rgb("#22242a"), .7 * g(d - .0060, .0011))
    def bantal(P, N, b): R, c0 = b["lokal"]; q = (P - c0) @ R; c = np.tile(rgb("#4a4c4d"), (len(P), 1)) * (1.05 + 3 * q[:, 1])[:, None]; f = (q[:, 1] / .0125) % 1; return lerp(c, rgb("#26282c"), .75 * g(np.minimum(f, 1 - f) * .0125, .0012) * (np.abs(q[:, 0]) < .0125))
    def rits(P, N, b): f = (P[:, 1] / .0052) % 1; return np.where((f < .5)[:, None], rgb("#9aa0a8"), rgb("#4c525b"))
    def bahu_p(c, u, v, X_, Y_, d): e = np.maximum(np.abs(X_) - .034 - .10 * Y_, .030 - Y_); c = lerp(c, rgb(AB) * 1.14, .7 * sst(-e, 0, .003) * (Y_ < .088)); c = lerp(c, TT, .55 * g(np.where(Y_ < .089, e, 9), .0010)); return lerp(c, TT, .6 * g(Y_ - .088, .0010))
    def punggung_p(c, u, v, X_, Y_, d): k = np.abs(X_) - .020 - .42 * (Y_ - .010); c = lerp(c, rgb(AB) * 1.12, .7 * sst(-k, 0, .003)); c = lerp(c, TT, .6 * g(k, .0011)); kb = np.hypot(np.abs(X_) - .050, Y_ - .026) - .0035; return lerp(c, TT, .8 * g(kb, .0010))
    def lutut_p(c, u, v, X_, Y_, d): e = np.abs(u) - .42 - .20 * np.abs(2 * v - 1); c = lerp(c, rgb(AG) * 1.0, .80 * sst(e, 0, .06)); c = lerp(c, TT, .6 * g(e * .05, .0010)); return lerp(c, TT, .5 * g(np.where(np.abs(u) < .42, Y_ - .052 - .3 * np.abs(X_), 9), .0009))
    def kantong_p(P, N, b): c = cat_pelat("#3e4351", None, None, .0045, .5)(P, N, b); u, v = b["uvp"].T; v = v % 2; hw, hh = b["uk"]; X_, Y_ = u * hw, v * hh; pj = np.zeros_like(c); c, pj = nyala_isi(c, pj, H(X_, Y_ - .0150, .0120, .0026, .0015)); return lerp(c, TT, .7 * g(Y_ - .026 - .10 * np.abs(X_), .0010)), pj
    def bot_c(P, N, b):
        x, y, z = P.T; sd = sd_kaki(P); u = x - sd * LP; c = lipat_kain(bot_(P, N, b) * .0 + np.tile(rgb("#30343e"), (len(P), 1)), np.sin(y * 120 + 30 * z), .80, 1.18); pj = np.zeros_like(c); m = (z > .006) & (np.abs(u) < .0150) & (y > .060); q = ((y + .35 * np.abs(u)) / .0165) % 1; c = np.where(m[:, None], rgb("#252831"), c); c = np.where((m & (np.abs(q - .5) < .16))[:, None], rgb("#4b515e"), c); c = lerp(c, TT, .8 * g(np.where((z > .006) & (y > .060), np.abs(u) - .0160, 9), .0011))
        q = (z + .016 - .30 * (y - .05)); return nyala(c, pj, np.where((y < .120) & (y > .046) & (np.abs(u) > .012), q, 9.0), .0024, .5)
    def gelang_c(P, N, b): return cat_baja("#3e4351", .12)(P, N, b)
    for n, f in dict(baju=baju_c, leher_baju=leher_c, celana=celana_c, rompi=rompi_c, putih_kelim=kelim_c, kerah=kerah_c, jubah=jubah_c, mantel_bahu=mantel_c, toska_nyala=toska, putih_saku=cat_kulit(PT), pelat_bahu=cat_pelat(AB, None, None, .0048, .5, bahu_p), pelat_punggung=cat_pelat(AB, None, None, .0046, .5, punggung_p), pelat_punggung2=cat_pelat("#5a5e66", None, None, .0040, .5), pelat_gelap=cat_pelat(AG, None, None, .0040, .5), kantong_lengan=kantong_p, pelat_siku=cat_pelat("#4c5057", None, None, .0070, .5), layar_kiri=layar(True), layar_kanan=layar(False), gelang_nila=gelang_c, pelat_tangan=cat_pelat("#4a4e57", None, None, .0040, .5), lutut=cat_pelat(AB, None, None, .0038, .5, lutut_p), pelat_kering=cat_pelat("#4a4e55", None, None, .0042, .5), panel_nila=cat_pelat("#3e4351", None, None, .0040, .5), bot=bot_c, sol=cat_sol("#383c44", "#1b1e24"), manset_bot=cat_kulit("#3e4351"), tali_bot=cat_kulit("#3a3f4a"), ujung_bot=cat_pelat("#454a55", None, None, .0036, .5), tali=cat_kulit("#414347"), harnes=cat_kulit("#3a3c41"), sabuk=cat_kulit("#47494c"), sabuk_pelat=cat_kulit("#424448"), kulit_kantong=cat_kulit("#3f4145"), klip=cat_klip("#656d78", "#3a3f48"), bantalan=bantal, pelat_paha=cat_pelat("#3f4249", None, None, .0060, .5), sarung_senjata=sarung_s, ritsleting=rits, tangan=cat_tangan(KULIT, .50, "#2b2e35")).items(): cat_fungsi(n, f)

def pinggang_ramping(k=.13, yc=.888, l=.062):
    """pinggang dikecilkan sesudah semua lapisan dan benda di sabuk terpasang, jadi tidak ada yang melayang"""
    ib = [IX["badan"], IX["pinggul"]]
    for b in TK.B:
        V, W = b["V"], lebarkan(b["W"]); w = W[:, ib].sum(1) * (np.abs(V[:, 0]) < .22); e = np.exp(-((V[:, 1] - yc) / l) ** 2) * w; V = V.copy(); V[:, 0] *= 1 - k * e; V[:, 2] = .006 + (V[:, 2] - .006) * (1 - k * .62 * e); b["V"] = V
def kepala_(): kulit(); rambut_kaiya(); mikrofon()
def bentuk():
    warna(); kepala_(); baju(); rompi(); zirah_punggung(); tali_(); radio(); bahu_(); jubah_(); sarung_(); sabuk_(); paha_(); kaki_(); tangan(warna="tangan"); pinggang_ramping()

try: from jurus import gerak, EFEK_SENDIRI
except ImportError:
    def gerak(): klip_siap("Diam", "Jalan", "Lari")
