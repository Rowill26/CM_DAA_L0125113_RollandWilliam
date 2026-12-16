"""
Soal 2 - Penugasan asisten praktikum (d2 = 1).
  a. Branch and bound dengan matriks tereduksi (konvensi soal).
  b. Program dinamis f(k, S) + pembanding brute force.

Jalankan: python soal_2.py
"""
from itertools import combinations, permutations

INF = float("inf")
d2 = 1
ASISTEN = ["a", "b", "c", "d"]
C = [
    [11 - d2, 9, 13, 9],
    [12, 2, 14, 12],
    [10, 12, d2 + 2, 5],
    [12, 3, 12, 13],
]
n = 4


def fmt(x):
    return "∞" if x == INF else str(int(x))


def cetak_matriks(M, indent="    "):
    print(indent + "      " + "  ".join(f"K{j + 1:<2}" for j in range(n)))
    for i in range(n):
        print(indent + f"{ASISTEN[i]:>4}  " + "  ".join(f"{fmt(x):>3}" for x in M[i]))


def reduksi(M):
    """Reduksi baris dahulu, lalu kolom. Mengembalikan (matriks, r, rincian)."""
    M = [row[:] for row in M]
    r_baris, r_kolom = [], []
    for i in range(n):
        finite = [x for x in M[i] if x != INF]
        m = min(finite) if finite else 0
        r_baris.append(m)
        if m:
            M[i] = [x - m if x != INF else INF for x in M[i]]
    for j in range(n):
        finite = [M[i][j] for i in range(n) if M[i][j] != INF]
        m = min(finite) if finite else 0
        r_kolom.append(m)
        if m:
            for i in range(n):
                if M[i][j] != INF:
                    M[i][j] -= m
    return M, sum(r_baris) + sum(r_kolom), (r_baris, r_kolom)


def bnb():
    print("=" * 72)
    print("SOAL 2a - BRANCH AND BOUND (matriks tereduksi, least cost)")
    print("=" * 72)
    print("\nMatriks ongkos awal:")
    cetak_matriks(C)
    R, r, (rb, rk) = reduksi(C)
    print(f"\nReduksi akar: baris {rb} = {sum(rb)}, kolom {rk} = {sum(rk)}, total r = {r}")
    print("Simpul 1 (akar), ĉ = %d. Matriks tereduksi:" % r)
    cetak_matriks(R)

    nodes = {1: dict(cost=r, M=R, assign=[], parent=None)}
    hidup = [1]
    nomor = 1
    langkah = 0
    while True:
        e = min(hidup, key=lambda k: (nodes[k]["cost"], k))  # least cost, seri -> nomor kecil
        hidup.remove(e)
        E = nodes[e]
        langkah += 1
        print("\n" + "-" * 72)
        print(f"Langkah {langkah}: simpul-E = {e} (ĉ = {E['cost']}), penugasan = "
              + (", ".join(f"{ASISTEN[i]}→K{j + 1}" for i, j in enumerate(E["assign"])) or "-"))
        if len(E["assign"]) == n:
            print(f"Simpul-E {e} adalah daun -> BERHENTI.")
            return e, nodes, nomor
        i = len(E["assign"])
        print(f"  Matriks tereduksi simpul {e}:")
        cetak_matriks(E["M"], "    ")
        for j in range(n):
            if j in E["assign"]:
                continue
            nomor += 1
            S = [row[:] for row in E["M"]]
            a_ij = S[i][j]
            for t in range(n):
                S[i][t] = INF
                S[t][j] = INF
            S2, r, (rb, rk) = reduksi(S)
            c = E["cost"] + a_ij + r
            nodes[nomor] = dict(cost=c, M=S2, assign=E["assign"] + [j], parent=e)
            hidup.append(nomor)
            print(f"  Simpul {nomor}: {ASISTEN[i]}→K{j + 1}; A({ASISTEN[i]},{j + 1}) = {fmt(a_ij)}; "
                  f"reduksi baris {[fmt(x) for x in rb]}, kolom {[fmt(x) for x in rk]} -> r = {r}; "
                  f"ĉ = {E['cost']} + {fmt(a_ij)} + {r} = {c}")
        print("  Simpul hidup: " + ", ".join(f"{k}({nodes[k]['cost']})" for k in sorted(hidup)))


