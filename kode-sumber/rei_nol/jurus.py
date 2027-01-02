# jurus.py - gerakan Rei Nol: Tinju Uap (roda gigi berputar di sarung lengan, menerjang, tinju uap mendorong roda gigi raksasa), Jam Nol (jam cahaya raksasa terbuka di atas kepala, jarumnya berputar sampai angka nol, empat jarum jam melesat ke sasaran)
from gerak_alat import *; import gerak_alat as GT, efek_jurus as EJ
from efek_kartun import *; from efek_jurus import PUTIH, bintang, percikan, percik_sekali, kejut, taburan, cincin, hujan, tiang, lingkaran
from burung import padatkan; from klip import KEPAL
EFEK_SENDIRI = {}; EM, KM, HJ_, PT_ = lin("#ffa62a"), lin("#ffe2a0"), lin("#46c98f"), lin("#ffffff"); sin, cos, rad = math.sin, math.cos, math.radians; SX = A(0, 0, 2.55); NU, NT_, NG = 7, 4, 3
def gigi(r, n, h, d, lubang):
    """roda gigi pada bidang XY, sumbu +Z"""
    Q = [(r * (1 + h / r * k) * cos(TAU * (i + a) / n), r * (1 + h / r * k) * sin(TAU * (i + a) / n)) for i in range(n) for a, k in ((-.30, 0), (-.17, 1), (.17, 1), (.30, 0))]; m = len(Q); I = [(r * lubang * cos(TAU * k / m), r * lubang * sin(TAU * k / m)) for k in range(m)]; V = np.array([(x, y, z) for z in (d, -d) for L_ in (Q, I) for x, y in L_], float); T = []
    for i in range(m): k = (i + 1) % m; T += [(i, k, m + i), (k, m + k, m + i), (2 * m + i, 3 * m + i, 2 * m + k), (2 * m + k, 3 * m + i, 3 * m + k), (i, 2 * m + i, k), (k, 2 * m + i, 2 * m + k), (m + i, m + k, 3 * m + i), (m + k, 3 * m + k, 3 * m + i)]
    return V, np.array(T)
def roda(r, n, w="#a8843f", w2="#f0cd78", h=.10, d=.040, lubang=.66, jari=5):
    V, T = gigi(r, n, r * h, d, lubang); k = np.clip((np.hypot(V[:, 0], V[:, 1]) / r - .8) / .25, 0, 1)[:, None]; J = [(V, T, lin(w) * (1 - .5 * k) + lin(w2) * .5 * k)]
    for i in range(jari): a = TAU * i / jari; q = A(cos(a), sin(a), 0) * r * .35; B = pipa([q * -.02, q, q * 2.0], r * .055, 4, 7); J.append((B[0], B[1], w))
    J.append((*putar_jaring([(0, -d * 1.3), (r * .17, -d * 1.3), (r * .19, 0), (r * .17, d * 1.3), (0, d * 1.3)], A(0, 0, 0), 14, arah(A(0, 0, 1)))[:2], w2)); return padatkan(J, .0060, "#2a1a10", kuat_=.34)
def uap(benih):
    """gumpalan uap kartun"""
    g = np.random.default_rng(benih); J = []
    for i in range(6): a = TAU * i / 6 + g.uniform(-.3, .3); q = A(cos(a) * .11, sin(a) * .09, g.uniform(-.05, .05)) if i else A(0, 0, .03); J.append((*elip_jaring(q, (.095 * g.uniform(.8, 1.15),) * 3, None, 8, 11)[:2], "#f4f1ea" if i % 2 else "#e2ddd2"))
    return padatkan(J, .0055, "#8b8578", kuat_=.22)
def jarum(pj=1.15):
    """jarum jam berukir: pangkal di titik nol, ujung ke +Y"""
    J = [(*helai([(0, y, 0) for y in np.linspace(0, pj, 9)], [.020, .022, .020, .020, .024, .060, .074, .040, .001], [.016, .018, .016, .016, .018, .022, .022, .016, .001], lambda _: A(0, 0, 1), 26, 7, 1.0)[:2], "#b8924c")]
    for y, r in ((.18 * pj, .060), (.40 * pj, .042)): a = np.linspace(0, TAU, 18, endpoint=False); J.append((*pipa(np.stack([np.cos(a) * r, y + np.sin(a) * r, 0 * a], 1), .012, m=6, acuan=lambda _: A(0, 0, 1), tutup=True)[:2], "#f0cd78"))
    J.append((*elip_jaring(A(0, .70 * pj, .012), (.022, .040, .020), None, 7, 10)[:2], "#46c98f")); J.append((*putar_jaring([(0, -.03), (.045, -.03), (.050, 0), (.045, .03), (0, .03)], A(0, 0, 0), 14, arah(A(0, 0, 1)))[:2], "#8a6a30")); return padatkan(J, .0055, "#2a1a10", kuat_=.34)
