# jurus.py - gerakan Kaiya: Kawanan Drone (memanggil lewat mikrofon, tiga drone lepas dari pelat punggung, mengitari badan, lalu mengepung sasaran dengan sinar segitiga), Ombak Malam (mengangkat laut malam dari lapis-lapis hologram, ombak besar bergulung dan pecah di depan)
from gerak_alat import *; import gerak_alat as GT, efek_jurus as EJ
from efek_kartun import *; from efek_jurus import PUTIH, bintang, percikan, percik_sekali, kejut, taburan, cincin, hujan, lembaran
from burung import padatkan; from klip import KEPAL
EFEK_SENDIRI = {}; TS, TM, UG, PT_ = lin("#1fc4d2"), lin("#a6f2fa"), lin("#7a5cd8"), lin("#ffffff"); sin, cos, rad = math.sin, math.cos, math.radians; SX = A(0, 0, 2.45); ND, NL_ = 3, 13; GT.KEPALA[0] = .815
def drone():
    """drone kecil menghadap +Z: cangkang putih, mata toska, dua baling-baling bercincin, sirip"""
    J = [(*elip_jaring(A(0, 0, 0), (.075, .050, .090), None, 12, 20)[:2], "#dfe1e4"), (*elip_jaring(A(0, -.014, .004), (.070, .046, .086), None, 10, 18)[:2], "#4b5160"), (*elip_jaring(A(0, .004, .066), (.040, .028, .034), None, 9, 16)[:2], "#20242e"), (*elip_jaring(A(0, .004, .090), (.018, .018, .014), None, 8, 12)[:2], "#4fe3ee")]
    for s in (-1, 1):
        c = A(s * .150, .012, -.010); a = np.linspace(0, TAU, 26, endpoint=False); B = pipa(np.stack([c[0] + np.cos(a) * .072, c[1] + 0 * a, c[2] + np.sin(a) * .072], 1), .0105, m=7, acuan=lambda _: A(0, 1, 0), tutup=True); J.append((B[0], B[1], "#3f4553")); B = pipa([(s * .060, .004, -.006), (s * .110, .010, -.010)], .012, 5, 7); J.append((B[0], B[1], "#3f4553")); J.append((*elip_jaring(c, (.014, .016, .014), None, 7, 10)[:2], "#4fe3ee"))
        for k in (0, 1): B = pipa([c, c + A(cos(.6 + k * math.pi) * .062, .004, sin(.6 + k * math.pi) * .062)], .006, 4, 6); J.append((B[0], B[1], "#a9dfe8"))
    J.append((*helai([(0, .040, -.030), (0, .075, -.062), (0, .088, -.090)], [.004, .004, .002], [.022, .018, .004], lambda _: A(0, .6, -.8), 8, 6, .5)[:2], "#7a5cd8")); return padatkan(J, .0052, "#14161f", kuat_=.30)
def data(c): return bintang(c, EJ._r.uniform(.014, .038), (TS, TM, UG)[EJ._r.integers(0, 3)], 1.0)
def pita_(P_, w, c, al=.95, o=(0, 0, 1)): P_ = np.array([A(*p) for p in P_]); return EK.pita_efek(P_, lambda p: A(*o), np.full(len(P_), w), c, c, np.full(len(P_), al), 1, 0)
def sinar():
    """sinar bersatuan panjang ke +Y"""
    P_ = [(0, y, 0) for y in np.linspace(0, 1, 7)]; return EK.gab([pita_(P_, w, c, a, o) for o in ((0, 0, 1), (1, 0, 0)) for w, c, a in ((.040, TS, .32), (.016, TS, .95), (.006, PT_, 1.0))])
def segitiga():
    """tanda sasaran bersegi enam pada bidang XZ"""
    L_ = []
    for r, w, c in ((1.0, .022, TS), (.90, .007, PT_), (.52, .012, UG)): L_.append(pita_([(r * cos(t), 0, r * sin(t)) for t in np.linspace(0, TAU, 7)], w, c, .95, (0, 1, 0)))
    for k in range(6): a = TAU * k / 6; L_.append(pita_([(cos(a) * .60, 0, sin(a) * .60), (cos(a) * .84, 0, sin(a) * .84)], .014, TM, .95, (0, 1, 0)))
    return EK.gab(L_)
