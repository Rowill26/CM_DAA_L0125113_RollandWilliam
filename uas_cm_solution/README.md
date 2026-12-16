# UAS Case Method DAA 2026 — Rolland William Yohanes George (L0125113)

Kode pendukung jawaban Case Method Desain & Analisis Algoritma (individu).
Varian NIM: d1 = 3, d2 = 1, d3 = 4.

| Folder | Isi | Jalankan |
|---|---|---|
| `soal1/` | 1a penelusuran binary & interpolation search; 1b analisis bug + kode perbaikan | `python soal1/penelusuran_1a.py`, `python soal1/soal_1b.py` |
| `soal2/` | 2a branch and bound matriks tereduksi; 2b program dinamis f(k, S); brute force pembanding | `python soal2/soal_2.py` |
| `soal3/` | 3a UCS dan A*; 3b h*(n), admissibility, usulan h(B) | `python soal3/soal_3.py` |
| `soal4/` | Persoalan proyek tim (penempatan murid jalur domisili) sebagai pencarian rute (A*/UCS) vs Deferred Acceptance dan Boston | `python soal4/soal_4.py 5` (instansi utama), `python soal4/soal_4.py 6` |

File `hasil_*.md` / `hasil_*.txt` di tiap folder adalah keluaran dari skrip tersebut.

`soal4/algoritma_tim.py` adalah salinan tanpa perubahan dari `kode/simulasi_ppdb.py`
di repositori tim:
https://github.com/Rowill26/Perbandingan-Algoritma-Gale-Shapley-dan-Boston-Mechanism (commit `1d9d894`).

Kebutuhan: Python 3.13 dan NumPy (`pip install -r requirements.txt`).
Di Windows, kalau karakter seperti ĉ, ∞, atau ∅ tidak tampil dengan benar, jalankan dulu
`$env:PYTHONIOENCODING="utf-8"` di PowerShell.

## Gambar

`python gambar/buat_gambar.py` membangkitkan gambar pohon/graf Soal 2–4 (PNG, 200 dpi) di folder `gambar/` langsung dari skrip solusi.