hias = lambda c: bintang(c, EJ._r.uniform(.014, .040), (EM, KM, HJ_)[EJ._r.integers(0, 3)], 1.0)
Z1 = lambda p: A(0, 0, 1)
def gr_(P_, w, c, al=.95): P_ = np.array([A(*p) for p in P_]); return EK.pita_efek(P_, Z1, np.full(len(P_), w), c, c, np.full(len(P_), al), 1, 0)
def lk_(r, w, c, al=.95, n=64): return gr_([(r * cos(t), r * sin(t), 0) for t in np.linspace(0, TAU, n + 1)], w, c, al)
def muka_jam():
    """muka jam cahaya berjari-jari 1 pada bidang XY: lingkar ganda, 12 garis angka, 60 titik, roda gigi dalam"""
    th = np.linspace(0, TAU, 49); V = np.array([(0, 0, -.01)] + [(cos(t) * .98, sin(t) * .98, -.01) for t in th]); T = np.array([(0, i, i + 1) for i in range(1, 49)]); C_ = np.r_[HJ_, .0][None].repeat(50, 0); C_[0, 3] = .05; C_[1:, 3] = .34; L_ = [(V, T, C_), lk_(1.0, .022, EM), lk_(.94, .008, PT_), lk_(.70, .007, KM, .9), lk_(.30, .010, EM, .9), lk_(.27, .004, PT_)]
    for i in range(12): a = TAU * i / 12; d = A(sin(a), cos(a), 0); L_.append(gr_([d * .74, d * .90], .018 if i % 3 == 0 else .009, PT_ if i % 3 == 0 else KM)); i % 3 or L_.append(gr_([d * .76, d * .88], .040, EM, .45))
    for i in range(60): a = TAU * i / 60; d = A(sin(a), cos(a), 0); i % 5 and L_.append(gr_([d * .905, d * .925], .004, KM, .9))
    for i in range(10): a = TAU * i / 10; d = A(sin(a), cos(a), 0); L_.append(gr_([d * .30, d * .355], .026, EM, .85))
    return EK.gab(L_)
def jarum_cahaya(pj, w): return EK.gab([gr_([(0, -.14, .01), (0, pj, .01)], w * 2.2, EM, .45), gr_([(0, -.14, .012), (0, pj, .012)], w, PT_, 1.0), gr_([(-w * 2.6, pj * .62, .012), (0, pj * .98, .012), (w * 2.6, pj * .62, .012)], w * .55, KM, 1.0), bintang((0, 0, .015), .09, KM, 1.0)])
def bangun_efek():
    EJ.benih(613); E_ = EFEK_SENDIRI; U_ = [uap(3), uap(8)]; G_ = roda(.34, 13); J_ = jarum()
    for i in range(NU): E_[f"efek_padat_uap_{i + 1}"] = U_[i % 2]
    for i in range(NG): E_[f"efek_padat_gigi_{i + 1}"] = G_
    for i in range(NT_): E_[f"efek_padat_jarum_{i + 1}"] = J_
    E_["efek_gelang"] = EK.gab([lk_(1.0, .050, EM), lk_(.90, .016, PT_)] + [gr_([A(cos(a), sin(a), 0) * 1.0, A(cos(a), sin(a), 0) * 1.22], .085, EM, .9) for a in np.linspace(0, TAU, 11)[:-1]] + [gr_([A(cos(a), sin(a), 0) * .9, A(cos(a), sin(a), 0) * .5], .030, KM, .7) for a in np.linspace(0, TAU, 6)[:-1]])
    E_["efek_jam"] = muka_jam(); E_["efek_jarum_a"] = jarum_cahaya(.80, .016); E_["efek_jarum_b"] = jarum_cahaya(.54, .022); E_["efek_tiang"] = tiang(PT_, KM, EM, 3.2); E_["efek_kejut"] = kejut(EM, KM, hias, 26)
    E_["efek_cahaya"] = EK.gab([EK.halo(A(0, 0, 0), .55, EM, .50, 8, 20), EK.halo(A(0, 0, 0), .22, KM, .9, 8, 16), bintang((0, 0, 0), .30, KM, 1.0, .09)])
    for i in range(3): E_[f"efek_percik_{i + 1}"] = percikan(hias, 16, (.03, .28), EM, .12)
    for i in (1, 2): E_[f"efek_hujan_{i}"] = taburan(hias, 34, 1.1, (.1, 2.3), (-.8, .9))