def lapis(i):
    """satu lapis ombak (kertas potong bercahaya): puncak bergelombang, badan gelap tembus, tepi menyala, bintang laut malam"""
    n = 49; g = np.random.default_rng(70 + i); x = np.linspace(-1.35, 1.35, n); f1, f2 = g.uniform(0, TAU, 2); k = i / (NL_ - 1); y = .80 + .16 * np.sin(x * 4.2 + f1) + .07 * np.sin(x * 9.1 + f2) - .30 * np.abs(x / 1.35) ** 3; c0 = lin("#123a63") * (1 - k) + lin("#4a3a9a") * k; V = np.concatenate([np.stack([x, y, 0 * x], 1), np.stack([x, 0 * x, 0 * x], 1)]); T = np.array([t for q in range(n - 1) for t in ((q, n + q, q + 1), (q + 1, n + q, n + q + 1))]); C_ = np.concatenate([np.tile(np.r_[c0 * 1.25, .62], (n, 1)), np.tile(np.r_[c0, .22], (n, 1))]); P_ = np.stack([x, y, 0 * x + .004], 1); L_ = [(V, T, C_), pita_(P_, .050, TS if i % 3 else UG, .40), pita_(P_, .018, TM, 1.0), pita_(P_ - A(0, .085, 0), .007, TS, .8)]
    for _ in range(7): q = g.integers(4, n - 4); L_.append(bintang((x[q], y[q] * g.uniform(.25, .85), .008), g.uniform(.020, .045), TM, .95))
    return EK.gab(L_)
def gulungan():
    """ombak besar bergulung ke +Z: dinding melengkung, lidah menggantung, buih bulat"""
    J = []; n, m = 33, 23; x = np.linspace(-1.25, 1.25, n)
    def titik(u, s): h = 1.0 - .36 * abs(u) ** 2.4; a = s * 1.0; z = -.42 * (1 - s) ** 1.6 * 1.0 + (.62 * sst(s, .55, 1)) * h; y = 1.52 * h * (sst(s, -.05, .72) - .42 * sst(s, .70, 1.0) ** 1.5); return A(u * 1.25 * (1 - .06 * s), y + .03 * sin(u * 9 + s * 3) * s, z + .05 * sin(u * 7 + 1.3) * s)
    G = np.array([[titik(2 * i / (n - 1) - 1, j / (m - 1)) for i in range(n)] for j in range(m)]); N_ = np.cross(np.gradient(G, axis=1), np.gradient(G, axis=0)); N_ /= np.linalg.norm(N_, axis=2)[..., None] + 1e-9; V = np.concatenate([(G + N_ * .022).reshape(-1, 3), (G - N_ * .022).reshape(-1, 3)]); T = []
    for j in range(m - 1):
        for i in range(n - 1): a, b, c, d = j * n + i, j * n + i + 1, (j + 1) * n + i, (j + 1) * n + i + 1; q = n * m; T += [(a, b, c), (b, d, c), (a + q, c + q, b + q), (b + q, c + q, d + q)]
    s = np.tile(np.repeat(np.linspace(0, 1, m), n), 2)[:, None]; u = np.tile(np.tile(x, m), 2)[:, None]; gr = .5 + .5 * np.sin(u * 16 + 5 * s); c = lin("#16305c") * (1 - s) + lin("#2a9fb4") * s; c = c * (1 - .30 * (gr > .62) * (s < .88)) + lin("#7a5cd8") * .16 * (gr > .62) * (s < .88); c = np.where(s > .90, lin("#dff8fb"), c); J.append((V, np.array(T), c)); g = np.random.default_rng(5)
    for i in range(30): q = g.uniform(-.96, .96); p = titik(q, g.uniform(.90, 1.0)); r = g.uniform(.035, .080) * (1 - .4 * abs(q)); J.append((*elip_jaring(p + A(0, .01, .015), (r, r * .9, r), None, 7, 10)[:2], "#eefbfd" if i % 3 else "#a9e6ee"))
    return padatkan(J, .0075, "#0f1a33", kuat_=.26)
