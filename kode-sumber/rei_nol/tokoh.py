# Rei Nol (零, nol) - mekanik pengembara: jas panjang hijau berkelepak cokelat dan berlis emas, rompi kulit, syal zaitun sobek, ikat pinggang bersilang, kantong, tabung ramuan, jam saku, sarung lengan mesin kuningan di tangan kanan, celana gelap berpelindung lutut, bot berlipat. Pakaian dari gambar turnaround; kepala rancangan sendiri: rambut hitam jelaga disisir ke belakang dengan pelipis cepak dan seuntai tembaga, mata biru baja.
from baju_tempur import *
NAMA = "Rei Nol"; VERSI = "1.0"
UKURAN = dict(tinggi=1.70, kepala=.850, kaki=1.20, badan=1.04, lengan=1.10, bahu=1.04, pinggul=1.00)
EFEK = dict(utama="#ffae3c", terang="#fff1cf", kedua="#4fbf8a", percik="#ffd27a", inti="#ffffff")
KULIT = "#efc4a0"; rad = math.radians; g_ = garis_tipis; KN_, KR_ = "kanan", "kiri"

# ================================================================= rambut: pelipis cepak, atas disisir ke belakang, seuntai jatuh ke dahi
BLH = 30; CR_ = A(0, 1.366, -.010); nk_ = lambda V: -.10 * sst(np.linalg.norm((V - CR_) * A(1, .94, .94), axis=1), .1430, .1760)
def rambut_rei():
    """potongan pendek berlapis: belahan di kiri, poni tebal tersapu ke kanan dengan seuntai tembaga, belakang berlapis runcing"""
    rambut_dasar((30, 22, 4, -10, -34, -46)); g = np.random.default_rng(71); j = lambda k=1.0: g.uniform(-1, 1) * k; tengkuk(1.248, 11, 1.00, .009, 23, 100, 260)
    for i, az in enumerate(np.linspace(92, 268, 10)): duri(az + j(4), 30, -2 + j(5), .046 + j(.006), -.42, .96, .25 * j(), 0, .000, .46)
    for i, az in enumerate(np.linspace(80, 280, 10)): duri(az + j(4), 50, 16 + j(5), .054 + j(.008), -.26, 1.06, .28 * j(), 0, .005, .50)
    for i, az in enumerate(np.linspace(66, 294, 9)): duri(az + j(5), 70, 36 + j(5), .058 + j(.008), -.04, 1.10, .26 * j(), 0, .010, .52)
    for i, az in enumerate((70, 112, 150, 188, 226, 268)): duri(az + j(6), 88, 58 + j(5), .058 + j(.008), .16, 1.04, .24 * j(), 0, .014, .50)
    # atas depan: gumpalan besar dari belahan melintasi ubun-ubun ke kanan
    for az0, az1, e1, w, up in ((20, -58, 46, .0225, .016), (26, -84, 44, .0230, .018), (40, -118, 50, .0230, .016)): rambut("rambut_ats", [bl(BLH + 4, 66, .010), bl(BLH - 14, 78, .018 + up * .6), bl(az1 * .55, 76, .020 + up), bl(az1 * .85, 62, .021 + up), bl(az1, e1, .020 + up * .7), bl(az1 * 1.06, e1 - 18, .024)], [.008, w * .85, w * 1.10, w * 1.10, w * .76, .0005], [.005, .010, .013, .013, .009, .0005], 22, bobot_=kep)
    L_ = [(-74, -82, -.1010, 1.306, .0150, -.004, .002), (-61, -70, -.0985, 1.312, .0175, -.008, .006), (-47, -58, -.0910, 1.322, .0195, -.016, .002), (-32, -43, -.0720, 1.326, .0200, -.018, .008), (-16, -26, -.0480, 1.338, .0200, -.020, .003), (1, -9, -.0230, 1.336, .0195, -.020, .009), (17, 8, .0020, 1.354, .0170, -.018, .004)]
    poni_runcing(L_, pusat=BLH - 2, pilin=.42, tipis=1.05); poni_runcing([(41, 50, .0720, 1.366, .0165, .018, .004), (53, 62, .0900, 1.346, .0175, .010, .008), (65, 74, .1000, 1.318, .0150, .003, .002)], pusat=BLH + 3, pilin=.42, tipis=1.0)
    z = lambda x, y, o=.010: z_poni(x, y) + o
    rambut("untai", [bl(BLH - 12, 72, .020), bl(-2, 58, .0260), bl(-24, 43, .0270), (-.0560, 1.386, z(-.056, 1.386, .0200)), (-.0660, 1.352, z(-.066, 1.352, .0140)), (-.0560, 1.3180, z(-.056, 1.318, .0090))], [.004, .0105, .0125, .0120, .0078, .0005], [.003, .007, .008, .007, .005, .0005], 26, bobot_=kep); TK.B[-1].update(warna="untai_tembaga", tex="kain", uv=None)
    for s in (-1, 1): rambut("rambut_smp", [bl(s * 72, 26, .006), bl(s * 78, 8, .0085), (s * .1150, 1.328, .016), (s * .1100, 1.286, .026), (s * .1020, 1.2560, .036)], [.007, .0125, .0120, .0085, .0005], [.003, .006, .006, .004, .0005], 15, bobot_=kep)
def hiasan_kepala():
    """jepit roda gigi di pelipis kiri (dari gambar), satu anting kuningan kecil"""
    p = bl(57, 27, .0520); o = nrm(luar(p) + A(.15, .15, .05)); R = arah(o)
    def gigi_(c, r, n, t, lg): J = putar_jaring([(lg, -t), (r * .84, -t), (r * .86, 0), (r * .84, t), (lg, t)], c, 28, R); return gabung(J, *[elip_jaring(c + R @ A(cos(a), 0, sin(a)) * r * .92, (r * .13, t * 1.0, r * .13), R, 5, 8) for a in np.linspace(0, TAU, n, endpoint=False)], *[pipa([c + R @ A(cos(a), 0, sin(a)) * lg, c + R @ A(cos(a), 0, sin(a)) * .002], t * .7, 4, 5) for a in np.linspace(0, TAU, 5, endpoint=False)], putar_jaring([(0, -t), (r * .26, -t), (r * .26, t * 1.5), (0, t * 1.8)], c, 14, R))
    jaring("jepit", gigi_(p, .0215, 12, .0026, .0125), "kepala", "kuningan", 42, garis=.0009); q = p + np.cross(nrm(np.cross(o, A(0, 1, 0))), o) * -.020 + nrm(np.cross(A(0, 1, 0), o)) * .024; R = arah(luar(q)); jaring("jepit", gigi_(q, .0120, 9, .0022, .0066), "kepala", "kuningan_tua", 42, garis=.0008)
    jaring("anting", cin(A(.1068, 1.2770, -.0080), .0054, ry(80), .0014, 14), "kepala", "kuningan", garis=.0006)

