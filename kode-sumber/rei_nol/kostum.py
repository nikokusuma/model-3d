# kostum.py - 5 kostum Rei Nol: perakit mesin uap yang keras kepala dan setia kawan
from lemari import *; from tokoh import *
def dasar_(): warna(); kepala_()
def bersih_kanan():
    """lengan baju kanan berhenti di ban kulit sarung mesin"""
    b1, d = SENDI[KN_][0], ARAH[KN_]
    for b in TK.B:
        if str(b["warna"]).startswith("k_") or b["nama"] in ("lengan",): c = b["V"][b["T"]].mean(1); s = (c - b1) @ d; r = np.linalg.norm(np.cross(c - b1, d), axis=1); m = (s > .099) & (r < .092) & (s < .52); m.any() and buang(b, m)
def manset_(): tabung_lengan(KR_, [(.338, .0300), (.340, .0375), (.352, .0385), (.372, .0360), (.392, .0335), (.396, .0280)], "manset_sarung", "manset_sarung", .0013, 28, rapat=1.6)
def kaus_(w="#4a4036"):
    """kaus kaki di antara ujung celana dan sepatu: kaki tokoh ini panjang"""
    for n, sd in SISI: X = titik_kaki(sd); padat("kaus_kaki", kapsul(X(0, .062, -.008), X(0, .215, -.008), .0275, .0360), .0042, 420, lambda V, sd=sd: w_kaki(V, sd), "kaus_kaki", garis=.0012)
    cat_polos(kaus_kaki=w)
def pakai(f, pendek=False, kaus=None): return lambda: (dasar_(), f(), kaus and kaus_(kaus), pendek and lengan_kulit(pendek, sisi=(KR_,)), bersih_kanan(), manset_(), lengan_mesin(), tangan(warna="tangan"), jam_saku())
def montir():
    """kaos henley krem berlengan pendek, bretel kulit, celana kerja, bot, sabuk kantong"""
    k_atasan(False, .0080, .150, .0560, .0550, .770, .014); kain("k_atas", "#d9cdb6", None, [h_belahan(None, x=.0, y0=1.02), h_kancing([1.105, 1.070, 1.035], "#8a6a3a", r=.0046), h_lengan(.134, .16, "#a5553c"), h_bahu("#a5553c", 1.085, .20)])
    k_dalaman(); k_celana(.150, .012, .010); kain("k_celana", "#4e4a42", None, [h_strip_celana("#8a6a3a", .0016, 2, .004), h_lis_bawah(.150, .020, "#3a362f")]); k_sepatu(.150, "#5b4536", "#1b1614", None, "#634c3b", "#c9b48a")
    f = dada_(False, .0110).atau(kerucut([(.74, .144, .126, .003), (.82, .136, .120, .006), (.90, .129, .115, .009), (.97, .131, .117, .008)]), .03)
    for sd in (-1, 1): tali_jalur("bretel", f, [(sd * .070, .800, .14), (sd * .074, .90, .14), (sd * .078, 1.00, .14), (sd * .080, 1.08, .11), (sd * .082, 1.16, .02), (sd * .070, 1.09, -.10), (sd * .040, .98, -.14), (-sd * .010 + sd * .030, .90, -.14), (sd * .050, .800, -.14)], .0210, .0046, "tali", BADAN, g=.0026, n=60, rapat=1.5, tempel=True); p = A(sd * .0755, .935, permukaan_z(f, sd * .0755, .935) + .0100); jaring("gesper", gesper_(p, tegak_(A(sd * .3, .1, 1)), .0140, .0120, .0026), BADAN, "kuningan", 50, garis=.0009)
    sabuk_()
