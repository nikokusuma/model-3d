# kostum.py - 5 kostum Kaiya: penjaga pantai siber yang tegas, tenang, dan selalu siaga
from lemari import *; from tokoh import *
def dasar_(): warna(); kepala_()
def alat_(k_=1.24): (sarung_(k_), tangan(warna="tangan"))                       # sarung lengan berlayar dan mikrofon selalu dipakai
def kaus_(w="#22252d"):
    """kaus kaki di antara ujung celana dan sepatu: kaki tokoh ini panjang"""
    for n, sd in SISI: X = titik_kaki(sd); padat("kaus_kaki", kapsul(X(0, .062, -.008), X(0, .215, -.008), .0275, .0360), .0042, 420, lambda V, sd=sd: w_kaki(V, sd), "kaus_kaki", garis=.0012)
    cat_polos(kaus_kaki=w)
def pakai(f, w="#22252d", k_=1.24): return lambda: (dasar_(), f(), kaus_(w), alat_(k_))
def pelaut():
    """atasan pelaut berkerah toska, celana panjang putih gading, sabuk, sepatu kanvas"""
    s_pelaut("#eceae4", "#23506a", "#eceae4", "#45cdd4", ("panjang", "#23344c"), ("#eceae4", "#ffffff", None, "#23506a", "#23506a"), True, True, tangan_=False); k_sabuk("#3a3c41", .800, .030, "#b9bec6")
GELAP = ("tangan", "tali", "harnes", "sabuk", "sabuk_pelat", "kulit_kantong", "klip", "bantalan", "sarung_senjata", "pelat_paha", "sol", "mik", "antena", "buku_jari", "pelat_tangan", "ritsleting", "bot", "logam_tua")
KOSTUM = [
    dict(id="fajar_karang", nama="Fajar Karang", ganti=[("#3e4351", "#5a2f45"), ("#525968", "#7a4560"), ("#2c2e35", "#2f2530"), ("#2b2d34", "#2c232d"), ("#3a5a63", "#c8674f"), ("#3f858c", "#e08a62"), ("#2f6f78", "#c8674f"), ("#234f58", "#9a4a3c"), ("#45cdd4", "#ffb04a"), ("#57cfdb", "#ffbe62"), ("#3fb6c6", "#ffac48"), ("#3aa6b8", "#f09a3c"), ("#2f7d90", "#d88a3a"), ("#c3c1bd", "#e9dccb"), ("#9c9b9b", "#c0ae9c"), ("#50545b", "#57505a"), ("#5a5e66", "#625a66"), ("#4a4e55", "#504a54"), ("#4c5057", "#534c57")], lebar=.040, kecuali=GELAP),
    dict(id="patroli_kutub", nama="Patroli Kutub", ganti=[("#3e4351", "#b3bfcc"), ("#525968", "#ccd6e0"), ("#2c2e35", "#5b6675"), ("#2b2d34", "#56616f"), ("#3a5a63", "#2b4f8a"), ("#3f858c", "#4a7fd0"), ("#2f6f78", "#3a68b0"), ("#234f58", "#2b4f8a"), ("#45cdd4", "#5cc0ff"), ("#57cfdb", "#70ccff"), ("#3fb6c6", "#52b4f8"), ("#3aa6b8", "#48a8f0"), ("#2f7d90", "#3f86c8"), ("#c3c1bd", "#eef2f6"), ("#9c9b9b", "#c3ced9"), ("#50545b", "#77828f"), ("#5a5e66", "#848f9c"), ("#4a4e55", "#6d7885"), ("#4c5057", "#707b88")], lebar=.040, kecuali=GELAP),
    dict(id="jas_hujan_pelabuhan", nama="Jas Hujan Pelabuhan", bentuk=pakai(lambda: s_mantel("#d2a036", ("#2f6f78", "#45a0a8"), ("panjang", "#2c2e35"), ("#2b3038", "#16191e"), "#f2ead6", True, tangan_=False, dalam="#3e4351"), k_=1.46)),
    dict(id="pelaut_malam", nama="Pelaut Malam", bentuk=pakai(pelaut, "#eceae4")),
    dict(id="batik_mega_laut", nama="Batik Mega Laut", bentuk=pakai(lambda: (s_batik("#1f3f52", [pola("mega", "#2f7f8c", "#8fd6da", jarak=.105, a=.95)], "#24262d", True, False, "#d9efe9", ("#2b303b", "#14171d", None, None, "#45cdd4"), tangan_=False), k_sabuk("#3a3c41", .800, .030, "#b9bec6")))),
]
