
### Binary search K_P = 56 pada P

| Langkah | i | j | mid | A(mid) | Keputusan |
|---|---|---|---|---|---|
| 1 | 1 | 12 | 6 | 48 | 48 < 56 -> i = 7 |
| 2 | 7 | 12 | 9 | 70 | 70 > 56 -> j = 8 |
| 3 | 7 | 8 | 7 | 56 | 56 = 56 -> ketemu, idx = 7 |

Hasil: idx = 7, jumlah probe = 3

### Interpolation search K_P = 56 pada P

| Langkah | i | j | mid | A(mid) | Keputusan |
|---|---|---|---|---|---|
| 1 | 1 | 12 | 6 | 48 | 48 < 56 -> i = 7 |
| 2 | 7 | 12 | 7 | 56 | 56 = 56 -> ketemu, idx = 7 |

Hasil: idx = 7, jumlah probe = 2

### Binary search K_Q = 15 pada Q

| Langkah | i | j | mid | A(mid) | Keputusan |
|---|---|---|---|---|---|
| 1 | 1 | 12 | 6 | 9 | 9 < 15 -> i = 7 |
| 2 | 7 | 12 | 9 | 14 | 14 < 15 -> i = 10 |
| 3 | 10 | 12 | 11 | 17 | 17 > 15 -> j = 10 |
| 4 | 10 | 10 | 10 | 15 | 15 = 15 -> ketemu, idx = 10 |

Hasil: idx = 10, jumlah probe = 4

### Interpolation search K_Q = 15 pada Q

| Langkah | i | j | mid | A(mid) | Keputusan |
|---|---|---|---|---|---|
| 1 | 1 | 12 | 1 | 2 | 2 < 15 -> i = 2 |
| 2 | 2 | 12 | 2 | 3 | 3 < 15 -> i = 3 |
| 3 | 3 | 12 | 3 | 5 | 5 < 15 -> i = 4 |
| 4 | 4 | 12 | 4 | 6 | 6 < 15 -> i = 5 |
| 5 | 5 | 12 | 5 | 8 | 8 < 15 -> i = 6 |
| 6 | 6 | 12 | 6 | 9 | 9 < 15 -> i = 7 |
| 7 | 7 | 12 | 7 | 11 | 11 < 15 -> i = 8 |
| 8 | 8 | 12 | 8 | 12 | 12 < 15 -> i = 9 |
| 9 | 9 | 12 | 9 | 14 | 14 < 15 -> i = 10 |
| 10 | 10 | 12 | 10 | 15 | 15 = 15 -> ketemu, idx = 10 |

Hasil: idx = 10, jumlah probe = 10

### Ringkasan

| Penelusuran | idx | Probe |
|---|---|---|
| Binary search K_P = 56 pada P | 7 | 3 |
| Interpolation search K_P = 56 pada P | 7 | 2 |
| Binary search K_Q = 15 pada Q | 10 | 4 |
| Interpolation search K_Q = 15 pada Q | 10 | 10 |