def bangun_efek():
    EJ.benih(829); E_ = EFEK_SENDIRI; D_ = drone(); S_ = sinar()
    for i in range(ND): E_[f"efek_padat_drone_{i + 1}"] = D_; E_[f"efek_sinar_{i + 1}"] = S_
    for i in range(NL_): E_[f"efek_lapis_{i + 1}"] = lapis(i)
    E_["efek_padat_ombak"] = gulungan(); E_["efek_segi"] = segitiga(); E_["efek_kejut"] = kejut(TS, TM, data, 26); E_["efek_bola"] = EK.gab([EK.halo(A(0, 0, 0), .55, TS, .50, 8, 20), EK.halo(A(0, 0, 0), .24, TM, .9, 8, 16), bintang((0, 0, 0), .34, TM, 1.0, .09)])
    for i in range(3): E_[f"efek_percik_{i + 1}"] = percikan(data, 16, (.03, .28), TS, .12)
    for i in (1, 2): E_[f"efek_hujan_{i}"] = taburan(data, 36, 1.1, (.1, 2.2), (-.8, .9))
bangun_efek()
TB_ = (.03, .06, .02); TUNJUK = (.02, 1.0, .75)
def L(n, a, b, c, s, j=TB_, **x): return {f"lengan_{n}": (a, b, c), f"siku_{n}": s, f"jari_{n}": j, **{f"{k}_{n}": v for k, v in x.items()}}
ka = lambda *a, **x: L("kanan", *a, **x); ki = lambda *a, **x: L("kiri", *a, **x); dua = lambda *a, **x: {**L("kanan", *a, **x), **L("kiri", *a, **x)}
def kawanan_drone():
    """menyentuh mikrofon, drone lepas dari pelat punggung dan mengitari badan; menunjuk ke depan: drone mengepung sasaran, tiga sinar bertemu, meledak jadi cahaya; drone pulang"""
    T = 4.9; a0 = T_((.004, -.050, 0), (2, 6, 0), (4, 4, 0), kn=KN(-.080, toleh=-22), kr=KR(.080, toleh=12), kepala=(8, -6, 4), pd=(.6, 6, 4), **ka(8, 18, 0, 34, KEPAL), **ki(40, 44, 20, 120)); a1 = {**a0, "geser": (.004, -.056, .002)}
    b0 = T_((0, -.030, -.010), (-2, -14, 0), (-4, -16, 0), kn=KN(-.100, toleh=-28), kr=KR(.090, toleh=8), pd=(1, 0, -10), **ka(128, 34, 0, 40), **ki(10, 30, 0, 50, KEPAL)); c0 = lambda k=0: T_((.004, -.125 - .010 * k, .090), (7, 20, 0), (11 + 3 * k, 20, 0), kn=KN(-.190, toleh=-14, jin=30), kr=KR(.230), pd=(1, 0, 0), rahang=10, **ka(93, 14, 0, 4, TUNJUK), **ki(-20, 34, 0, 62, KEPAL))
    d0 = T_((0, -.060, .050), (3, 6, 0), (2, 4, 0), kn=KN(-.100, toleh=-20, jin=10), kr=KR(.150), pd=(1, 0, -4), **ka(60, 30, 0, 70, KEPAL), **ki(4, 26, 0, 40)); K = [(0, D0), (.50, a0), (1.20, a1), (1.64, b0), (1.96, {**b0, "geser": (0, -.038, -.014)}), (2.14, c0()), (2.24, c0(1)), (2.90, c0(.3)), (3.02, c0(1.4)), (3.50, c0(.2)), (3.95, d0), (T, D0)]
    mk = lambda W: di_kepala(W, (.1260, 1.2860, .0060)); TG = {"kiri": [G(0, mk, (-.5, .8, -.1), (-.8, -.4, -.2), 0), G(.44, mk, (-.5, .8, -.1), (-.8, -.4, -.2)), G(1.24, mk, (-.5, .8, -.1), (-.8, -.4, -.2)), G(1.60, mk, (-.5, .8, -.1), (-.8, -.4, -.2), 0)]}
    PG = lambda W: W["badan"][:3, 3] + W["badan"][:3, :3] @ A(0, .10, -.16)
    def dr(i):
        a0_ = TAU * i / 3 + .5; h = A((-.72, .72, 0)[i], (1.42, 1.42, 1.98)[i], (.20, .20, -.15)[i]); tr = A((-1.05, 1.05, 0)[i], (.95, .95, 2.20)[i], (2.75, 2.75, 2.30)[i]); t0 = .78 + .16 * i; t4 = 3.45 + .10 * i
        def f(t, W):
            if not t0 < t < t4 + 1.05: return NOL, None
            bb = A(.02 * sin(3 * t + i), .030 * sin(4.2 * t + 2 * i), 0); o = lambda q: A(sin(a0_ + q) * .78, 1.25 + .25 * sin(q * .9 + i), cos(a0_ + q) * .78)
            u1, u2, u3, u4 = naik_(t, t0, t0 + .45), naik_(t, 1.60, 2.02), naik_(t, 2.10 + .04 * i, 2.46 + .04 * i), naik_(t, t4, t4 + .95); q = 4.4 * (t - t0); p = PG(W) * (1 - u1) + o(q) * u1; p = p * (1 - u2) + h * u2; p = p * (1 - u3) + tr * u3; p = p * (1 - u4) + PG(W) * u4 + A(0, .55 * math.sin(math.pi * u4), 0) + A((-.5, .5, 0)[i] * math.sin(math.pi * u4), 0, 0) + bb * min(1, u1) * (1 - u4)
            tj = A(0, .95, 2.45); gr_ = nrm(A(cos(a0_ + q), .05, -sin(a0_ + q))); z = nrm(gr_ * (1 - u2) + A(0, -.05, 1) * u2 * (1 - u3) + nrm(tj - p) * u3 * (1 - u4) + nrm(PG(W) - p + A(0, 0, .02)) * u4 * 1.2); x = nrm(np.cross(A(0, 1, .01), z)); R = np.stack([x, np.cross(z, x), z], 1) @ rz(14 * sin(3.1 * t + i) * (1 - u3)); s = 1.25 * naik_(t, t0, t0 + .30) * (1 - naik_(t, t4 + .70, t4 + 1.0)); return (p, R, s), (p + R @ A(0, 0, .11) * 1.25, tj)
        return f
    F = [dr(i) for i in range(ND)]; sn = lambda t: hidup(t, 2.52, 2.60, 3.10, 3.22)
    def sr(i):
        def f(t, W):
            q = sn(t); v, e = F[i](t, W)
            if q < .03 or e is None: return NOL
            d = e[1] - e[0]; l = np.linalg.norm(d); k = q * (1 + .25 * sin(70 * t + 2 * i)); return e[0], rangka_y(d / l), A(k, l, k)
        return f
    def sg(t, W): q = hidup(t, 2.30, 2.55, 3.20, 3.50); return (SX + A(0, .02, 0), ry(80 * t), .95 * q * (1 + .04 * sin(20 * t))) if q > .03 else NOL
    def bl_(t, W): a, b = hidup(t, 2.56, 3.02, 3.06, 3.12), hidup(t, 3.04, 3.14, 3.22, 3.60); return (A(0, .95, 2.45), rz(160 * t), .9 * a * (1 + .08 * sin(50 * t)) + 2.7 * b) if a + b > .03 else NOL
    TK.FPS["Kawanan_Drone"] = 60; susun_alat("Kawanan_Drone", T, K, TG, jari=("kiri",), jari_kunci={"kiri": [(0, (.14, .2, .1)), (.40, (.06, .75, .5)), (1.24, (.06, .75, .5)), (1.62, (.5, .6, .4)), (T, (.14, .2, .1))]}, efek_sendiri={**{f"efek_padat_drone_{i + 1}": (lambda i: lambda t, W: F[i](t, W)[0])(i) for i in range(ND)}, **{f"efek_sinar_{i + 1}": sr(i) for i in range(ND)}, "efek_segi": sg, "efek_bola": bl_, "efek_kejut": cincin([(.80, 0, .8), (2.56, SX[2], 1.0), (3.08, SX[2], 1.8), (3.34, SX[2], 1.5)], .55), **percik_sekali(lambda W: A(0, .95, 2.45), [(2.60, 1.6, 1.0), (3.08, 4.2, 2.6), (3.36, 3.6, 2.2)], jatuh=.10)})
