==============================================================================
INSTANSI (generator proyek, seed 1000, n = 6, m = 3, L = 3)
==============================================================================
Jarak murid–sekolah (km) dan daftar pilihan jujur (L = 3):

| Murid | S1 | S2 | S3 | Pilihan 1 | Pilihan 2 | Pilihan 3 |
|---|---|---|---|---|---|---|
| M1 | 10.09 | 7.12 | 6.36 | S2 | S3 | S1 |
| M2 | 16.60 | 4.27 | 9.98 | S2 | S3 | S1 |
| M3 | 17.25 | 3.34 | 10.84 | S2 | S3 | S1 |
| M4 | 4.96 | 12.25 | 3.00 | S3 | S1 | S2 |
| M5 | 7.63 | 11.90 | 8.44 | S3 | S1 | S2 |
| M6 | 19.18 | 2.78 | 14.19 | S2 | S3 | S1 |

Kuota: S1 = 2, S2 = 2, S3 = 2
Mutu sekolah: S1 = 0.65, S2 = 0.90, S3 = 0.97
Urutan prioritas sekolah (jarak terdekat dahulu):
  S1: M4 > M5 > M1 > M2 > M3 > M6
  S2: M6 > M3 > M2 > M1 > M5 > M4
  S3: M4 > M1 > M5 > M2 > M3 > M6

==============================================================================
ALGORITMA TIM
==============================================================================
Jejak DA per putaran (dibuat ulang untuk tabel manual):
  Putaran 1: S2: pelamar ['M1', 'M2', 'M3', 'M6'], tahan ['M6', 'M3'], tolak ['M2', 'M1']; S3: pelamar ['M4', 'M5'], tahan ['M4', 'M5'], tolak []
  Putaran 2: S3: pelamar ['M1', 'M2'], tahan ['M4', 'M1'], tolak ['M5', 'M2']
  Putaran 3: S1: pelamar ['M2', 'M5'], tahan ['M5', 'M2'], tolak []
DA (fungsi tim)     : (3,1,2,3,1,2), jumlah lamaran = 10, total peringkat = 10, stabil = True
DA (versi putaran)  : 3 putaran, 10 lamaran
Boston (fungsi tim) : (1,1,2,3,3,2), jumlah lamaran = 10, total peringkat = 10, stabil = False

==============================================================================
A* PADA RUANG STATUS
==============================================================================
 1. Simpul-E ( ) g=0 f=6: ekspansi
      M1→S2: g=1, h=5, f=6
      M1→S3: g=2, h=5, f=7
      M1→S1: g=3, h=5, f=8
      M1→∅: g=4, h=5, f=9
 2. Simpul-E (2) g=1 f=6: ekspansi
      M2→S2: g=2, h=6, f=8
      M2→S3: dipangkas (M2 iri pada M1 di S2)
      M2→S1: dipangkas (M2 iri pada M1 di S2)
      M2→∅: dipangkas (M2 iri pada M1 di S2)
 3. Simpul-E (3) g=2 f=7: ekspansi
      M2→S2: g=3, h=4, f=7
      M2→S3: g=4, h=6, f=10
      M2→S1: g=5, h=4, f=9
      M2→∅: g=6, h=4, f=10
 4. Simpul-E (3,2) g=3 f=7: ekspansi
      M3→S2: g=4, h=4, f=8
      M3→S3: dipangkas (M3 iri pada M2 di S2)
      M3→S1: dipangkas (M3 iri pada M2 di S2)
      M3→∅: dipangkas (M3 iri pada M2 di S2)
 5. Simpul-E (1) g=3 f=8: ekspansi
      M2→S2: g=4, h=4, f=8
      M2→S3: dipangkas (M1 iri pada M2 di S3)
      M2→S1: g=6, h=4, f=10
      M2→∅: g=7, h=4, f=11
 6. Simpul-E (2,2) g=2 f=8: ekspansi
      M3→S3: dipangkas (M3 iri pada M1 di S2)
      M3→S1: dipangkas (M3 iri pada M1 di S2)
      M3→∅: dipangkas (M3 iri pada M1 di S2)
 7. Simpul-E (3,2,2) g=4 f=8: ekspansi
      M4→S3: g=5, h=5, f=10
      M4→S1: dipangkas (M4 iri pada M1 di S3)
      M4→∅: dipangkas (M4 iri pada M1 di S3)
 8. Simpul-E (1,2) g=4 f=8: ekspansi
      M3→S2: g=5, h=4, f=9
      M3→S3: dipangkas (M1 iri pada M3 di S3)
      M3→S1: dipangkas (M3 iri pada M2 di S2)
      M3→∅: dipangkas (M3 iri pada M2 di S2)
 9. Simpul-E (∅) g=4 f=9: ekspansi
      M2→S2: g=5, h=4, f=9
      M2→S3: dipangkas (M1 iri pada M2 di S3)
      M2→S1: dipangkas (M1 iri pada M2 di S1)
      M2→∅: g=8, h=4, f=12
10. Simpul-E (3,1) g=5 f=9: ekspansi
      M3→S2: g=6, h=3, f=9
      M3→S3: dipangkas (M2 iri pada M3 di S3)
      M3→S1: g=8, h=3, f=11
      M3→∅: g=9, h=3, f=12
