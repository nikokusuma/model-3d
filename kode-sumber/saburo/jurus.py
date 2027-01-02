# jurus.py - gerakan Saburo: cabut, siaga, tebas, sarungkan; Daun Gugur (daun maple berputar di sekeliling tubuh, tebasan kilat dari sarung, daun beterbangan lalu jatuh tepat saat pedang masuk sarung), Seribu Tambal (potongan kain haori bercahaya berputar, terjahit menjadi perisai besar di depan, lalu dibelah tebasan dan melesat ke sasaran)
import gerak_pedang as GP; from gerak_pedang import *; import tokoh_ukuran as TU, efek_jurus as EJ
from efek_kartun import hidup, naik_, rangka_y; from efek_jurus import PUTIH, bintang, percikan, percik_sekali, kejut, taburan, cincin, hujan, pusaran, sabit, sabit_waktu, tiang, daun
from burung import padatkan
EFEK_SENDIRI = {}; lin = EK.lin; JG, MR, EM, HJ, PT_ = lin("#ff8a3a"), lin("#d8402a"), lin("#ffd27a"), lin("#58b070"), lin("#ffffff"); GP.WARNA_JEJAK[:] = [lin("#ffffff"), lin("#ffc27a"), lin("#e0602a")]; NK, ND = 16, 10; sin, cos, rad = math.sin, math.cos, math.radians; SX = A(0, 0, 2.75)
def maple(c, p=None): r = EJ._r.uniform(); return daun(c, None, p or EJ._r.uniform(.030, .062), "maple", EM if r < .35 else JG, JG if r < .5 else MR, .97)
hias = lambda c: maple(c) if EJ._r.uniform() < .72 else bintang(c, EJ._r.uniform(.014, .036), EM, 1.0)
def ombak_(u, v, T):
    """kepekatan garis ombak bersusun pada titik (u, v)"""
    R = T / 2; h = T / 4; k0 = np.ceil((v - R) / h); k = np.zeros(len(u)); ok = np.zeros(len(u), bool)
    for q in range(5): kk = k0 + q; cx = (kk % 2) * .5 * T; du = (u - cx + T / 2) % T - T / 2; dv = v - kk * h; r = np.hypot(du, dv); m = (~ok) & (r < R); t = np.maximum.reduce([np.clip(1.5 - np.abs(r - R * a) / (T * .035), 0, 1) for a in (.95, .66, .36)]); k = np.where(m, t, k); ok |= m
    return k
def tambal(w, g, s=.30, n=37):
    """selembar tambalan kain bermotif ombak pada bidang XY, tebal sedikit, tepi dijahit benang emas"""
    a = np.linspace(-.5, .5, n); X, Y = np.meshgrid(a, a); q = 1 - .06 * np.maximum(0, np.hypot(np.abs(X), np.abs(Y)) - .58); x, y = (X * q).ravel() * s, (Y * q).ravel() * s; z = .010 * np.sin(x * 22 + 1) * np.cos(y * 17); T = []
    for i in range(n - 1):
        for j in range(n - 1): p = i * n + j; T += [(p, p + 1, p + n), (p + 1, p + n + 1, p + n)]
    T = np.array(T); k = ombak_(x + .5, y + .5, s * .52)[:, None]; d = (.5 - np.maximum(np.abs(X), np.abs(Y)).ravel())[:, None]; c = lin(w) * (1 - .75 * k) + lin(g) * .75 * k; c = np.where(d < .055, lin("#4a3a34"), c); st = (np.sin((X.ravel() + Y.ravel()) * 62) > 0)[:, None] & (np.abs(d - .085) < .016); c = np.where(st, lin("#ffe0a0"), c)
    return padatkan([(np.stack([x, y, z + .006], 1), T, c), (np.stack([x, y, z - .006], 1), T[:, ::-1], c)], .0060, "#241712", kuat_=.18)