# ================================================================= bentuk jas
HEM = lambda th: np.interp(np.abs(th), [0, .70, 1.05, 1.6, 2.5, 3.15], [.262, .262, .276, .318, .346, .350])
sudut = lambda P: np.arctan2(P[..., 0], P[..., 2] + .004)
hem_j = lambda P: HEM(sudut(P))
xb = lambda y: np.interp(y, [.262, .40, .55, .70, .80, .86, .95, 1.06, 1.14], [.252, .210, .168, .130, .106, .094, .083, .070, .060])
def d_buka(P): return mx(np.abs(P[..., 0]) - xb(P[..., 1]), -P[..., 2])
def d_belah(P): return mx(np.abs(P[..., 0]) - np.interp(P[..., 1], [.34, .60], [.030, -.002]), P[..., 2], P[..., 1] - .600)
PRJ = [(1.175, .052, .062, -.014), (1.14, .094, .086, -.010), (1.10, .124, .104, -.004), (1.04, .132, .114, .004), (.97, .124, .109, .006), (.90, .119, .105, .007), (.84, .122, .107, .006), (.80, .132, .117, .003), (.70, .160, .144, .0), (.60, .188, .172, -.004), (.45, .230, .214, -.010), (.28, .278, .264, -.016), (.20, .298, .284, -.018)]
SJ = {"kanan": .098, "kiri": .205}
bdJ = kerucut([(y, a + .016, b + .016, z) for y, a, b, z in PRJ]).atau(dada_(False, .016), .02).atau(kapsul((0, 1.120, -.006), (-.110, 1.092, -.004), .060), .03).atau(kapsul((0, 1.120, -.006), (.110, 1.092, -.004), .060), .03)
lgJ = lambda sd: lengan_bentuk(sd, .26, .0605, .0585, .022)
def gel(P): th = sudut(P); y = P[..., 1]; return .0080 * sst(-y, -.76, -.38) * (np.sin(6 * th + 1.1) + .45 * np.sin(11 * th)) * (np.abs(P[..., 0]) < .34)
f0J = bdJ.atau(lgJ(1), .015).atau(lgJ(-1), .015); JB = Bentuk(lambda P: f0J(P) - gel(P), f0J.lo - .012, f0J.hi + .012)
FR = dada_(False, .0120).atau(kerucut([(1.06, .124, .108, .006), (.97, .122, .1065, .007), (.90, .119, .1040, .008), (.84, .122, .107, .007), (.78, .130, .1140, .004), (.74, .132, .1150, .002)]), .02)           # rompi
FSB = FR.atau(bdJ, .004)                                                   # alas ikat pinggang: rompi dan jas
s_ = lambda P, n: (P - SENDI[n][0]) @ ARAH[n]; jr_ = lambda P, n: np.linalg.norm(np.cross(P - SENDI[n][0], ARAH[n]), axis=-1); WJ = lambda V: w_jubah(V, lgJ, bdJ, ketiak=.022)
def jas():
    pt = [d_buka, lambda P: P[..., 1] - hem_j(P), d_belah, lambda P: mx(np.hypot(P[..., 0] / 1.1, P[..., 2] + .012) - .066, 1.09 - P[..., 1]), lambda P: 1.150 + .022 * sst(-P[..., 2], -.02, .05) + .10 * sst(np.abs(P[..., 0]), .072, .095) - P[..., 1]] + [lambda P, n=n: mx(SJ[n] - s_(P, n), jr_(P, n) - .092) for n, sd in SISI]
    r = kain_tipis("jas", JB, pt, lambda V: turun_kain(V, WJ(V)), "jas", "jas_dalam", rapat=2.0); buang_ketiak(r[1], .104); sembunyikan(JB, d_buka, ("rompi", "kemeja", "atasan"))
    # lis emas di tepi bukaan dan ujung bawah
    for sd in (-1, 1):
        Q = [A(sd * (xb(y) + .0006), y, permukaan_z(JB, sd * (xb(y) + .0020), y) - .0022) for y in np.linspace(1.085, .270, 46)]; jaring("lis_jas", pipa(Q, .0042, 70, 7, halus=False, pipih=.7), lambda V: turun_kain(V, WJ(V)), "emas_lis", garis=.0009)
def kelepak_kerah():
    """kelepak lebar cokelat berlis emas dan kerah tinggi melebar"""
    W = BADAN
    for sd in (-1, 1):
        def kl(u, v, sd=sd):
            y = 1.150 - .176 * v; x0 = xb(y) - .002; lb = float(np.interp(v, [0, .10, .30, .36, .62, 1], [.030, .046, .0600, .0620, .0410, .0020])); x = x0 + lb * (u + 1) / 2; dy = .022 * ((u + 1) / 2) * (1 - v) * (v > -.1); y2 = y + dy * float(np.interp(v, [0, .3, .5], [0, 1, .2])); z = permukaan_z(JB, min(x, .124), y2); return A(sd * x, y2, z + .0060 + .0050 * math.sin(math.pi * min(1, (u + 1) / 2 + .15)) * (1 - v)), nrm(A(sd * (.25 + .9 * (u + 1) / 2), .18, 1))
        papan("kelepak", kl, 17, 23, .0060, W, "kelepak", 60, uk=(.036, .176), garis=.0016, rapat=2.2)
        p, o = kl(.42, .40); jaring("kancing", putar_jaring([(0, -.003), (.0074, -.003), (.0078, .0008), (.0060, .0028), (0, .0036)], p + o * .0040, 16, arah(o)), W, "kuningan", 45, garis=.0008)
    def kr(u, v):
        k = abs(u); t2 = math.pi + u * (math.pi - .62); ft = .5 + .5 * cos(t2); dp = float(sst(k, .55, 1)); yt = 1.246 - .052 * ft ** 1.2; yb = 1.140 - .010 * ft; w = (1 - v); ax = .0740 + .0230 * w ** 1.2 + .0420 * dp * w ** 1.1; az = .0700 + .0260 * w ** 1.2 + .0060 * dp * w; return A(ax * sin(t2), yt + (yb - yt) * v, -.010 + az * cos(t2) + .004 * ft), nrm(A(sin(t2), -.35 * w, cos(t2)))
    papan("kerah", kr, 65, 13, .0072, lambda V: campur(BADAN(V), satu(len(V), "kepala"), .10 * sst(V[:, 1], 1.15, 1.22)), "kerah", 60, uk=(.235, .104), garis=.0017, rapat=2.2)