def ombak_malam():
    """merendah dan menyapu kedua tangan ke belakang, mengayun ke atas: lapis-lapis laut malam naik dari kaki ke depan; mendorong kedua telapak: ombak besar bergulung maju dan pecah"""
    T = 5.0; a0 = T_((0, -.150, -.040), (8, -10, 0), (18, -12, 0), kn=KN(-.150, toleh=-30), kr=KR(.130), pd=(1, 0, 8), **dua(-34, 34, 0, 24)); a1 = {**a0, "geser": (0, -.166, -.052), "badan": (21, -14, 0)}; b0 = T_((0, .004, .020), (-3, 0, 0), (-12, 0, 0), kn=KN(-.100, toleh=-26), kr=KR(.120), pd=(1, 0, -14), rahang=10, **dua(146, 36, 0, 18)); b1 = {**b0, "geser": (0, -.008, .016), **dua(138, 46, 0, 24)}
    c0 = T_((0, -.090, -.030), (2, -18, 0), (-2, -18, 0), kn=KN(-.170, toleh=-34), kr=KR(.110), pd=(1, 0, -2), **dua(42, 30, 0, 118, TB_, tangan=(-24, 0, 0))); d0 = lambda k=0: T_((.004, -.145 - .010 * k, .140), (8, 6, 0), (16 + 3 * k, 4, 0), kn=KN(-.170, toleh=-14, jin=32), kr=KR(.300), pd=(1, 0, 0), rahang=14, **dua(88 - 3 * k, 6, 0, 8, TB_, tangan=(-28, 0, 0)))
    K = [(0, D0), (.42, a0), (.62, a1), (1.10, b0), (1.78, b1), (2.14, c0), (2.28, {**c0, "geser": (0, -.098, -.036)}), (2.46, d0()), (2.58, d0(1)), (3.50, d0(.2)), (4.20, T_((0, -.050, .050), (2, 0, 0), (2, 0, 0), kn=KN(-.090, toleh=-18, jin=8), kr=KR(.150), pd=(1, 0, 0), **dua(18, 26, 0, 34))), (T, D0)]
    def lp(i):
        z0 = .55 + .20 * i; kk = .55 + .45 * sin(math.pi * min(1, (i + 2) / (NL_ + 1)))
        def f(t, W):
            t0 = .70 + .055 * i; a = naik_(t, t0, t0 + .40) * (1 - naik_(t, 3.30 + .05 * i, 3.75 + .05 * i))
            if a < .02: return NOL
            g1 = .5 + .5 * sin(3.6 * t - .62 * i); h = a * kk * (.42 + .48 * g1 + .55 * math.exp(-((z0 - (.6 + 2.9 * max(0, t - 2.42))) / .55) ** 2) * (t > 2.42)); return A(.16 * sin(1.7 * t + i * 1.9), 0, z0 + .10 * sin(2.2 * t - .5 * i)), np.eye(3), A(1.0 + .05 * i, max(.03, h), 1)
        return f
    def om(t, W):
        q = naik_(t, 2.10, 2.62) * (1 - naik_(t, 3.42, 3.72))
        if q < .03: return NOL
        u = naik_(t, 2.40, 3.50); return A(0, -.04, .70 + 2.15 * u), rx(18 * naik_(t, 3.10, 3.62)), A(.75 + .30 * u, 1.05 * q * (.55 + .55 * sin(math.pi * min(1, .18 + .62 * u))), .80 + .35 * u) * max(.2, min(1, q * 1.4))
    def bl_(t, W): a = hidup(t, .30, .60, .90, 1.10); b = hidup(t, 3.42, 3.52, 3.62, 4.0); return (A(0, .10, .25), rz(90 * t), .8 * a) if a > .03 else (A(0, .55, 3.05), rz(90 * t), 2.6 * b) if b > .03 else NOL
    TK.FPS["Ombak_Malam"] = 60; klip("Ombak_Malam", T, Kurva(K, T), efek_sendiri={**{f"efek_lapis_{i + 1}": lp(i) for i in range(NL_)}, "efek_padat_ombak": om, "efek_bola": bl_, "efek_kejut": cincin([(.64, .1, .9), (1.10, .5, 1.3), (2.48, .5, 1.1), (3.46, 3.0, 2.2), (3.70, 3.0, 1.8)], .6), **percik_sekali(lambda W: A(0, .75, 3.05), [(3.44, 4.6, 2.8), (3.62, 5.0, 3.0), (3.86, 4.2, 2.6)], jatuh=-.30), **hujan(1.1, 2.6, 1.4)})
def gerak():
    TK.PANDANG.update(Kawanan_Drone=(1.05, 1.75), Ombak_Malam=(.95, 1.95)); klip_siap("Diam", "Siaga", "Jalan", "Lari", "Lompat", "Pukul", "Tendang", "Melambai", "Bicara", "Kena"); lari_biasa(36, 80, 22); kawanan_drone(); ombak_malam()
