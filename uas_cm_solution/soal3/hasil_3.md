d3 = 4, tol B-T = 12 menit

### UCS

| Langkah | Simpul-E | Simpul hidup (terurut) |
|---|---|---|
| 1 | S-0 | A_S-5, B_S-9 |
| 2 | A_S-5 | C_SA-8, B_S-9, D_SA-16 |
| 3 | C_SA-8 | B_S-9, E_SAC-12, D_SA-16, T_SAC-19 |
| 4 | B_S-9 | E_SAC-12, D_SA-16, T_SAC-19, D_SB-19, T_SB-21 |
| 5 | E_SAC-12 | D_SA-16, T_SACE-18, T_SAC-19, D_SB-19, T_SB-21, D_SACE-23 |
| 6 | D_SA-16 | T_SACE-18, T_SAC-19, D_SB-19, T_SB-21, D_SACE-23, B_SAD-26, E_SAD-27 |
| 7 | T_SACE-18 | Solusi ketemu |

Rute: S → A → C → E → T, waktu tempuh = 18 menit, simpul diekspansi = 6

### A* (h dari soal)

| Langkah | Simpul-E | Simpul hidup (terurut) |
|---|---|---|
| 1 | S-0 (f=12) | A_S-5 (f=15), B_S-9 (f=24) |
| 2 | A_S-5 (f=15) | C_SA-8 (f=16), B_S-9 (f=24), D_SA-16 (f=30) |
| 3 | C_SA-8 (f=16) | E_SAC-12 (f=17), T_SAC-19 (f=19), B_S-9 (f=24), D_SA-16 (f=30) |
| 4 | E_SAC-12 (f=17) | T_SACE-18 (f=18), T_SAC-19 (f=19), B_S-9 (f=24), D_SA-16 (f=30), D_SACE-23 (f=37) |
| 5 | T_SACE-18 (f=18) | Solusi ketemu |

Rute: S → A → C → E → T, waktu tempuh = 18 menit, simpul diekspansi = 4

### h*(n) varian d3 = 4

| n | h(n) | h*(n) | h ≤ h*? |
|---|---|---|---|
| S | 12 | 18 | ya |
| A | 10 | 13 | ya |
| B | 15 | 12 | TIDAK |
| C | 8 | 10 | ya |
| D | 14 | 17 | ya |
| E | 5 | 6 | ya |
| T | 0 | 0 | ya |

Sebelum tol dibuka: h*(B) = 27 (h(B) = 15 masih admissible saat itu)

### Pengaruh d3 terhadap h*(B) dan optimalitas A* dengan h(B) = 15

| d3 | tol | h*(B) | h(B)=15 admissible? | rute optimum (UCS) | A* (h soal) | A* optimal? |
|---|---|---|---|---|---|---|
| 0 | 4 | 4 | tidak | S-B-T = 13 | S-A-C-E-T = 18 | TIDAK |
| 1 | 6 | 6 | tidak | S-B-T = 15 | S-A-C-E-T = 18 | TIDAK |
| 2 | 8 | 8 | tidak | S-B-T = 17 | S-A-C-E-T = 18 | TIDAK |
| 3 | 10 | 10 | tidak | S-A-C-E-T = 18 | S-A-C-E-T = 18 | ya |
| 4 | 12 | 12 | tidak | S-A-C-E-T = 18 | S-A-C-E-T = 18 | ya |
| 5 | 14 | 14 | tidak | S-A-C-E-T = 18 | S-A-C-E-T = 18 | ya |
| 6 | 16 | 16 | ya | S-A-C-E-T = 18 | S-A-C-E-T = 18 | ya |
| 7 | 18 | 18 | ya | S-A-C-E-T = 18 | S-A-C-E-T = 18 | ya |
| 8 | 20 | 20 | ya | S-A-C-E-T = 18 | S-A-C-E-T = 18 | ya |
| 9 | 22 | 22 | ya | S-A-C-E-T = 18 | S-A-C-E-T = 18 | ya |

### Usulan h(B) = 4 (admissible untuk semua d3 = 0..9)

Konsisten (monoton) untuk semua d3: True

### A* dengan h(B) = 4, d3 = 4

| Langkah | Simpul-E | Simpul hidup (terurut) |
|---|---|---|
| 1 | S-0 (f=12) | B_S-9 (f=13), A_S-5 (f=15) |
| 2 | B_S-9 (f=13) | A_S-5 (f=15), T_SB-21 (f=21), D_SB-19 (f=33) |
| 3 | A_S-5 (f=15) | C_SA-8 (f=16), T_SB-21 (f=21), D_SA-16 (f=30), D_SB-19 (f=33) |
| 4 | C_SA-8 (f=16) | E_SAC-12 (f=17), T_SAC-19 (f=19), T_SB-21 (f=21), D_SA-16 (f=30), D_SB-19 (f=33) |
| 5 | E_SAC-12 (f=17) | T_SACE-18 (f=18), T_SAC-19 (f=19), T_SB-21 (f=21), D_SA-16 (f=30), D_SB-19 (f=33), D_SACE-23 (f=37) |
| 6 | T_SACE-18 (f=18) | Solusi ketemu |

Rute: S → A → C → E → T, waktu tempuh = 18 menit, simpul diekspansi = 5

| d3 | A* h(B)=15: ekspansi | A* h(B)=4: ekspansi | UCS: ekspansi | A* h(B)=4 optimal? |
|---|---|---|---|---|
| 0 | 4 | 2 | 5 | ya |
| 1 | 4 | 3 | 5 | ya |
| 2 | 4 | 4 | 6 | ya |
| 3 | 4 | 5 | 6 | ya |
| 4 | 4 | 5 | 6 | ya |
| 5 | 4 | 5 | 6 | ya |
| 6 | 4 | 5 | 6 | ya |
| 7 | 4 | 5 | 6 | ya |
| 8 | 4 | 5 | 6 | ya |
| 9 | 4 | 5 | 6 | ya |