def pundak():
    """lidah bahu, pelindung bahu kanan dari kulit dan kuningan"""
    for sd in (-1, 1):
        if sd > 0:
            def ep(u, v, sd=sd): x = sd * (.074 + .066 * v); z = u * .0155 * (1 - .15 * v) - .004; p = keluarkan(A(x, 1.150 - .030 * v, z), JB, .0050); return p, nrm(A(sd * .45, 1, 0))
            papan("lidah_bahu", ep, 7, 13, .0052, lambda V: campur(BADAN(V), satu(len(V), "bahu_kiri"), np.full(len(V), .55)), "lidah_bahu", 50, uk=(.0155, .066), garis=.0013, rapat=2.0); p, o = ep(0, .84); jaring("kancing", putar_jaring([(0, -.002), (.0056, -.002), (.0058, .0010), (0, .0030)], p + o * .003, 12, arah(o)), lambda V: satu(len(V), "bahu_kiri"), "kuningan", 45, garis=.0007)
    n, sd = KN_, -1; BK, DK, OK_ = SENDI[n][0], ARAH[n], NORM[n]; t = tulang(f"zirah_bahu_{n}", f"bahu_{n}", BK); TK.KAKU.add(t); W = lambda V: campur(satu(len(V), t), satu(len(V), f"lengan_atas_{n}"), .80 * sst((V - BK) @ DK, .00, .10)); FBH = JB
    def cap(u, v): k = abs(u); a = u * 1.38; q = OK_ * cos(a) + Z_ * sin(a); s = (.098 - .030 * k ** 2 + .010 * sin(3.1 * u)) * v - .020; e = BK + DK * s + q * (.0720 - .0020 * v); pk = A(sd * (.096 + .004 * k), 1.158 - .030 * k ** 1.8, .060 * u - .004); h_ = float(sst(v, 0, .55)); return keluarkan(pk * (1 - h_) + e * h_, FBH, .0080), nrm(q * (.4 + .6 * v) + A(0, 1 - v, .2 * u))
    papan("pelindung_bahu", cap, 25, 15, .0080, W, "pelat_kulit", 60, garis=.0017, uk=(.082, .112), rapat=2.4)
    def cap2(u, v): k = abs(u); a = u * 1.02; q = OK_ * cos(a) + Z_ * sin(a); s = .020 + .096 * v - .018 * k ** 2 * v; return BK + DK * s + q * (.0765 + .0040 * (1 - u * u) - .0035 * v), nrm(q + DK * .15)
    papan("pelindung_bahu", cap2, 19, 11, .0070, W, "pelat_kuning", 60, garis=.0016, uk=(.066, .096), rapat=2.2)

# ================================================================= kemeja, rompi, syal
def kemeja_rompi():
    atasan("kemeja", perempuan=False, longgar=.0070, lengan=.060, leher="v", y_bawah=1.020); buang(TK.B[-1], TK.B[-1]["V"][TK.B[-1]["T"]].mean(1)[:, 1] < 1.022)
    pt = [lambda P: P[..., 1] - (.765 - .040 * np.exp(-((np.abs(P[..., 0]) - .046) / .020) ** 2) * (P[..., 2] > 0)), lambda P: mx(np.abs(P[..., 0]) - np.interp(P[..., 1], [1.030, 1.135], [.0004, .046]), -P[..., 2], 1.030 - P[..., 1]), lambda P: mx(np.hypot(P[..., 0] / 1.1, P[..., 2] + .012) - .064, 1.09 - P[..., 1]), lambda P: .104 - np.abs(P[..., 0]) + .5 * np.maximum(0, .99 - P[..., 1]), lambda P: 1.160 - P[..., 1]]
    a, d = kain_tipis("rompi", FR, pt, lambda V: w_rok_baju(V, .82, .70, .8), "rompi", "rompi_dalam", rapat=1.9, tebal=.0060)
    for i, y in enumerate((1.006, .955, .904)): z = permukaan_z(FR, .0, y); jaring("kancing", putar_jaring([(0, -.003), (.0078, -.003), (.0082, .0008), (.0066, .0026), (.0040, .0014), (0, .0022)], A(.0, y, z + .0024), 16, arah(nrm(A(0, .05, 1)))), BADAN, "kuningan", 45, garis=.0009)
def syal_():
    """syal zaitun: dua lilit longgar di leher, kain segitiga sobek di dada"""
    J = []; a = np.linspace(0, TAU, 52, endpoint=False)
    for q, (y0, rx_, rz_, r, dp) in enumerate(((1.190, .0600, .0580, .0225, .010), (1.166, .0700, .0680, .0260, .022), (1.146, .0770, .0740, .0220, .040))): J.append(pipa(np.stack([np.sin(a) * rx_, y0 - dp * sst(np.cos(a), -.2, 1) + .005 * np.sin(2 * a + q), -.010 + np.cos(a) * rz_ + .010 * sst(np.cos(a), 0, 1)], 1), r * (1 + .07 * np.sin(5 * a + q)), m=10, acuan=lambda p: nrm(A(p[0], .05, p[2] + .01)), tutup=True, pipih=.58))
    W = lambda V: campur(BADAN(V), satu(len(V), "kepala"), .22 * sst(V[:, 1], 1.14, 1.20)); G = gabung(*J); jaring("syal", G, W, "syal", garis=.0015, rapat=1.8)
    F_ = FR.atau(bdJ, .01)
    def sg(u, v):
        k = abs(u); gr = .020 * abs(((u * 3.5 + .3) % 1) - .5) + .012 * abs(((u * 8.3) % 1) - .5); yb = 1.064 + .070 * k ** 1.25 + gr - .012; yt = 1.128 - .004 * k; y = yt + (yb - yt) * v; x = u * (.074 * (1 - v * .28)) + .004 * sin(9 * v); za = .0770 - .030 * (x / .074) ** 2; zb = permukaan_z(FR, x, min(y, 1.100)) + .0125; z = za + (zb - za) * float(sst(v, 0, .45)) + .0050 * sin(7.0 * k + 2.5 * v) * min(1, v * 3) + .0035; return A(x, y, z), nrm(A(u * .5, .15, 1))
    papan("syal_segitiga", sg, 41, 17, .0056, W, "syal_depan", 70, garis=.0014, uk=(.078, .10), rapat=2.0)
def tali_():
    """tali kulit di kedua bahu dengan gesper, turun ke ketiak"""
    F = lambda x, y: (x, y, permukaan_z(JB, x, y) + .003)
    for sd in (-1, 1):
        tali_jalur("tali_bahu", JB, [(sd * .108, 1.120, -.100), (sd * .109, 1.156, -.040), (sd * .110, 1.156, .010), F(sd * .113, 1.108), F(sd * .116, 1.060), F(sd * .122, 1.010), (sd * .140, .970, .030), (sd * .146, .950, -.030)], .0190, .0054, "tali", BADAN, g=.0030, n=44, rapat=1.6, tempel=True)
        p = A(*F(sd * .1130, 1.104)) + A(0, 0, .0105); jaring("gesper", gesper_(p, tegak_(A(sd * .45, .35, 1)) @ rz(sd * 6), .0135, .0110, .0026), BADAN, "kuningan", 50, garis=.0009); p = A(*F(sd * .1160, 1.058)) + A(0, 0, .0080); balok(p, tegak_(A(sd * .65, .05, 1)) @ rz(sd * 12), (.0125, .0046, .0026), BADAN, "tali_tua", .002, "simpai", 150)