def benang():
    """benang cahaya yang menjahit 4 x 4 tambalan: garis silang-silang di antara petak"""
    L_ = []
    for k in (-1, 0, 1):
        for o in (0, 1):
            P_ = np.array([A(k * .30, t, .02) if o == 0 else A(t, k * .30, .02) for t in np.linspace(-.60, .60, 25)]); L_.append(EK.pita_efek(P_, lambda p: A(0, 0, 1), np.full(25, .006), EM, EM, np.full(25, .9), 1, 0))
            for t in np.linspace(-.56, .56, 17): a, b = (A(k * .30 - .022, t - .014, .024), A(k * .30 + .022, t + .014, .024)) if o == 0 else (A(t - .014, k * .30 - .022, .024), A(t + .014, k * .30 + .022, .024)); L_.append(EK.pita_efek(np.linspace(a, b, 4), lambda p: A(0, 0, 1), np.full(4, .0065), PT_, EM, np.ones(4), 1, 0))
    b = np.array([A(x, y, .02) for x, y in [(-.6, -.6), (.6, -.6), (.6, .6), (-.6, .6), (-.6, -.6)]]); P_ = np.concatenate([np.linspace(b[i], b[i + 1], 12)[:-1] for i in range(4)] + [b[-1:]]); L_.append(EK.pita_efek(P_, lambda p: A(0, 0, 1), np.full(len(P_), .014), EM, EM, np.full(len(P_), .95), 1)); return EK.gab(L_ + [EK.halo(A(0, 0, -.05), .62, JG, .28, 8, 22)])
def bangun_efek():
    EJ.benih(367); E_ = EFEK_SENDIRI; WR = [tambal(*q) for q in (("#c8603c", "#ffd3a0"), ("#4f8a5e", "#cfe6b8"), ("#e6d6b2", "#b98a5c"), ("#4a6690", "#c9d6ea"))]; SUSUN = (0, 1, 1, 3, 2, 0, 0, 1, 0, 3, 2, 0, 1, 1, 0, 2)
    for i in range(NK): E_[f"efek_padat_tambal_{i + 1}"] = WR[SUSUN[i]]
    D_ = [EK.gab([maple((0, 0, 0), .085)]) for _ in range(5)]
    for i in range(ND): E_[f"efek_daun_{i + 1}"] = D_[i % 5]
    for i in range(3): E_[f"efek_percik_{i + 1}"] = percikan(hias, 15, (.03, .28), JG, .12)
    E_["efek_benang"] = benang(); E_["efek_sabit"] = sabit(JG, EM, MR, hias, lebar=.16); E_["efek_sabit_2"] = sabit(MR, JG, EM, hias, lebar=.09); E_["efek_pusar"] = pusaran((JG, EM, MR), hias, 1.9, .74, .46, 1.75, 90, 12); E_["efek_kejut"] = kejut(JG, EM, hias, 26); E_["efek_tiang"] = tiang(PT_, EM, JG, 3.2)
    for i in (1, 2): E_[f"efek_hujan_{i}"] = taburan(hias, 42, 1.15, (.1, 2.4), (-.7, 1.9))
bangun_efek()
b_ = lambda g, pg, bd, kn, kr, **x: T_(g, pg, bd, kn=kn, kr=kr, **x)
kk = lambda dz, y=0, tl=-4, jin=0, nk=0, gt=0: (-.018, y, dz, tl, nk, jin, gt); ki = lambda dz, y=0, tl=16, jin=0, nk=0, gt=0: (.022, y, dz, tl, nk, jin, gt)
def daun_gugur():
    def ef(tk):
        def psr(t, W): q = hidup(t, .46, .80, 1.16, 1.34); return (A(0, 0, .02), ry(-300 * t - 260 * max(0, t - .7) ** 2), A(.62 + .38 * q, max(.02, q), .62 + .38 * q)) if q > .02 else NOL
        def dn(i):
            g = np.random.default_rng(90 + i); a = TAU * i / ND; r0, y0, s = g.uniform(.55, .95), g.uniform(.5, 1.7), g.uniform(.9, 1.5); tz, ty, tx = g.uniform(.9, 2.6), g.uniform(1.1, 2.0), g.uniform(-.9, .9)
            def f(t, W):
                q = hidup(t, .50 + .03 * i, .80 + .03 * i, tk - .02, tk + .30)
                if q < .03: return NOL
                p1 = A(sin(a - 5.2 * (t - .5)) * r0, y0 + .10 * sin(4 * t + i), cos(a - 5.2 * (t - .5)) * r0); u = naik_(t, 1.24, 1.66); v = max(0, t - 1.66); j = max(0, t - tk); p2 = A(tx + .10 * sin(2.2 * v + i), ty - .10 * v - .05 * sin(3 * v + i) - 2.2 * j ** 1.5, tz + .06 * sin(1.7 * v + 2 * i)); return p1 * (1 - u) + p2 * u + A(0, .25 * sin(math.pi * u), 0), ry(160 * t + 40 * i) @ rx(50 * sin(1.9 * t + i) + 620 * u) @ rz(90 * t), s * q
            return f
        def s2(t, W): u = (t - 1.30) / .55; return (A(0, 1.0, .30 + 1.9 * u), rx(-4) @ rz(8), A(.80 + .55 * u, max(.05, 1 - u ** 2), .80 + .30 * u)) if 0 < u < 1 else NOL
        jatuh = {k: f for k, f in hujan(1.45, tk - .1, .2).items()}
        return {"efek_pusar": psr, "efek_sabit": sabit_waktu(1.225, .46, 1.10, .32, -7, 1.10), "efek_sabit_2": s2, **{f"efek_daun_{i + 1}": dn(i) for i in range(ND)}, **jatuh, "efek_kejut": cincin([(.52, 0, .9), (1.25, .35, 1.4), (tk, .0, 1.1)], .6), **percik_sekali(lambda W: ujung_pedang(W, .5) if W is not None else A(0, 1, 1), [(1.28, 1.8, 1.5), (tk, .9, 1.1)], jatuh=.15)}
    TK.FPS["Daun_Gugur"] = 60; tebasan_cepat("Daun_Gugur", ef)