11. Simpul-E (1,2,2) g=5 f=9: ekspansi
      M4→S3: g=6, h=3, f=9
      M4→S1: g=7, h=3, f=10
      M4→∅: dipangkas (M4 iri pada M1 di S1)
12. Simpul-E (∅,2) g=5 f=9: ekspansi
      M3→S2: g=6, h=4, f=10
      M3→S3: dipangkas (M1 iri pada M3 di S3)
      M3→S1: dipangkas (M1 iri pada M3 di S1)
      M3→∅: dipangkas (M3 iri pada M2 di S2)
13. Simpul-E (3,1,2) g=6 f=9: ekspansi
      M4→S3: g=7, h=3, f=10
      M4→S1: dipangkas (M4 iri pada M1 di S3)
      M4→S2: dipangkas (M4 iri pada M1 di S3)
      M4→∅: dipangkas (M4 iri pada M1 di S3)
14. Simpul-E (1,2,2,3) g=6 f=9: ekspansi
      M5→S3: dipangkas (M1 iri pada M5 di S3)
      M5→S1: g=8, h=2, f=10
      M5→∅: dipangkas (M5 iri pada M1 di S1)
15. Simpul-E (3,3) g=4 f=10: ekspansi
      M3→S2: g=5, h=5, f=10
      M3→S1: g=7, h=5, f=12
      M3→∅: g=8, h=5, f=13
16. Simpul-E (3,∅) g=6 f=10: ekspansi
      M3→S2: g=7, h=3, f=10
      M3→S3: dipangkas (M2 iri pada M3 di S3)
      M3→S1: dipangkas (M2 iri pada M3 di S1)
      M3→∅: g=10, h=3, f=13
17. Simpul-E (1,1) g=6 f=10: ekspansi
      M3→S2: g=7, h=3, f=10
      M3→S3: dipangkas (M1 iri pada M3 di S3)
      M3→∅: g=10, h=3, f=13
18. Simpul-E (3,2,2,3) g=5 f=10: ekspansi
      M5→S1: g=7, h=3, f=10
      M5→∅: g=9, h=3, f=12
19. Simpul-E (1,2,2,1) g=7 f=10: ekspansi
      M5→S3: dipangkas (M1 iri pada M5 di S3)
      M5→∅: dipangkas (M5 iri pada M1 di S1)
20. Simpul-E (∅,2,2) g=6 f=10: ekspansi
      M4→S3: g=7, h=3, f=10
      M4→S1: g=8, h=3, f=11
      M4→∅: g=10, h=3, f=13
21. Simpul-E (3,1,2,3) g=7 f=10: ekspansi
      M5→S1: g=9, h=1, f=10
      M5→S2: dipangkas (M1 iri pada M5 di S2)
      M5→∅: dipangkas (M5 iri pada M2 di S1)
22. Simpul-E (1,2,2,3,1) g=8 f=10: ekspansi
      M6→S3: dipangkas (M1 iri pada M6 di S3)
      M6→∅: dipangkas (M6 iri pada M2 di S2)
23. Simpul-E (3,3,2) g=5 f=10: ekspansi
      M4→S1: dipangkas (M4 iri pada M1 di S3)
      M4→S2: dipangkas (M4 iri pada M1 di S3)
      M4→∅: dipangkas (M4 iri pada M1 di S3)
24. Simpul-E (3,∅,2) g=7 f=10: ekspansi
      M4→S3: g=8, h=3, f=11
      M4→S1: dipangkas (M4 iri pada M1 di S3)
      M4→S2: dipangkas (M4 iri pada M1 di S3)
      M4→∅: dipangkas (M4 iri pada M1 di S3)
25. Simpul-E (1,1,2) g=7 f=10: ekspansi
      M4→S3: g=8, h=2, f=10
      M4→S2: dipangkas (M4 iri pada M1 di S1)
      M4→∅: dipangkas (M4 iri pada M1 di S1)
26. Simpul-E (3,2,2,3,1) g=7 f=10: ekspansi
      M6→S1: dipangkas (M6 iri pada M2 di S2)
      M6→∅: dipangkas (M6 iri pada M2 di S2)
27. Simpul-E (∅,2,2,3) g=7 f=10: ekspansi
      M5→S3: dipangkas (M1 iri pada M5 di S3)
      M5→S1: g=9, h=2, f=11
      M5→∅: g=11, h=2, f=13
28. Simpul-E (3,1,2,3,1) g=9 f=10: ekspansi
      M6→S2: g=10, h=0, f=10
      M6→∅: dipangkas (M6 iri pada M3 di S2)
29. Simpul-E (1,1,2,3) g=8 f=10: ekspansi
      M5→S3: dipangkas (M1 iri pada M5 di S3)
      M5→S2: dipangkas (M5 iri pada M1 di S1)
      M5→∅: dipangkas (M5 iri pada M1 di S1)
30. Simpul-E (3,1,2,3,1,2) g=10 f=10: TUJUAN (stabil) -> berhenti

Hasil A*: (3,1,2,3,1,2), total peringkat g = 10
Simpul dibangkitkan = 44, diekspansi = 29, aksi dipangkas = 51, waktu = 0.24 ms
Sama dengan DA? True

==============================================================================
UCS PADA RUANG STATUS
==============================================================================

Hasil UCS: (3,1,2,3,1,2), total peringkat g = 10
Simpul dibangkitkan = 65, diekspansi = 50, aksi dipangkas = 97, waktu = 0.41 ms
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