def dp():
    print("\n" + "=" * 72)
    print("SOAL 2b - PROGRAM DINAMIS f(k, S)")
    print("=" * 72)
    print("Basis: f(5, ∅) = 0")
    print("Rekurens: f(k, S) = min_{j ∈ S} { C(k, j) + f(k+1, S − {j}) },  |S| = 5 − k\n")
    f = {(n + 1, frozenset()): (0, None)}
    jumlah_status = 0
    jumlah_transisi = 0
    for k in range(n, 0, -1):
        print(f"Tahap k = {k} (asisten {ASISTEN[k - 1]}):")
        for S in combinations(range(n), n - k + 1):
            S = frozenset(S)
            calon = []
            for j in sorted(S):
                calon.append((C[k - 1][j] + f[(k + 1, S - {j})][0], j))
                jumlah_transisi += 1
            best = min(calon)  # seri -> kelas bernomor kecil
            f[(k, S)] = best
            jumlah_status += 1
            rincian = "; ".join(
                f"j={j + 1}: {C[k - 1][j]} + f({k + 1},{{{','.join(str(x + 1) for x in sorted(S - {j}))}}})"
                f" = {v}" for v, j in calon)
            print(f"  f({k},{{{','.join(str(x + 1) for x in sorted(S))}}}) = {best[0]:>3}, "
                  f"j* = {best[1] + 1}   [{rincian}]")
    # rekonstruksi
    S = frozenset(range(n))
    total = f[(1, S)][0]
    hasil = []
    for k in range(1, n + 1):
        j = f[(k, S)][1]
        hasil.append((ASISTEN[k - 1], j + 1, C[k - 1][j]))
        S = S - {j}
    print("\nRekonstruksi: " + ", ".join(f"{a}→K{j} ({c})" for a, j, c in hasil) + f"; total = {total}")
    print(f"Jumlah status f(k,S) yang dihitung (tanpa basis) = {jumlah_status}, "
          f"jumlah transisi (pilihan j yang diperiksa) = {jumlah_transisi}")
    return total


def brute():
    print("\n" + "=" * 72)
    print("BRUTE FORCE (pembanding)")
    print("=" * 72)
    semua = sorted((sum(C[i][p[i]] for i in range(n)), p) for p in permutations(range(n)))
    for biaya, p in semua[:5]:
        print("  " + ", ".join(f"{ASISTEN[i]}→K{p[i] + 1}" for i in range(n)) + f" = {biaya}")
    print(f"  ... total {len(semua)} permutasi; minimum = {semua[0][0]}")
    simpul_pohon = 1 + 4 + 4 * 3 + 4 * 3 * 2 + 4 * 3 * 2 * 1
    print(f"  Simpul pohon ruang status lengkap = 1 + 4 + 12 + 24 + 24 = {simpul_pohon}")
    return semua[0][0]


if __name__ == "__main__":
    daun, nodes, jumlah = bnb()
    a = nodes[daun]["assign"]
    total = sum(C[i][a[i]] for i in range(n))
    print("\nPenugasan optimum B&B: " + ", ".join(f"{ASISTEN[i]}→K{a[i] + 1} ({C[i][a[i]]})" for i in range(n))
          + f"; total = {total}; simpul dibangkitkan = {jumlah}")
    print("\nPohon ruang status (simpul: penugasan, ĉ):")

    def tulis(k, depth):
        nd = nodes[k]
        label = "akar" if not nd["assign"] else f"{ASISTEN[len(nd['assign']) - 1]}→K{nd['assign'][-1] + 1}"
        print("    " + "    " * depth + f"[{k}] {label}, ĉ = {nd['cost']}")
        for c in sorted(x for x in nodes if nodes[x]["parent"] == k):
            tulis(c, depth + 1)
    tulis(1, 0)
    t_dp = dp()
    t_bf = brute()
    print(f"\nCek konsistensi: B&B = {total}, DP = {t_dp}, brute force = {t_bf}")
