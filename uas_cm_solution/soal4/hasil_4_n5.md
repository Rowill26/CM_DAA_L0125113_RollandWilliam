==============================================================================
INSTANSI (generator proyek, seed 1000, n = 5, m = 3, L = 3)
==============================================================================
Jarak murid–sekolah (km) dan daftar pilihan jujur (L = 3):

| Murid | S1 | S2 | S3 | Pilihan 1 | Pilihan 2 | Pilihan 3 |
|---|---|---|---|---|---|---|
| M1 | 9.10 | 10.09 | 7.12 | S3 | S2 | S1 |
| M2 | 6.75 | 16.60 | 4.27 | S3 | S1 | S2 |
| M3 | 5.65 | 17.25 | 3.34 | S3 | S1 | S2 |
| M4 | 14.56 | 4.96 | 12.25 | S2 | S3 | S1 |
| M5 | 13.31 | 7.63 | 11.90 | S2 | S3 | S1 |

Kuota: S1 = 2, S2 = 2, S3 = 1
Mutu sekolah: S1 = 0.20, S2 = 0.63, S3 = 0.65
Urutan prioritas sekolah (jarak terdekat dahulu):
  S1: M3 > M2 > M1 > M5 > M4
  S2: M4 > M5 > M1 > M2 > M3
  S3: M3 > M2 > M1 > M5 > M4

==============================================================================
ALGORITMA TIM
==============================================================================
Jejak DA per putaran (dibuat ulang untuk tabel manual):
  Putaran 1: S2: pelamar ['M4', 'M5'], tahan ['M4', 'M5'], tolak []; S3: pelamar ['M1', 'M2', 'M3'], tahan ['M3'], tolak ['M2', 'M1']
  Putaran 2: S1: pelamar ['M2'], tahan ['M2'], tolak []; S2: pelamar ['M1'], tahan ['M4', 'M5'], tolak ['M1']
  Putaran 3: S1: pelamar ['M1'], tahan ['M2', 'M1'], tolak []
DA (fungsi tim)     : (1,1,3,2,2), jumlah lamaran = 8, total peringkat = 8, stabil = True
DA (versi putaran)  : 3 putaran, 8 lamaran
Boston (fungsi tim) : (1,1,3,2,2), jumlah lamaran = 8, total peringkat = 8, stabil = True

==============================================================================
A* PADA RUANG STATUS
==============================================================================
 1. Simpul-E ( ) g=0 f=5: ekspansi
      M1→S3: g=1, h=6, f=7
      M1→S2: g=2, h=4, f=6
      M1→S1: g=3, h=4, f=7
      M1→∅: g=4, h=4, f=8
 2. Simpul-E (2) g=2 f=6: ekspansi
      M2→S3: g=3, h=4, f=7
      M2→S1: g=4, h=3, f=7
      M2→S2: g=5, h=5, f=10
      M2→∅: g=6, h=3, f=9
 3. Simpul-E (3) g=1 f=7: ekspansi
      M2→S1: dipangkas (M2 iri pada M1 di S3)
      M2→S2: dipangkas (M2 iri pada M1 di S3)
      M2→∅: dipangkas (M2 iri pada M1 di S3)
 4. Simpul-E (1) g=3 f=7: ekspansi
      M2→S3: g=4, h=4, f=8
      M2→S1: g=5, h=3, f=8
      M2→S2: dipangkas (M2 iri pada M1 di S1)
      M2→∅: dipangkas (M2 iri pada M1 di S1)
 5. Simpul-E (2,3) g=3 f=7: ekspansi
      M3→S1: dipangkas (M3 iri pada M2 di S3)
      M3→S2: dipangkas (M3 iri pada M2 di S3)
      M3→∅: dipangkas (M3 iri pada M2 di S3)
 6. Simpul-E (2,1) g=4 f=7: ekspansi
      M3→S3: g=5, h=2, f=7
      M3→S1: g=6, h=2, f=8
      M3→S2: dipangkas (M3 iri pada M2 di S1)
      M3→∅: dipangkas (M3 iri pada M2 di S1)
 7. Simpul-E (2,1,3) g=5 f=7: ekspansi
      M4→S2: g=6, h=3, f=9
      M4→S1: dipangkas (M4 iri pada M1 di S2)
      M4→∅: dipangkas (M4 iri pada M1 di S2)
 8. Simpul-E (∅) g=4 f=8: ekspansi
      M2→S3: g=5, h=4, f=9
      M2→S1: g=6, h=3, f=9
      M2→S2: dipangkas (M1 iri pada M2 di S2)
      M2→∅: g=8, h=3, f=11
 9. Simpul-E (1,3) g=4 f=8: ekspansi
      M3→S1: dipangkas (M3 iri pada M2 di S3)
      M3→S2: dipangkas (M3 iri pada M1 di S1)
      M3→∅: dipangkas (M3 iri pada M1 di S1)
10. Simpul-E (1,1) g=5 f=8: ekspansi
      M3→S3: g=6, h=2, f=8
      M3→S2: dipangkas (M3 iri pada M1 di S1)
      M3→∅: dipangkas (M3 iri pada M1 di S1)
11. Simpul-E (2,1,1) g=6 f=8: ekspansi
      M4→S2: g=7, h=2, f=9
      M4→S3: dipangkas (M4 iri pada M1 di S2)
      M4→∅: dipangkas (M4 iri pada M1 di S2)
12. Simpul-E (1,1,3) g=6 f=8: ekspansi
      M4→S2: g=7, h=1, f=8
      M4→∅: g=10, h=1, f=11
13. Simpul-E (1,1,3,2) g=7 f=8: ekspansi
      M5→S2: g=8, h=0, f=8
      M5→∅: g=11, h=0, f=11
14. Simpul-E (1,1,3,2,2) g=8 f=8: TUJUAN (stabil) -> berhenti

Hasil A*: (1,1,3,2,2), total peringkat g = 8
Simpul dibangkitkan = 23, diekspansi = 13, aksi dipangkas = 20, waktu = 0.12 ms
Sama dengan DA? True

==============================================================================
UCS PADA RUANG STATUS
==============================================================================

Hasil UCS: (1,1,3,2,2), total peringkat g = 8
Simpul dibangkitkan = 42, diekspansi = 28, aksi dipangkas = 46, waktu = 0.16 ms
Sama dengan DA? True

==============================================================================
UJI KESESUAIAN A* = DA PADA 300 INSTANSI ACAK KECIL (n = 3..7)
==============================================================================
A* menghasilkan penempatan yang sama dengan DA pada 300 dari 300 instansi

==============================================================================
PERTUMBUHAN UPAYA (seed 1000, m = 3, L = 3)
==============================================================================
| n | DA: lamaran | A*: dibangkitkan | A*: diekspansi | UCS: diekspansi | batas atas (L+1)^n |
|---|---|---|---|---|---|
| 4 | 6 | 17 | 8 | 15 | 256 |
| 5 | 8 | 23 | 13 | 28 | 1024 |
| 6 | 10 | 44 | 29 | 50 | 4096 |
| 7 | 8 | 20 | 9 | 47 | 16384 |
| 8 | 12 | 61 | 40 | 98 | 65536 |
| 9 | 13 | 87 | 51 | 132 | 262144 |
| 10 | 17 | 179 | 128 | 220 | 1048576 |
| 11 | 16 | 198 | 136 | 249 | 4194304 |
| 12 | 23 | 384 | 310 | 430 | 16777216 |