bangun_efek()
TB_ = (.03, .06, .02); TUNJUK = (.02, 1.0, .75)
def L(n, a, b, c, s, j=TB_, **x): return {f"lengan_{n}": (a, b, c), f"siku_{n}": s, f"jari_{n}": j, **{f"{k}_{n}": v for k, v in x.items()}}
ka = lambda *a, **x: L("kanan", *a, **x); ki = lambda *a, **x: L("kiri", *a, **x); dua = lambda *a, **x: {**L("kanan", *a, **x), **L("kiri", *a, **x)}
pusat_tangan = lambda W, n="kanan", r=.07: W[f"tangan_{n}"][:3, 3] + W[f"tangan_{n}"][:3, :3] @ (ARAH[n] * r)
def tinju_uap():
    """merendah, tangan kiri menahan lengan mesin, roda gigi cahaya berputar makin cepat; melangkah menerjang; tinju lurus: uap menyembur, roda gigi raksasa terdorong berputar ke sasaran"""
    T = 3.4; a0 = T_((0, -.110, -.040), (4, -34, 0), (8, -22, 0), kn=KN(-.170, toleh=-38), kr=KR(.120), pd=(1, 0, 2), **ka(-22, 30, 0, 104, KEPAL), **ki(46, -26, 34, 74)); a1 = {**a0, "geser": (-.004, -.128, -.054), "badan": (10, -27, 0), **ka(-32, 32, 0, 108, KEPAL)}
    m0 = T_((0, -.070, .120), (10, -10, 0), (14, -14, 0), kn=(-.016, .070, .10, -12, 0, 20, .7), kr=KR(.150), pd=(1, 0, 0), **ka(-24, 30, 0, 110, KEPAL), **ki(64, 6, 8, 30)); h0 = T_((.004, -.150, .330), (8, 30, 0), (12, 26, 0), kn=KN(-.060, toleh=-16, jin=38), kr=KR(.520), pd=(1, 0, 0), rahang=16, **ka(88, 4, 0, 4, KEPAL), **ki(-18, 36, 0, 82, KEPAL)); h1 = {**h0, "geser": (.004, -.162, .346), "badan": (15, 30, 0)}
    K = [(0, D0), (.36, a0), (.60, a1), (.98, {**a1, "geser": (-.002, -.134, -.060)}), (1.12, m0), (1.25, h0), (1.34, h1), (1.95, {**h1, "geser": (.004, -.154, .340)}), (2.50, T_((0, -.050, .140), (3, 4, 0), (2, 2, 0), kn=KN(-.030, y=.016, toleh=-14, jin=10), kr=KR(.240, y=.006), **ka(20, 24, 0, 46, KEPAL), **ki(10, 22, 0, 40))), (T, D0)]
    def gl(t, W):
        q = hidup(t, .34, .62, 1.24, 1.34)
        if q < .03: return NOL
        M = W["lengan_bawah_kanan"]; d = M[:3, :3] @ ARAH["kanan"]; p = M[:3, 3] + d * (.10 + .05 * sin(3 * t)); z = nrm(d); x = nrm(np.cross(A(0, 1, .01), z)); return p, np.stack([x, np.cross(z, x), z], 1) @ rz(300 * t + 420 * max(0, t - .5) ** 2), .165 * q * (1 + .10 * sin(20 * t))
    def rd(i):
        rr, x0, y0, tt = ((1.75, 0, 1.00, 0), (.95, -.72, 1.28, .07), (.95, .72, .74, .12))[i]
        def f(t, W):
            t0 = 1.23 + tt; q = naik_(t, t0, t0 + .12) * (1 - naik_(t, 2.02 + tt, 2.30 + tt))
            if q < .03: return NOL
            u = naik_(t, t0, t0 + .62); return A(x0 * u, y0, .95 + 1.65 * u), ry(-14 + 10 * i) @ rz((-1, 1, 1)[i] * 620 * (t - t0) * 1.75 / rr), rr * q
        return f
    def up(i):
        g = np.random.default_rng(40 + i); a = g.uniform(-1, 1, 3); t0 = (.62, .84, 1.24, 1.26, 1.28, 1.31, 1.34)[i]; depan = i > 1
        def f(t, W):
            u = (t - t0) / (.95 if depan else .60)
            if not 0 < u < 1: return NOL
            p0 = pusat_tangan(W) if depan else W["lengan_bawah_kanan"][:3, 3]; p0 = f.p0 = p0 if f.p0 is None or u < .03 else f.p0; d = A(a[0] * .55, .10 + .30 * a[1], .55 + .95 * (i - 1) / 5) if depan else A(-.28, .30, -.12 - .1 * a[2]); e = 1 - (1 - u) ** 2.2; return p0 + d * e + A(0, .22 * u * u, 0), rz(80 * a[2] + 60 * u), (.55 + 1.55 * e) * (1 - max(0, u - .55) / .45) ** .8 * (1.0 if depan else .55)
        f.p0 = None; return f
    def chy(t, W): a, b = hidup(t, .40, .70, 1.10, 1.24), hidup(t, 1.22, 1.27, 1.36, 1.60); return (pusat_tangan(W), rz(200 * t), .42 * a + 1.25 * b) if a + b > .03 else NOL
    TK.FPS["Tinju_Uap"] = 60; klip("Tinju_Uap", T, Kurva(K, T), efek_sendiri={"efek_gelang": gl, "efek_cahaya": chy, **{f"efek_padat_gigi_{i + 1}": rd(i) for i in range(NG)}, **{f"efek_padat_uap_{i + 1}": up(i) for i in range(NU)}, "efek_kejut": cincin([(.62, 0, .7), (1.26, .60, 1.3), (1.58, 2.0, 1.4), (1.90, 2.6, 1.8)], .5), **percik_sekali(lambda W: A(0, 1.0, 2.45), [(1.30, 1.9, 1.6), (1.62, 2.7, 2.2), (1.90, 3.2, 2.6)], jatuh=.16)})
