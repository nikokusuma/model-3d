# kostum.py - 5 kostum Saburo: pendekar pengelana yang tenang, hemat bicara, dan gemar menjahit tambalan haorinya sendiri
from lemari import *; from tokoh import *
def dasar_(): warna(); kepala_()
def alat_(): (balut_tangan(), tangan(warna="tangan"), katana())              # balut tangan dan katana selalu dibawa
def kaus_(w):
    """kaus kaki di antara ujung celana dan sepatu"""
    for n, sd in SISI: X = titik_kaki(sd); padat("kaus_kaki", kapsul(X(0, .062, -.008), X(0, .200, -.008), .0275, .0350), .0042, 420, lambda V, sd=sd: w_kaki(V, sd), "kaus_bawah", garis=.0012)
    cat_polos(kaus_bawah=w)
def pakai(f, kaus=None): return lambda: (dasar_(), f(), kaus and kaus_(kaus), alat_())
GANTI_S = ("tangan", "bilah", "balut_lengan", "sarung_hitam", "gagang", "emas", "emas_tua", "untai", "maple")
KOSTUM = [
    dict(id="gunung_salju", nama="Gunung Salju", ganti=[("#4f6955", "#5a7ba6"), ("#95523f", "#e3e8ee"), ("#c2916c", "#a9bdd6"), ("#9aaa88", "#c6d6ea"), ("#aab79a", "#f2f6fb"), ("#4a403c", "#2f3a52"), ("#7b4030", "#3c4f74"), ("#3b424c", "#333c50"), ("#4c545f", "#46526c"), ("#434a54", "#3a4560"), ("#2b3038", "#262e42"), ("#46597a", "#8f3f46"), ("#a79b82", "#ecd9c4"), ("#a8705c", "#6f86ab"), ("#d9b496", "#dce6f2"), ("#7c3b36", "#33476d"), ("#5a2b28", "#22304c")], lebar=.050, kecuali=GANTI_S),
    dict(id="malam_maple", nama="Malam Maple", ganti=[("#4f6955", "#2d2b38"), ("#95523f", "#8c3038"), ("#c2916c", "#e0a45c"), ("#9aaa88", "#8a5a62"), ("#aab79a", "#e0a45c"), ("#4a403c", "#1d1b22"), ("#7b4030", "#5a2028"), ("#3b424c", "#24242e"), ("#4c545f", "#34343f"), ("#434a54", "#2b2a34"), ("#2b3038", "#1c1b22"), ("#46597a", "#b0662f"), ("#a79b82", "#f0d5a0"), ("#a8705c", "#4a3138"), ("#d9b496", "#c98a5a"), ("#7c3b36", "#2c1f26"), ("#5a2b28", "#1c1418")], lebar=.050, kecuali=GANTI_S),
    dict(id="yukata_ombak", nama="Yukata Ombak", bentuk=pakai(lambda: s_yukata("#3c5472", pola("ombak", "#5f7c9e", "#9db4cc", jarak=.110, a=.75), ("#8c5a3a", "#c9a06a"), "#ece4d4", "#ece4d4", "#4f6955", tangan_=False, simpul=False, sol="#7c6650", tali_kaki="#57463b"))),
    dict(id="silat_hutan", nama="Silat Hutan Pinus", bentuk=pakai(lambda: s_silat("#37473c", "#c9a45a", "#95523f", ("#5a3328", "#c9a45a", "#ecd79c"), False, "#2b302c", ("maple", "#c8603c", "#c9a45a"), tangan_=False))),
    dict(id="batik_gunungan", nama="Batik Daun Gunung", bentuk=pakai(lambda: (s_batik("#5c3a2c", [pola("parang", "#8a5a3c", "#c99a62", jarak=.085, a=.55), pola("maple", "#d9a45a", "#8c4a2c", .0165, .070, 9)], "#2c2e33", False, True, "#d8b878", ("#3d2c24", "#1b1614", None, None, "#c9a45a"), tangan_=False), k_sabuk("#d6d4cd", .806, .034, "#b9babb")), "#4f6955")),
]
