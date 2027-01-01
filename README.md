# Koleksi Model 3D

Model 3D ber-rig (GLB) untuk aplikasi dan game Portal THB. Disalin dari `thbwebapp/thb`, folder `3Dmodel`.

- `index.html`: halaman pratinjau. `models.json`: daftar model dan nomor versi.
- `models/<kategori>/`: berkas GLB dan gambar pratinjau. Jangan mengganti nama berkas; aplikasi memuatnya langsung.
- Semua GLB disimpan ringkas (meshopt): aplikasi wajib memakai `GLTFLoader` dengan `setMeshoptDecoder`.
- `kode-sumber/`: kode pembuat model.