def jam_nol():
    """membuka telapak kiri di depan dada (jam saku menyala), mengangkatnya: jam cahaya terbuka di atas kepala; jarumnya berputar makin cepat lalu berhenti di nol; menunjuk ke depan: empat jarum jam melesat"""
    T = 5.6; a0 = T_((0, -.030, .006), (2, 4, 0), (8, 6, 0), kn=KN(-.060, toleh=-20), kr=KR(.070), kepala=(16, 6, 0), pd=(.2, 0, 10), **ki(40, 2, 34, 96, (.18, .22, .10), tangan=(-14, 0, 0)), **ka(4, 16, 0, 26)); a1 = {**a0, "geser": (0, -.034, .008)}
    b0 = T_((0, -.010, -.020), (-3, -4, 0), (-10, -6, 0), kn=KN(-.090, toleh=-24), kr=KR(.090, toleh=14), pd=(1, 0, -26), **ki(158, 16, 0, 10, TB_, tangan=(-16, 0, 0)), **ka(12, 30, 0, 44, KEPAL)); b1 = {**b0, "geser": (0, -.018, -.022), **ki(154, 20, 0, 14, TB_, tangan=(-16, 0, 0))}
    c0 = T_((0, -.060, -.030), (2, -24, 0), (-4, -22, 0), kn=KN(-.170, toleh=-36), kr=KR(.110), pd=(1, 0, -6), **ka(112, 40, 0, 66, TUNJUK), **ki(26, 34, 0, 40)); d0 = lambda k=0: T_((.004, -.110 - .008 * k, .090), (6, 22, 0), (10 + 3 * k, 20, 0), kn=KN(-.180, toleh=-16, jin=26), kr=KR(.240), pd=(1, 0, 0), rahang=10, **ka(92 - 3 * k, 10, 0, 3, TUNJUK), **ki(-18, 36, 0, 60, KEPAL))
    K = [(0, D0), (.46, a0), (.86, a1), (1.24, b0), (2.10, b1), (2.52, c0), (2.66, {**c0, "geser": (0, -.068, -.036)}), (2.82, d0()), (2.92, d0(1)), (3.14, d0()), (3.24, d0(1)), (3.46, d0()), (3.56, d0(1)), (3.86, d0(-.5)), (4.00, d0(1.6)), (4.50, d0(.4)), (5.05, T_((0, -.030, .030), (0, 2, 0), (0, 0, 0), kn=KN(-.060, toleh=-16), kr=KR(.110), pd=(1, 0, 0), **dua(8, 24, 0, 30))), (T, D0)]
    PJ_ = A(0, 2.42, -.10); RJ = rx(16); sk = lambda t: .80 * hidup(t, .98, 1.50, 4.35, 4.80)
    def jm(t, W): q = sk(t); return (PJ_, RJ @ rz(40 * (1 - naik_(t, .98, 1.7))), q * (1 + .025 * sin(40 * t) * hidup(t, 2.7, 2.8, 4.1, 4.3))) if q > .02 else NOL
    def pt(t, kali): u = np.clip((t - 1.45) / (2.62 - 1.45), 0, 1); return -360 * kali * (u * u * (3 - 2 * u)) + (150 if kali > 2 else 60) * (1 - naik_(t, 1.3, 1.8)) * 0 - 360 * (1 if t > 2.7 else 0) * naik_(t, 4.05, 4.4)
    def jr(kali, z): return lambda t, W: (PJ_ + RJ @ A(0, 0, z), RJ @ rz(pt(t, kali) + (130 if kali > 2 else -70) * (1 - naik_(t, 1.45, 2.40))), sk(t)) if sk(t) > .02 else NOL
    TL_ = ((2.84, (-.34, .0)), (3.16, (.34, .12)), (3.48, (-.02, -.22)), (3.90, (0, .05)))
    def tb(i):
        t0, (dx, dz) = TL_[i]; a = TAU * (i * .25 + .125); s1 = 1.0 if i < 3 else 1.75; q0 = PJ_ + RJ @ A(.62 * sin(a), .62 * cos(a), .10) if i < 3 else PJ_ + A(0, 0, .15); tj = SX + A(dx, .16 * s1, dz)
        def f(t, W):
            if not t0 - .40 < t < 4.75: return NOL
            d = nrm(tj - q0); u = np.clip((t - t0) / .15, 0, 1); q = naik_(t, t0 - .40, t0 - .15) * (1 - naik_(t, 4.40, 4.72)); p = q0 + A(0, .10, -.05) * (1 - u) * naik_(t, t0 - .3, t0) + (tj - q0) * u ** 1.3; gt = .012 * sin(90 * (t - t0)) * math.exp(-9 * max(0, t - t0 - .15)) if t > t0 + .15 else 0; R = rangka_y(d); return p - R[:, 1] * 1.15 * s1 * (1 - .10) + A(gt, 0, 0), R @ ry(900 * np.clip(t - t0 + .05, 0, .22)), s1 * q
        return f
    def gg(i):
        def f(t, W): q = sk(t) / .80; a = rad((128, 232, 0)[i]); k = (.62, .62, .46)[i]; r = .80 * 1.02 + .34 * k * 1.02; return (PJ_ + RJ @ A(sin(a) * r, cos(a) * r, -.05), RJ @ rz((1, 1, 1.35)[i] * (150 * t + 700 * max(0, t - 1.5) ** 2 * (t < 2.62) + 700 * 1.12 ** 2 * (t >= 2.62))), k * q) if q > .03 else NOL
        return f
    def chy(t, W):
        a, b = hidup(t, .40, .62, .96, 1.14), hidup(t, 2.55, 2.64, 2.80, 3.0); c = hidup(t, 3.98, 4.06, 4.20, 4.60)
        return (pusat_tangan(W, "kiri") + A(0, .05, .03), rz(120 * t), .55 * a) if a > .03 else (SX + A(0, .5, 0), rz(160 * t), 2.2 * c) if c > .03 else (PJ_ + RJ @ A(0, 0, .06), RJ, 1.5 * b) if b > .03 else NOL
    def tg(t, W): q = hidup(t, 4.04, 4.12, 4.30, 4.66); return (SX, ry(200 * t), A(.3 + .95 * q, .95, .3 + .95 * q)) if q > .02 else NOL
    TK.FPS["Jam_Nol"] = 60; klip("Jam_Nol", T, Kurva(K, T), efek_sendiri={"efek_jam": jm, "efek_jarum_a": jr(5, .03), "efek_jarum_b": jr(2, .045), **{f"efek_padat_gigi_{i + 1}": gg(i) for i in range(NG)}, **{f"efek_padat_jarum_{i + 1}": tb(i) for i in range(NT_)}, "efek_cahaya": chy, "efek_tiang": tg, "efek_kejut": cincin([(.90, 0, .8), (2.99, SX[2], .9), (3.31, SX[2], 1.0), (3.63, SX[2], 1.1), (4.05, SX[2], 2.0)], .55), **percik_sekali(lambda W: SX + A(0, .35, 0), [(2.99, 2.0, 1.6), (3.63, 2.6, 2.0), (4.05, 4.4, 2.8)], jatuh=-.20), **hujan(4.0, 4.9, SX[2])})
def gerak():
    TK.PANDANG.update(Tinju_Uap=(1.05, 1.60), Jam_Nol=(1.05, 2.00)); klip_siap("Diam", "Siaga", "Jalan", "Lari", "Lompat", "Pukul", "Tendang", "Melambai", "Bicara", "Kena"); lari_biasa(38, 80, 22); tinju_uap(); jam_nol()