# ================================================================= lengan: kiri lipatan putih dan sarung tangan; kanan sarung mesin kuningan
def lengan_kiri_():
    n = KR_; lengan_kulit(.190, sisi=(n,)); tabung_lengan(n, [(.176, .0520), (.179, .0600), (.194, .0640), (.214, .0625), (.226, .0585), (.228, .0480)], "lipatan_lengan", "lipatan_lengan", .0015, 30, rapat=1.8); tabung_lengan(n, [(.212, .0470), (.216, .0585), (.230, .0580), (.240, .0540), (.241, .0450)], "lipatan_lengan", "lipatan_lengan", .0014, 30, rapat=1.8)
    tabung_lengan(n, [(.338, .0300), (.340, .0375), (.352, .0385), (.372, .0360), (.392, .0335), (.396, .0280)], "manset_sarung", "manset_sarung", .0013, 28, rapat=1.6)
def lengan_mesin():
    """sarung lengan mesin: ban kulit, cincin paku, sendi siku beruas, cangkang lengan bawah, dua lampu bara, selang tembaga, tangan kuningan beruas"""
    n = KN_; d, o = ARAH[n], NORM[n]; WA, WB = (lambda V: satu(len(V), f"lengan_atas_{n}")), (lambda V: satu(len(V), f"lengan_bawah_{n}")); w = kaku(n)
    gelang(n, .084, .104, (.0605, .0600), "tali", .0048, .010, "ban_lengan", rapat=1.5); tabung_lengan(n, [(.100, .0420), (.102, .0560), (.108, .0590), (.136, .0575), (.142, .0550), (.144, .0420)], "kuningan_pelat", "cincin_mesin", .0016, 34, rapat=1.9)
    for i in range(8): a = TAU * i / 8 + .2; p, q = di_lengan(n, .122, a, .0588); jaring("paku", elip_jaring(p, (.0042, .0042, .0024), bingkai(q), 5, 8), WA, "kuningan_tua", garis=.0006)
    # inti siku: karet beruas dan dua cakram sendi
    pr = [(.138, .0300)] + [(.140 + .0085 * k, .0455 + .0030 * (k % 2)) for k in range(11)] + [(.236, .0320)]; tabung_lengan(n, pr, "karet", "karet", .0012, 30, rapat=1.5)
    for s in (-1, 1):
        c = SENDI[n][1] + Z_ * s * .0400; R = arah(Z_ * s); jaring("sendi", putar_jaring([(0, -.006), (.0270, -.006), (.0300, -.001), (.0295, .0060), (.0235, .0090), (.0200, .0070), (.0120, .0070), (.0105, .0100), (0, .0110)], c, 26, R), lambda V: campur(WA(V), WB(V), np.full(len(V), .5)), "kuningan", 42, garis=.0013)
        for s0, s1, W in ((.136, .198, WA), (.212, .262, WB)): p0, p1 = (SENDI[n][0] + d * q + Z_ * s * (.0440 if q < .2 else .0430) for q in (s0, s1)); jaring("batang", pipa([p0, p1], .0080, 8, 8, acuan=lambda _: Z_, pipih=.6), W, "kuningan_tua", garis=.0010)
    # cangkang luar lengan bawah, pelat dalam gelap, gelang pergelangan
    r_ = lambda s: float(np.interp(s, [.205, .245, .300, .350, .385], [.0500, .0500, .0455, .0400, .0370])); tabung_lengan(n, [(.226, .0300), (.228, .0425), (.300, .0395), (.372, .0340), (.374, .0270)], "besi_gelap", "pelat_dalam", .0013, 28, rapat=1.6)
    def ck(u, v): k = abs(u); s0 = .204 + .040 * k ** 1.5; s = s0 + (.366 - s0) * v; a = -.10 + u * (1.52 - .42 * sst(v, .35, .70) + .30 * sst(v, .78, .95)); return di_lengan(n, s, a, r_(s) + .0030 + .0040 * (1 - u * u))
    papan("cangkang", ck, 27, 23, .0080, w, "cangkang_mesin", 60, uk=(.070, .162), garis=.0017, rapat=3.0)
    def cb(u, v): s = .232 + .042 * v; return di_lengan(n, s, math.pi - .1 + u * 1.25, r_(s) - .002)
    papan("cangkang", cb, 17, 7, .0070, w, "kuningan_pelat2", 60, uk=(.055, .042), garis=.0015, rapat=1.8); tabung_lengan(n, [(.356, .0300), (.358, .0395), (.366, .0415), (.384, .0400), (.390, .0375), (.391, .0280)], "kuningan_pelat", "gelang_mesin", .0014, 30, rapat=1.8)
    # roda gigi timbul, lampu bara di lengan dan punggung tangan
    p, q = di_lengan(n, .232, .10, .0580); R = arah(q); jaring("roda", gabung(putar_jaring([(.0100, -.002), (.0175, -.002), (.0180, .0025), (.0165, .0036), (.0110, .0036), (.0100, .0020)], p, 24, R), putar_jaring([(0, 0), (.0050, 0), (.0046, .0050), (0, .0056)], p, 12, R), *[elip_jaring(p + R @ A(cos(a), .0010, sin(a)) * .0190, (.0030, .0024, .0030), R, 5, 7) for a in np.linspace(0, TAU, 12, endpoint=False)]), w, "kuningan", 42, garis=.0008)
    for s, a, r, rr in ((.296, .18, .0485, .0115),): p, q = di_lengan(n, s, a, r); jaring("lampu", elip_jaring(p + q * .0045, (rr, rr * 1.35, .0085), np.stack([nrm(np.cross(d, q)), d, q], 1), 9, 16), w, "bara", garis=.0009); jaring("bingkai_lampu", putar_jaring([(rr * .9, -.003), (rr * 1.45, -.003), (rr * 1.5, .0020), (rr * 1.15, .0050), (rr * .95, .0030)], p, 24, arah(q)), w, "kuningan", 42, garis=.0010)
    pelat_tangan(n, "kuningan_pelat2", .050, .96, .20, rapat=1.9); p = SENDI[n][2] + d * .024 + o * .0250; R3 = np.stack([d, Z_, o], 1); jaring("lampu", elip_jaring(p + o * .0030, (.0085, .0085, .0060), np.stack([d, Z_, o], 1), 8, 14), f"tangan_{n}", "bara", garis=.0008); jaring("bingkai_lampu", putar_jaring([(.0070, -.003), (.0120, -.003), (.0124, .0015), (.0095, .0040), (.0080, .0020)], p, 20, arah(o)), f"tangan_{n}", "kuningan", 42, garis=.0008); buku_jari(n, "kuningan", (.0070, .0064, .0058), .0590, .0112, .0118)
    # selang tembaga dari cincin atas ke cangkang
    a0, oa = di_lengan(n, .118, .05, .0600); b0, ob = di_lengan(n, .226, .30, .0560); wadah_selang(a0, oa, .0075, WA, "kuningan"); wadah_selang(b0, ob, .0075, w, "kuningan"); selang("selang", [a0 + oa * .008, a0 + oa * .030 + d * .012, (a0 + b0) / 2 + o * .040, b0 + ob * .028 - d * .010, b0 + ob * .008], .0062, WA, w, "tembaga", 40, ruas=18)