def seribu_tambal():
    """pedang tegak di depan wajah, mata terpejam: tambalan kain keluar dari haori dan mengorbit; pedang diturunkan mendatar: tambalan terjahit jadi perisai; melangkah menebas dari atas: perisai terbelah dan melesat ke sasaran, pulang menjadi daun"""
    T = 5.0; TG = ((-.01, -.14, .36), (0, .99, .12), (0, -.12, .99)); MD = ((-.10, -.10, .40), (.96, .12, .24), (-.1, .98, -.1))
    K = [(0, sg()), (.44, sg(g=(0, -.030, -.010), pg=(1, 2, 0), bd=(0, 0, 0), kn=TK_K(.120), pd=(.6, 0, 6))), (1.30, sg(g=(0, -.036, -.012), pg=(1, 2, 0), bd=(1, 0, 0), kn=TK_K(.120), pd=(.6, 0, 6))), (1.62, sg(g=(0, -.100, .000), pg=(5, 4, 0), bd=(8, 4, 0), kn=TK_K(.190), kr=(.022, 0, -.190, 22, 0, 24, 0))), (2.42, sg(g=(0, -.108, .002), pg=(5, 4, 0), bd=(9, 4, 0), kn=TK_K(.190), kr=(.022, 0, -.190, 22, 0, 24, 0))),
         (2.74, sg(g=(0, -.050, -.030), pg=(-2, -4, 0), bd=(-6, -4, 0), kn=TK_K(.170), kr=(.022, 0, -.190, 22, 0, 16, 0))), (2.86, sg(g=(.002, -.060, .050), pg=(0, 2, 0), bd=(-2, 0, 0), kn=TK_K(.180), kr=(.026, .050, .060, 8, 6, 6, .3))), (2.98, sg(g=(.004, -.160, .190), pg=(10, 8, 0), bd=(20, -2, 0), kn=(-.016, 0, .180, -6, 0, 32, 0), kr=(.026, 0, .340, 6, 0, 0, 0))), (3.10, sg(g=(.004, -.176, .200), pg=(11, 8, 0), bd=(22, -2, 0), kn=(-.016, 0, .180, -6, 0, 36, 0), kr=(.026, 0, .340, 6, 0, 0, 0))), (3.90, sg(g=(.004, -.160, .195), pg=(10, 8, 0), bd=(18, -2, 0), kn=(-.016, 0, .180, -6, 0, 33, 0), kr=(.026, 0, .340, 6, 0, 0, 0))), (4.30, sg(g=(.002, -.090, .090), kn=(-.016, 0, .160, -6, 0, 14, 0), kr=(.024, .035, .100, 12, 4, 10, .1))), (4.62, sg(g=(0, -.066, .030), kn=(-.016, .010, .150, -5, 0, 4, 0), kr=(.020, 0, -.150, 20, 0, 16, 0))), (T, sg())]
    p = [B(0, *CH), B(.44, *TG), B(1.30, *TG), B(1.62, *MD), B(2.42, *MD), B(2.70, *JODAN), B(2.82, *JODAN), B(2.88, (-.02, .20, .16), (0, .85, -.52), (0, .5, .85)), B(2.93, (-.01, .06, .43), (0, .62, .78), (0, -.78, .62)), B(2.98, (0, -.26, .42), (.02, -.10, .99), (0, -.99, -.1)), B(3.08, (0, -.37, .36), (.02, -.24, .97), (0, -.97, -.24)), B(3.90, (0, -.36, .36), (.02, -.20, .97), (0, -.97, -.2)), B(4.50, *CH), B(T, *CH)]
    PR = A(0, 1.02, 1.12)
    def tb(i):
        ix, iy = i % 4, i // 4; pt = PR + A((ix - 1.5) * .30, (iy - 1.5) * .30, 0); g = np.random.default_rng(40 + i); a0 = TAU * i / NK; r0, y0 = .78 + .16 * (i % 3), .45 + 1.15 * ((i * 7) % NK) / NK; t0 = .42 + .035 * i; sd = -1 if ix < 2 else 1; t3 = 3.10 + .045 * ((i * 5) % NK); tj = SX + A(g.uniform(-.25, .25), .55 + g.uniform(-.25, .45), g.uniform(-.2, .2)); w0 = g.uniform(-1, 1, 3)
        def f(t, W):
            if not t0 < t < t3 + .34: return NOL
            u0 = naik_(t, t0, t0 + .45); u1 = naik_(t, 1.42 + .012 * i, 1.84 + .012 * i); a = a0 - 3.1 * (t - .4); po = A(sin(a) * r0 * u0, 1.0 * (1 - u0) + (y0 + .08 * sin(3 * t + i)) * u0, cos(a) * r0 * u0); Ro = ry(math.degrees(a) + 25 * sin(2 * t + i)) @ rx(14 * sin(2.6 * t + 2 * i)); p = po * (1 - u1) + pt * u1; q = (1 - (1 - u1) ** 2); Rt = np.eye(3); R = campur_putar(Ro, Rt, q); z = .012 * sin(7 * t - 1.4 * ix - 1.1 * iy) * u1; p = p + A(0, 0, z); s = u0 * (.82 + .18 * u1)
            if t > 2.95:
                v = naik_(t, 2.95, 3.12); p = pt + A(sd * .34 * v, .05 * v * w0[1], -.10 * v * abs(ix - 1.5)); R = ry(sd * 34 * v) @ rz(sd * -10 * v)
                if t > t3 - .02: e = min(1, (t - t3 + .02) / .22) ** 1.4; p = p * (1 - e) + tj * e; R = R @ rx(900 * (t - t3 + .02)) @ rz(600 * w0[0] * (t - t3 + .02)); s = s * (1 - .25 * e) * (1 - float(sst(t, t3 + .22, t3 + .34)))
            return p, R, max(.01, s)
        return f
    def bn(t, W): q = hidup(t, 1.84, 2.02, 2.90, 2.97); return (PR + A(0, 0, .004), np.eye(3), A(1, 1, 1) * (.96 + .04 * q) * (1 + .012 * sin(16 * t))) if q > .03 else NOL
    def tg(t, W): q = hidup(t, 3.34, 3.44, 3.92, 4.24); return (SX, ry(190 * t), A(.3 + .85 * q, .95, .3 + .85 * q)) if q > .02 else NOL
    def s1(t, W): u = (t - 2.95) / .42; return (A(0, 1.05, .55 + 1.1 * u), rx(-90) @ rz(0) if False else rz(90), A(1.0, max(.05, 1 - u ** 2), 1.0 + .25 * u)) if 0 < u < 1 else NOL
    def kdp(t, k):
        if .36 < t < 1.40: k["kedip"] = float(sst(t, .36, .48) * (1 - sst(t, 1.28, 1.40)))
    TK.FPS["Seribu_Tambal"] = 60; susun("Seribu_Tambal", T, K, p, [(0, 1)], [(0, 9)], kiri_gagang=[(0, 1)], tambah=kdp, jejak=[jj(2.86, 3.02)], efek_sendiri={**{f"efek_padat_tambal_{i + 1}": tb(i) for i in range(NK)}, "efek_benang": bn, "efek_sabit_2": s1, "efek_tiang": tg, "efek_kejut": cincin([(.46, 0, 1.0), (1.96, 1.1, 1.0), (2.98, .6, 1.3), (3.40, SX[2], 1.9), (3.70, SX[2], 1.5)], .6), **percik_sekali(lambda W: PR if W is not None else PR, [(1.98, 2.2, 1.3), (2.97, 2.6, 1.6)], jatuh=.12), **hujan(3.3, 4.7, 1.4)})
def gerak():
    from tokoh import UKURAN
    siap_pedang([(.90, .130, .114, 0), (.806, .134, .118, 0), (.70, .150, .134, 0), (.45, .176, .160, 0)], {}, UKURAN["kaki"], UKURAN["badan"]); TK.PINDAH.update(("Cabut_Pedang", "Sarungkan")); TK.PANDANG.update(Daun_Gugur=(1.0, 1.55), Seribu_Tambal=(1.0, 1.70)); diam_(); jalan_lari(); klip_siap("Lompat", "Melambai", "Bicara", "Kena"); cabut(); siaga(); tebas(); daun_gugur(); seribu_tambal(); sarungkan()
