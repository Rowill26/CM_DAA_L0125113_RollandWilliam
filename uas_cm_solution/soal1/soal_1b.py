"""
Bagian 1: kode asli (persis seperti di soal) diuji dengan masukan pemicu tiap kesalahan. Perulangan tak berhenti dideteksi dengan batas iterasi (bukan menunggu selamanya).
Bagian 2: kode yang sudah diperbaiki + bukti eksekusi untuk K_P = 56, K_Q = 15, dan nilai yang tidak ada di larik.
"""

P = [12, 19, 27, 33, 41, 48, 56, 62, 70, 77, 85, 93]
Q = [2, 3, 5, 6, 8, 9, 11, 12, 14, 15, 17, 2048]


# ----------------------------------------------------------------- kode asli dari AI
def interpolation_search_ai(A, K):
    i, j = 0, len(A) - 1
    while i <= j:
        mid = i + (j - i) * (K - A[i]) // (A[j] - A[i])
        if A[mid] == K:
            return mid
        elif A[mid] < K:
            i = mid
        else:
            j = mid - 1
    return -1


def interpolation_search_ai_terlacak(A, K, batas=50):
    i, j = 0, len(A) - 1
    jejak = []
    while i <= j:
        if len(jejak) >= batas:
            return "TIDAK BERHENTI (dihentikan paksa setelah %d iterasi)" % batas, jejak
        mid = i + (j - i) * (K - A[i]) // (A[j] - A[i])
        jejak.append((i, j, mid))
        if A[mid] == K:
            return mid, jejak
        elif A[mid] < K:
            i = mid
        else:
            j = mid - 1
    return -1, jejak


#  kode perbaikan
def interpolation_search(A, K):
    i, j = 0, len(A) - 1
    while i <= j and A[i] <= K <= A[j]:          # perbaikan 1: K harus di dalam [A[i], A[j]]
        if A[j] == A[i]:                          # perbaikan 2: cegah pembagian dengan nol
            return i if A[i] == K else -1
        mid = i + (j - i) * (K - A[i]) // (A[j] - A[i])
        if A[mid] == K:
            return mid
        elif A[mid] < K:
            i = mid + 1                           # perbaikan 3: geser melewati mid
        else:
            j = mid - 1
    return -1


def coba(fungsi, A, K):
    try:
        return repr(fungsi(A, K))
    except Exception as e:  # tampilkan jenis error apa adanya
        return f"{type(e).__name__}: {e}"


if __name__ == "__main__":
    print("=" * 70)
    print("BAGIAN 1 - KODE ASLI AI DENGAN MASUKAN PEMICU")
    print("=" * 70)

    print("\n[Kesalahan 1 - baris 8, i = mid] Q, K = 15 (K_Q varian d1 = 3)")
    hasil, jejak = interpolation_search_ai_terlacak(Q, 15, batas=5)
    for t in jejak:
        print("   i = %d, j = %d, mid = %d, A[mid] = %d" % (t[0], t[1], t[2], Q[t[2]]))
    print("   ->", hasil)

    print("\n[Kesalahan 2 - baris 4, pembagian nol saat A[j] == A[i]]")
    print("   A = [5], K = 5   ->", coba(interpolation_search_ai, [5], 5))
    print("   A = [4, 4, 4], K = 4 ->", coba(interpolation_search_ai, [4, 4, 4], 4))

    print("\n[Kesalahan 3 - baris 3-5, tidak ada cek A[i] <= K <= A[j]]")
    print("   P, K = 200 (lebih besar dari A[j]) ->", coba(interpolation_search_ai, P, 200))
    mid = 0 + (11 - 0) * (200 - 12) // (93 - 12)
    print("      mid = 0 + 11*(200-12)//(93-12) = %d  (indeks valid hanya 0..11)" % mid)
    print("   Q, K = 1 (lebih kecil dari A[i]) ->", coba(interpolation_search_ai, Q, 1))
    mid = 0 + (11 - 0) * (1 - 2) // (2048 - 2)
    print("      mid = 0 + 11*(1-2)//(2048-2) = %d -> A[-1] = %d (indeks negatif Python," % (mid, Q[-1]))
    print("      diam-diam membaca elemen terakhir; hasil -1 benar hanya kebetulan)")

    print("\n" + "=" * 70)
    print("BAGIAN 2 - KODE PERBAIKAN (indeks 0; tambah 1 untuk indeks soal)")
    print("=" * 70)
    uji = [
        ("P", P, 56, 6), ("Q", Q, 15, 9),
        ("P", P, 50, -1), ("Q", Q, 13, -1),       # nilai yang tidak ada
        ("P", P, 200, -1), ("Q", Q, 1, -1),       # di luar rentang
        ("[5]", [5], 5, 0), ("[4,4,4]", [4, 4, 4], 4, 0), ("[]", [], 3, -1),
    ]
    semua_lulus = True
    for nama, A, K, harap in uji:
        h = interpolation_search(A, K)
        ok = h == harap
        semua_lulus &= ok
        info = f"(indeks soal = {h + 1})" if h >= 0 else ""
        print(f"   {nama:8s} K = {K:4d} -> {h:3d} {info:18s} harapan {harap:3d}  {'LULUS' if ok else 'GAGAL'}")

    # uji menyeluruh: setiap elemen dan setiap nilai di antara elemen
    for A in (P, Q):
        for K in range(min(A) - 5, max(A) + 6):
            harap = A.index(K) if K in A else -1
            if interpolation_search(A, K) != harap:
                semua_lulus = False
                print("   GAGAL pada K =", K)
    print("\n   Uji menyeluruh semua K dari min-5 sampai max+5 pada P dan Q:",
          "LULUS" if semua_lulus else "GAGAL")