# ================================================================= ikat pinggang, kantong, tabung, jam saku
YA_ = lambda t: .842 - .004 * cos(t)
Y1 = lambda t: .806 - .017 * sin(t) + .003 * cos(2 * t)
Y2 = lambda t: .803 + .017 * sin(t) - .004 * cos(2 * t)
def sabuk_():
    F = FSB; lilit("sabuk", F, YA_, .0320, .0022, .0062, "sabuk", WP, 92, rapat=1.7); lilit("sabuk", F, Y1, .0240, .0020, .0052, "sabuk_tipis", WP, 92, rapat=1.6); lilit("sabuk", F, Y2, .0240, .0062, .0052, "sabuk_tipis", WP, 92, rapat=1.6)
    p, o = titik_lilit(F, 0, YA_(0), .0110); jaring("gesper", gesper_(p, tegak_(o), .0185, .0165, .0032), WP, "kuningan", 50, garis=.0011); balok(p + o * .001 - A(.008, 0, 0), tegak_(o), (.0120, .0020, .0016), WP, "kuningan", .001, "gesper", 120); p, o = titik_lilit(F, -.26, Y2(-.26), .0125); jaring("gesper", gesper_(p, tegak_(o) @ rz(-10), .0140, .0140, .0028), WP, "kuningan", 50, garis=.0010)
    for t in (-.42, .34, .60, 1.9, -1.9, 2.75, -2.75): p, o = titik_lilit(F, t, YA_(t), .0085); balok(p, tegak_(o), (.0060, .0205, .0026), WP, "tali_tua" if abs(t) < 1 else "jas_simpai", .002, "simpai", 200)
    sabuk_kantong(F, lambda t: .806, [(1.18, -.018, (.0270, .0370, .0185)), (-1.22, -.018, (.0260, .0360, .0175)), (2.20, -.016, (.0290, .0370, .0185)), (-2.20, -.016, (.0290, .0370, .0185))], WP, warna="kantong", g=.0125, kancing="kuningan")
    for i, t in enumerate((-.78, -.52)):                                    # dua tabung ramuan
        p, o = titik_lilit(F, t, .800, .0200); jaring("tabung", putar_jaring([(0, -.046), (.0050, -.044), (.0074, -.038), (.0078, -.026), (.0078, .020), (.0070, .024), (0, .024)], p, 16), WP, "kaca_tabung", garis=.0009); jaring("tabung", putar_jaring([(0, .020), (.0088, .020), (.0092, .026), (.0084, .034), (.0050, .037), (0, .038)], p, 16), WP, "perak", 45, garis=.0008); jaring("tabung", putar_jaring([(.0074, -.010), (.0096, -.009), (.0098, .002), (.0074, .003)], p, 16), WP, "tali", 45, garis=.0008)
def jam_saku():
    p0, o = titik_lilit(FSB, .44, .792, .016); q = A(.066, .662, .150); t = tulang("jam_saku", "pinggul", p0, (.006, -.130, .014), 20, 3.0, .9, 50, batas=("badan", -.01, 1)); K = kurva([p0, p0 + A(.001, -.034, .010), q + A(0, .040, -.004), q + A(0, .030, 0)], 22); jaring("rantai", gabung(*[cin(K[i], .0044, ry(70 * (i % 2) + 20), .0013, 10) for i in range(22)]), t, "kuningan", garis=.0006); R = arah(nrm(A(.25, .06, 1))); k = 1.10
    jaring("jam", putar_jaring([(0, -.0060 * k), (.0180 * k, -.0055 * k), (.0225 * k, -.0020 * k), (.0232 * k, .0015), (.0220 * k, .0048), (.0192 * k, .0052), (.0188 * k, .0034), (0, .0034)], q, 30, R), t, "kuningan", 40, garis=.0012, gantung=True); jaring("muka_jam", putar_jaring([(0, .0038), (.0186 * k, .0038), (.0186 * k, .0030)], q, 30, R), t, "muka_jam", garis=0, lokal=(R, q), rapat=2.8, gantung=True); jaring("jam", gabung(cin(q + A(0, .0290, 0), .0052, ry(20), .0016, 12), putar_jaring([(.0040, -.003), (.0046, 0), (.0040, .003)], q + A(0, .0252, 0), 10)), t, "kuningan", garis=.0008)

# ================================================================= celana, pelindung lutut, bot berlipat
CL = bentuk_celana([(.000, .73, 0, .0740), (.006, .60, .002, .0720), (.008, .50, .004, .0680), (.008, .405, .006, .0640), (.009, .335, .000, .0660), (.005, .300, -.003, .0560), (.003, .270, -.004, .0500)], pinggang=((.682, .086, .064, -.002), (.712, .119, .100, .000), (.76, .128, .110, .003), (.82, .1210, .1040, .006), (.86, .1160, .1000, .008), (.895, .113, .098, .009)), gabung_=.012, kerut=((.330, .024, .0046, 120), (.420, .05, .0022, 84), (.660, .05, .0018, 68))); KK = {sd: satu_kaki(CL, sd) for sd in (-1, 1)}
def bawah_():
    pasang_celana(CL, .262, "celana", geser=.005, lubang=(.044, .040), rapat=1.5); sepatu(.285, "bot", "sol", None, longgar=.0075)
    for n, sd in SISI:
        w = lambda V, sd=sd: w_kaki(V, sd); f = bentuk_bot(sd, .285, .0075); c = (sd * LP, -.006); Wl_ = lambda V, n=n: campur(satu(len(V), f"paha_{n}"), satu(len(V), f"betis_{n}"), np.full(len(V), .52))
        def lt(u, v, sd=sd): k = 1 - .40 * abs(2 * v - 1) ** 2.0; a = sd * .05 + u * .78 * k; y = .448 - .092 * v; C = A(sd * LP, y, .002); q = A(sin(a), 0, cos(a)); return C + q * (cari_luar(KK[sd], C, q) + .0030 + .0040 * (1 - u * u) * sin(math.pi * v)), q
        papan("lutut", lt, 17, 15, .0066, Wl_, "lutut", 50, uk=(.046, .092), garis=.0016, rapat=1.9)
        for u, v in ((-.72, .20), (.72, .20), (-.72, .80), (.72, .80)): p, o = lt(u, v); jaring("paku", elip_jaring(p + o * .0035, (.0034, .0034, .0020), bingkai(o), 5, 7), Wl_, "kuningan_tua", garis=.0005)
        # lipatan bot: melebar ke atas, terbelah di depan
        def lp(u, v, f=f, sd=sd): a = u * (math.pi - .16); y = .304 - .060 * v + .010 * (abs(u) > .8) * (abs(u) - .8) * 5 * v; C = A(sd * LP, min(y, .283), -.006); q = A(sin(a + .25 * sd), 0, cos(a + .25 * sd)); return C * A(1, 0, 1) + A(0, y, 0) + q * (cari_luar(f, C, q) + .0060 + .0125 * (1 - v) ** .8), nrm(q + A(0, .25, 0))
        papan("lipatan_bot", lp, 45, 9, .0062, w, "lipatan_bot", 60, uk=(.14, .050), garis=.0016, rapat=1.7); lilit("tali_bot", f, .246, .0110, .0010, .0042, "tali", w, 32, c=c, rapat=1.2)
        pelat_punggung_kaki(sd, f, .026, .050, "tali_kaki", 92, .0034, .0056); mk = muka_bot(sd, f); p, o = mk(.038, 66 * 1, .0100); jaring("gesper", gesper_(p, np.stack([A(0, 0, 1), nrm(np.cross(o, A(0, 0, 1))), o], 1), .0100, .0090, .0022), w, "kuningan", 50, garis=.0008); pelat_tumit(sd, f, "bot_tua", .092, 60, .0026, .0046); pelat_ujung(sd, f, "ujung_bot", .060, 50, 98, .0022, .0036, rapat=1.5)
        q, oq = titik_lilit(f, sd * 1.5, .236, .0070, c); jaring("gesper", gesper_(q, tegak_(oq), .0070, .0085, .0020), w, "kuningan", 50, garis=.0007)
    w = lambda V: w_kaki(V, -1); lilit("tali_paha", KK[-1], .548, .0200, .0016, .0050, "tali", w, 52, c=(-LP, .002), rapat=1.5); q, oq = titik_lilit(KK[-1], .10, .548, .0090, (-LP, .002)); jaring("gesper", gesper_(q, tegak_(oq), .0125, .0120, .0026), w, "kuningan", 50, garis=.0009)