def penerbang():
    """jaket kulit penerbang berkerah bulu, syal krem, celana khaki, bot tinggi"""
    k_atasan(False, .003, .30, .046, .037, .80, .0, "bulat", kulit_=False); kain("k_atas", "#3c4650"); W_ = "#6b4a36"
    k_jaket(W_, gelap(W_, .55), .745, .352, .062, .052, .016, (.008, .016), False, None, [h_resleting("#c9a45a", .76, 1.10), h_lis_bawah(.745, .034, gelap(W_, .62)), h_lengan(.322, .37, gelap(W_, .62)), h_saku(-.078, .860, .036, .026, None, True), h_saku(.078, .860, .036, .026, None, True), h_strip_lengan("#c9a45a", .0050, .30), cap_ikon("sayap", 0, .990, .062, "#d9b46a", "#f2e2b4", -1), cap_ikon("gerigi", .074, 1.020, .020, "#d9b46a", "#6b4a36")])
    k_kerah_lipat("#e6d8bd", .046, .016, .064, 1.184, .22); k_syal("#e9e2d2", ((1, .26), (1, .19)), .026); k_dalaman(); k_celana(.118, .014); kain("k_celana", "#8d7b5c"); k_sepatu(.205, "#4a3628", "#1b1614", None, None, "#c9a45a")
KOSTUM = [
    dict(id="malam_kota_uap", nama="Malam Kota Uap", ganti=[("#4c5a50", "#2f3a58"), ("#556257", "#38456a"), ("#5d6b60", "#43517a"), ("#44524a", "#28324e"), ("#3f4d44", "#252e48"), ("#555c48", "#7a2f38"), ("#39422e", "#4e1d25"), ("#64483a", "#3a3a46"), ("#493a31", "#33323d"), ("#564438", "#42414e"), ("#574a40", "#5b2a33"), ("#55402f", "#35343f"), ("#5d4534", "#3b3a45"), ("#554032", "#35343f"), ("#5f4837", "#3d3c48"), ("#5d4736", "#3c3b46"), ("#5f4838", "#3e3d48"), ("#5b4536", "#34333d"), ("#654d3c", "#403f4b"), ("#4f3b2e", "#2e2d37"), ("#634c3b", "#4a4956"), ("#695038", "#464552"), ("#a98b55", "#b9c0cc"), ("#c2a35e", "#c8d0dd"), ("#8fae7c", "#9aa9d8"), ("#3f2a1c", "#25242d"), ("#4b2f1e", "#2b2a33"), ("#2e1f18", "#1e1d25")], lebar=.045, kecuali=("tangan", "cangkang_mesin", "kuningan_pelat", "kuningan_pelat2", "pelat_kuning", "untai_tembaga")),
    dict(id="gurun_jam_pasir", nama="Gurun Jam Pasir", ganti=[("#4c5a50", "#a58d68"), ("#556257", "#b59c75"), ("#5d6b60", "#c4ab84"), ("#44524a", "#957d5a"), ("#3f4d44", "#8a734f"), ("#555c48", "#2f7f86"), ("#39422e", "#1f5b62"), ("#64483a", "#7a3f2c"), ("#493a31", "#e2d6bd"), ("#564438", "#cbbc9d"), ("#3a393a", "#6a5a48"), ("#a98b55", "#7a3f2c"), ("#c2a35e", "#7a3f2c"), ("#8fae7c", "#7a5a34"), ("#574a40", "#7a3f2c")], lebar=.045, kecuali=("tangan", "cangkang_mesin", "karet", "kuningan_pelat", "kuningan_pelat2", "pelat_kuning", "untai_tembaga")),
    dict(id="montir_bengkel", nama="Montir Bengkel Uap", bentuk=pakai(montir, .120)),
    dict(id="penerbang_balon", nama="Penerbang Balon Udara", bentuk=pakai(penerbang)),
    dict(id="batik_roda_gigi", nama="Batik Roda Gigi", bentuk=pakai(lambda: (s_batik("#2c3f3a", [pola("kawung", "#5b7a63", "#3c574a", jarak=.060, a=.55), pola("gerigi", "#c9a45a", "#f0dca8", .0150, .060, 5)], "#332c28", False, True, "#d8b25a", ("#4a3628", "#1b1614", None, None, "#c9a45a"), tangan_=False), k_sabuk("#5d4534", .800, .030, "#c9a45a")), False, "#6b5a46")),
]
