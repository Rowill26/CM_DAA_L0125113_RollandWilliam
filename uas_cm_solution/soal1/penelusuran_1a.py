"""
Varian NIM L0125113: d1 = 3 -> K_P = 56, K_Q = 15.
"""

P = [12, 19, 27, 33, 41, 48, 56, 62, 70, 77, 85, 93]
Q = [2, 3, 5, 6, 8, 9, 11, 12, 14, 15, 17, 2048]
K_P, K_Q = 56, 15


def mid_binary(A, i, j, K):
    return (i + j) // 2


def mid_interpolasi(A, i, j, K):
    # A adalah list Python (indeks 0), sehingga A(i) = A[i - 1]
    if A[j - 1] == A[i - 1]:  # hindari pembagian nol (tidak terjadi pada data soal)
        return i
    return i + ((j - i) * (K - A[i - 1])) // (A[j - 1] - A[i - 1])


def telusuri(A, K, hitung_mid):
    """Mengembalikan (idx, baris_tabel). idx berbasis 1, -1 bila tidak ada."""
    i, j = 1, len(A)
    baris = []
    while i <= j:
        mid = hitung_mid(A, i, j, K)
        if not (i <= mid <= j):  # K di luar [A(i), A(j)]: tidak mungkin ada
            baris.append((len(baris) + 1, i, j, mid, "-", "mid di luar [i, j] -> berhenti"))
            break
        a = A[mid - 1]
        if a == K:
            baris.append((len(baris) + 1, i, j, mid, a, f"{a} = {K} -> ketemu, idx = {mid}"))
            return mid, baris
        if a < K:
            baris.append((len(baris) + 1, i, j, mid, a, f"{a} < {K} -> i = {mid + 1}"))
            i = mid + 1
        else:
            baris.append((len(baris) + 1, i, j, mid, a, f"{a} > {K} -> j = {mid - 1}"))
            j = mid - 1
    return -1, baris


def cetak(judul, A, K, hitung_mid):
    idx, baris = telusuri(A, K, hitung_mid)
    probe = sum(1 for b in baris if b[4] != "-")
    print(f"\n### {judul}\n")
    print("| Langkah | i | j | mid | A(mid) | Keputusan |")
    print("|---|---|---|---|---|---|")
    for b in baris:
        print("| " + " | ".join(str(x) for x in b) + " |")
    print(f"\nHasil: idx = {idx}, jumlah probe = {probe}")
    return idx, probe


if __name__ == "__main__":
    ringkas = [
        ("Binary search K_P = 56 pada P", P, K_P, mid_binary),
        ("Interpolation search K_P = 56 pada P", P, K_P, mid_interpolasi),
        ("Binary search K_Q = 15 pada Q", Q, K_Q, mid_binary),
        ("Interpolation search K_Q = 15 pada Q", Q, K_Q, mid_interpolasi),
    ]
    hasil = [(j,) + cetak(j, A, K, f) for j, A, K, f in ringkas]
    print("\n### Ringkasan\n")
    print("| Penelusuran | idx | Probe |")
    print("|---|---|---|")
    for j, idx, probe in hasil:
        print(f"| {j} | {idx} | {probe} |")