# ================================================================= warna
HJ, HJ2, CK, EM, TT = rgb("#556257"), rgb("#44524a"), rgb("#64483a"), rgb("#a98b55"), rgb("#1a1512")
def roda_lambang(c, X, Y, r, al=.85, w="#c2a35e"):
    """lambang kompas beruji delapan pada bidang X, Y"""
    R_ = np.hypot(X, Y); t = np.arctan2(X, Y); k = np.maximum.reduce([g_(R_ - r, .0016), g_(R_ - r * .84, .0009), g_(R_ - r * .34, .0011), .9 * (R_ < r * .13)]); u = np.abs(((t / TAU * 8) + .5) % 1 - .5) * TAU / 8 * R_; k = np.maximum(k, (R_ > r * .13) * (R_ < r * .84) * np.clip(1.4 - u / .0010, 0, 1)); u4 = np.abs(((t / TAU * 4) + .5) % 1 - .5) * TAU / 4 * R_; k = np.maximum(k, (R_ > r) * (R_ < r * 1.42) * np.clip(1.5 - u4 / (.0018 * np.clip((r * 1.42 - R_) / (r * .42), 0, 1) + 1e-5), 0, 1)); ud = np.abs(((t / TAU * 4)) % 1 - .5) * TAU / 4 * R_; k = np.maximum(k, (R_ > r) * (R_ < r * 1.16) * np.clip(1.4 - ud / .0012, 0, 1)); return lerp(c, rgb(w), al * np.clip(k, 0, 1))
def warna():
    lukis.acak(419); g = g_
    def tanda(K): K.garis([(-.0620, 1.3560), (-.0545, 1.3440)], [.0002, .0013, .0002][:2] + [.0002][:0], KULIT, .95)
    wajah(kulit=KULIT, iris="#3f78a8", iris_bawah="#a9dcf0", mata="tegas", bentuk=(.0842, 2.60, .78, 1.1990), pola="kilat", sorot="ganda", alis="#1d1a20", alis_gaya="tegas", alis_tebal=1.35, alis_miring=.14, hidung="tegas", mulut="miring", rona_pipi=.08, garis_mata="#1c181e", tinggi_mata=.98, lebar_mata=1.02)
    warna_rambut("#34333f", ujung="#3d3b49", y_ujung=1.30, lembut=.08, kilau="#7d8296", y_bawah=1.20, sorot="#454453", serat=.7)
    cat_polos(kuningan="#a28552", kuningan_tua="#755a33", tembaga="#96674c", perak="#a9adb2", besi_gelap="#3c3a3c", emas_lis="#a98b55", tali_tua="#3f2a1c", jas_simpai="#3f4d44", rompi_dalam="#2e1f18", kaca_tabung="#9cc7cc", bot_tua="#4b2f1e", sendi="#a28552"); bahan("kilap", "kuningan", "kuningan_tua", "tembaga", "perak", "kuningan_pelat", "kuningan_pelat2", "cangkang_mesin", "pelat_kuning", "kaca_tabung"); bahan("licin", "karet", "besi_gelap", "ujung_bot"); pijar(bara=("#ff9a2e", .95)); cat_polos(bara="#ff9a2e")
    def jas_c(P, N, b):
        x, y, z = P.T; th = sudut(P); c = ramp(np.clip((y - .26) / .9, 0, 1), [(0, "#4c5a50"), (.4, "#556257"), (1, "#5d6b60")]); L_ = ruas_lengan(P, .090); ln = L_[0][4] & (L_[0][1] > .03) | L_[1][4] & (L_[1][1] > .03); bw = ~ln; lp = np.sin(6 * th + 1.1) + .45 * np.sin(11 * th); u = sst(-y, -.84, -.48) * bw; c = c * (1 + u * (.14 * lp - .04))[:, None]; c = lerp(c, rgb("#13251d"), .36 * np.clip(-lp - .55, 0, 1) * u); f = np.sin(6 * np.abs(th) + 26 * y + 1.5 * np.sin(22 * y)); c = np.where((bw & (y > .84))[:, None], lipat_kain(c, f, .82, 1.10, .5), c)
        usg = usang(P) * sst(-y, -.48, -.28) * bw; c = lerp(c, rgb("#5a5a3e"), .22 * usg)
        # jahitan punggung: bahu melengkung, garis tengah, garis sisi; lambang samar
        bk = (z < 0) & bw; yk = 1.040 - .020 * np.clip(1 - np.abs(x) / .03, 0, 1) ** 1.0 + .006 * np.cos(x * 30); c = lerp(c, TT, .8 * bk * g(y - yk, .0012)); c = lerp(c, HJ * 1.5, .5 * bk * g(y - yk + .0035, .0010)); c = lerp(c, TT, .75 * bk * g(x, .0010) * (y < yk) * (y > .58)); c = lerp(c, TT, .6 * bk * g(np.abs(x) - np.interp(y, [.60, .84, 1.03], [.100, .066, .084]), .0010) * (y < yk) * (y > .58))
        X_, Y_ = x, y - 1.030; r = np.hypot(X_, Y_); t = np.arctan2(X_, Y_); k = np.maximum.reduce([g(r - .046, .0011) * (np.cos(t * 2) > -.6), g(r - .040, .0007), g(np.abs(X_) + np.abs(Y_ * .62 + .012) - .030, .0009), g(np.abs(X_) * 1.6 + np.abs(Y_ + .052) - .014, .0009), g(np.abs(X_) - .018 - .5 * np.abs(Y_ - .010), .0009) * (np.abs(Y_) < .034)]); c = lerp(c, rgb("#8fae7c"), .55 * bk * k)
        # lis emas di ujung bawah, tepi bukaan, belahan; hiasan sudut
        e = np.minimum(y - hem_j(P), np.where(z > 0, np.abs(x) - xb(y), 9)); e2 = np.where((z < 0) & (y < .60), np.abs(x) - np.interp(y, [.34, .60], [.030, -.002]), 9); e = np.minimum(e, e2); c = np.where(((e < .0068) & bw)[:, None], EM, c); c = lerp(c, TT, .8 * g(e - .0068, .0010) * bw)
        a_, b_, zc_ = (np.interp(y, [p[0] for p in PRJ][::-1], [p[i] for p in PRJ][::-1]) for i in (1, 2, 3)); ze = zc_ + (b_ + .016) * np.sqrt(np.clip(1 - (xb(y) / (a_ + .016)) ** 2, 0, 1)); ex, ey = np.hypot(np.abs(x) - xb(y), np.minimum(0, z - ze)), y - hem_j(P); kk = np.maximum.reduce([g(np.hypot(ex - .030, ey - .034) - .016, .0016) * (ex + ey > .05), g(ex - .026 - .004 * np.sin(ey * 90), .0016) * (ey < .070) * (ey > .010), g(ey - .030 - .004 * np.sin(ex * 90), .0016) * (ex < .060) * (ex > .010), g(np.hypot(ex - .052, ey - .052) - .007, .0012)]); c = lerp(c, EM, .85 * kk * (z > -.10) * (ex < .075) * (ex > .008) * (ey > .008) * (y < .40))
        # kancing bulat di sisi kanan, lidah kancing di sisi kiri dilukis
        for y0 in (.985, .937, .889): dx, dy = x - (xb(y0) + .030), y - y0; k = np.maximum(np.abs(dx) - .0165, np.abs(dy) - .0042); m = (z > 0) & (k < 0); c = np.where(m[:, None], EM, c); c = lerp(c, TT, .8 * g(k, .0010) * (z > 0))
        # lengan: lipatan, jahitan bahu, lambang kompas di lengan kiri
        for n, s, a, j, il in L_:
            m = il & (s > .012); fl = np.sin(a * 3 + s * 52 + 1.5 * np.sin(s * 44)); c = np.where(m[:, None], lipat_kain(c, fl, .78, 1.12, .6), c); c = lerp(c, TT, .7 * g(s - .016 - .010 * np.cos(a), .0011) * il)
            if n == "kiri": q = roda_lambang(c, (a - .25) * .060, -(s - .088), .0235); c = np.where((il & (s > .030) & (s < .150))[:, None], q, c)
        return c
    def dalam_c(P, N, b): x, y, z = P.T; f = np.sin(9 * sudut(P)); return lipat_kain(np.tile(rgb("#574a40"), (len(P), 1)), f, .76, 1.06) * (1.0 - .18 * sst(y, .35, .9))[:, None]
    def kelepak_c(P, N, b): u, v = b["uvp"].T; v = v % 2; hw, hh = b["uk"]; c = np.tile(CK, (len(P), 1)) * (1.10 - .22 * v + .05 * np.sin(u * 3))[:, None]; lb = np.interp(v, [0, .10, .30, .36, .62, 1], [.030, .046, .0600, .0620, .0410, .0020]); d = np.minimum((1 - u) * lb / 2, np.where(v > .9, 9, 9)); c = np.where((d < .0058)[:, None], EM, c); c = lerp(c, TT, .8 * g(d - .0058, .0010)); dl = (1 + u) * lb / 2; c = np.where((dl < .0045)[:, None], EM * .95, c); c = lerp(c, TT, .6 * g(dl - .0045, .0009)); return lerp(c, CK * .62, .5 * g(d - .0100, .0009))
    def kerah_c(P, N, b):
        u, v = b["uvp"].T; v = v % 2; hw, hh = b["uk"]; t = math.pi + u * (math.pi - .62); dl = (N[:, 0] * np.sin(t) + N[:, 2] * np.cos(t)) < 0; d = np.minimum((1 - np.abs(u)) * hw, v * hh); c = np.where(dl[:, None], CK * 1.02, HJ * 1.02) * (1.10 - .20 * v)[:, None]; c = np.where((d < .0062)[:, None], EM, c); return lerp(c, TT, .8 * g(d - .0062, .0010))
    def rompi_c(P, N, b):
        x, y, z = P.T; f = np.sin(6 * np.abs(np.arctan2(x, z)) + 20 * y + 1.3 * np.sin(24 * y)); c = lipat_kain(np.tile(rgb("#493a31"), (len(P), 1)), f, .80, 1.14); dp = z > 0; c = lerp(c, TT, .8 * dp * g(x - .012, .0012) * (y < 1.030)); ev = np.where(dp & (y > 1.03), np.abs(x) - np.interp(y, [1.030, 1.135], [.0004, .046]), 9); c = np.where((ev < .0075)[:, None], rgb("#564438"), c); c = lerp(c, TT, .7 * g(ev - .0075, .0010)); eb = y - (.765 - .040 * np.exp(-((np.abs(x) - .046) / .020) ** 2) * dp); c = np.where((eb < .007)[:, None], rgb("#564438"), c); c = lerp(c, TT, .7 * g(eb - .007, .0010))
        for s in (-1, 1): k = np.maximum(np.abs(x - s * .066) - .022, np.abs(y - .905 - .10 * (x * s - .066)) - .0035); c = lerp(c, TT, .7 * g(k, .0010) * dp)
        return c
    def kemeja_c(P, N, b): x, y, z = P.T; c = lipat_kain(np.tile(rgb("#e9e2d4"), (len(P), 1)), np.sin(60 * np.abs(x) + 20 * y), .84, 1.02); return lerp(c, rgb("#8a7d6c"), .8 * g(x, .0009) * (z > 0))
    def lipatan_c(P, N, b): n = "kanan" if P[:, 0].mean() < 0 else "kiri"; s = (P - SENDI[n][0]) @ ARAH[n]; a = np.arctan2((P - SENDI[n][0])[:, 2], (P - SENDI[n][0]) @ NORM[n]); return lipat_kain(np.tile(rgb("#ddd6c8"), (len(P), 1)), np.sin(a * 4 + s * 130), .80, 1.04, .8)
    def syal_c(P, N, b): x, y, z = P.T; f = np.sin(7 * np.arctan2(x, z) + 60 * y + 1.5 * np.sin(40 * y)); return lipat_kain(np.tile(rgb("#555c48"), (len(P), 1)), f, .74, 1.14, .7) * (1 - .05 * (np.sin((x + y) * 900) > .3))[:, None]
    def syal_d(P, N, b): u, v = b["uvp"].T; v = v % 2; f = np.sin(7.0 * np.abs(u) + 2.5 * v + 9 * v); c = lipat_kain(np.tile(rgb("#555c48"), (len(P), 1)), f, .74, 1.14, .8); c = lerp(c, rgb("#39422e"), .55 * sst(v, .86, 1.0)); return c * (1 - .05 * (np.sin((P[:, 0] + P[:, 1]) * 900) > .3))[:, None]
    def celana_c(P, N, b):
        x, y, z = P.T; sd = np.sign(x); u = np.abs(x) - LP; a = np.arctan2(u, z); f = np.sin(5 * a + 17 * y + 1.3 * np.sin(20 * y)); c = lipat_kain(np.tile(rgb("#3a393a"), (len(P), 1)), f, .70, 1.20, .6); c = lerp(c, TT, .6 * g(u - .004, .0010) * (z > 0) * (y < .66)); c = lerp(c, TT, .8 * g(x, .0011) * (y > .655)); q = np.abs(a - 1.55) * .07; c = lerp(c, TT, .6 * g(q, .0010) * (y > .27)); return lerp(c, TT, .7 * g(y - (.700 + .9 * (np.abs(x) - .05)), .0011) * (z > 0) * (np.abs(x) > .05) * (np.abs(x) < .10))
    def karet_c(P, N, b): n = "kanan"; s = (P - SENDI[n][0]) @ ARAH[n]; return np.tile(rgb("#39373a"), (len(P), 1)) * (1 + .35 * np.cos((s - .140) / .017 * TAU + math.pi))[:, None]
    def cangkang_c(P, N, b):
        u, v = b["uvp"].T; v = v % 2; c = cat_baja("#9c8052", .30, None, .0045, None, .46)(P, N, b); hw, hh = b["uk"]; X_, Y_ = u * hw, v * hh; d = np.minimum((1 - np.abs(u)) * hw, np.minimum(v, 1 - v) * hh); c = np.where((d < .0060)[:, None], rgb("#b59a68"), c); c = lerp(c, rgb("#4d3616"), .8 * g(d - .0060, .0011)); e = np.abs(X_) - .030 - .010 * np.cos(v * 6); c = lerp(c, rgb("#4d3616"), .7 * g(e, .0011) * (v > .30) * (v < .90)); c = np.where(((e > 0) & (v > .34) & (v < .74) & (d > .0075))[:, None], rgb("#4b484a"), c); c = lerp(c, rgb("#4d3616"), .8 * g(Y_ - .050 - .010 * np.cos(X_ * 60), .0011) * (e < 0)); kb = np.hypot(np.abs(X_) - .020, Y_ - .142) - .0030; return lerp(c, rgb("#4d3616"), .8 * g(kb, .0011))
    def tangan_c(P, N, b):
        n = "kanan" if P[:, 0].mean() < 0 else "kiri"
        if n == "kiri": return cat_tangan(KULIT, .50, "#43342c")(P, N, b)
        q = (P - SENDI[n][2]) / TG; s = q @ ARAH[n]; zz = q[:, 2]; c = np.tile(rgb("#977b4c"), (len(P), 1)) * (1.02 + .10 * np.sin(zz * 30) + .10 * N[:, 1])[:, None]; ib = sst(zz, .19, .23) * (s < .62)
        for s0 in (.455, .545, .665, .700, .800, .835): c = lerp(c, rgb("#3a2a14"), .85 * g(s - s0 + .02 * np.abs(zz), .012) * (1 - ib))
        m = ((s > .545) & (s < .665) | (s > .700) & (s < .800)) & (ib < .5); c = np.where(m[:, None], c * 1.10, c); d = np.abs(((zz + .215) / .110) % 1 - .5); c = lerp(c, rgb("#3a2a14"), .6 * (s > .46) * (d > .44) * (1 - ib))
        for s0 in (.20, .34, .48): c = lerp(c, rgb("#3a2a14"), .85 * ib * g(s - s0, .014))
        pl = (N @ NORM[n] < -.35) & (s < .46); return np.where(pl[:, None], rgb("#4a4648") * (1 + .1 * np.sin(s * 60))[:, None], c)
    def jam_c(P, N, b):
        R, q = b["lokal"]; L_ = (P - q) @ R / 1.10; x, y = L_[:, 0], L_[:, 2]; r = np.hypot(x, y); t = np.arctan2(x, y); c = np.tile(rgb("#f6eeda"), (len(P), 1)); k = np.abs(((t / TAU * 12) + .5) % 1 - .5) * TAU / 12 * r; c = lerp(c, rgb("#3a2a20"), .95 * (r > .0125) * (r < .0168) * sst(-k, -.0013, -.0007))
        for a, L2, w_ in ((rad(0), .0100, .0011), (rad(90), .0120, .0008)): d = np.abs(x * cos(a) - y * sin(a)); s = x * sin(a) + y * cos(a); c = lerp(c, rgb("#2a1c16"), .95 * (s > -.002) * (s < L2) * sst(-d, -w_ - .0005, -w_))
        return lerp(c, rgb("#a28552"), .9 * sst(r, .0172, .0178))
    def pelat_kl(P, N, b): c = cat_pelat("#695038", "#a28552", None, .0060, .46)(P, N, b); return c * (1 + .08 * np.sin(P @ A(160, 90, 140)))[:, None]
    def untai_c(P, N, b): y = P[:, 1]; c = ramp(np.clip((y - 1.325) / .13, 0, 1), [(0, "#c08a62"), (.5, "#a0694a"), (1, "#7a4c38")]); return lerp(c, c * .72, .35 * sst(np.sin(P[:, 0] * 900 + y * 60), .3, .9))
    for n_, f in dict(jas=jas_c, jas_dalam=dalam_c, kelepak=kelepak_c, kerah=kerah_c, rompi=rompi_c, kemeja=kemeja_c, lipatan_lengan=lipatan_c, syal=syal_c, syal_depan=syal_d, celana=celana_c, karet=karet_c, cangkang_mesin=cangkang_c, tangan=tangan_c, muka_jam=jam_c, pelat_kulit=pelat_kl, untai_tembaga=untai_c, pelat_kuning=cat_baja("#9a7e50", .25, "#b59a68", .0060), kuningan_pelat=cat_baja("#9c8052", .25), kuningan_pelat2=cat_baja("#9c8052", .25, "#b59a68", .0045), lidah_bahu=cat_pelat("#556257", "#a98b55", None, .0036, .5)).items(): cat_fungsi(n_, f)
    for n_, w_ in dict(tali="#55402f", sabuk="#5d4534", sabuk_tipis="#554032", kantong="#5f4837", manset_sarung="#3f342e", lutut="#5d4736", bot="#5b4536", lipatan_bot="#654d3c", tali_kaki="#4f3b2e", ujung_bot="#634c3b").items(): cat_fungsi(n_, cat_kulit(w_))
    cat_fungsi("lutut", cat_pelat("#5f4838", None, None, .0050, .5)); cat_fungsi("sol", cat_sol("#2f2825", "#1b1614"))

def pakaian(): kemeja_rompi(); jas(); kelepak_kerah(); syal_(); pundak(); tali_(); lengan_kiri_(); bawah_(); sabuk_(); jam_saku()
def kepala_(): kulit(); rambut_rei(); hiasan_kepala()
def bentuk(): warna(); kepala_(); pakaian(); lengan_mesin(); tangan(warna="tangan")
try: from jurus import gerak, EFEK_SENDIRI
except ImportError:
    def gerak(): klip_siap("Diam", "Jalan", "Lari")
