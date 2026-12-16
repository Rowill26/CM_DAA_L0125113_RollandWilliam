"""
Soal 3 - Route planning layanan ambulan (d3 = 4, tol B-T = 2*d3 + 4 = 12).
  a. UCS dan A* (f = g + h) dengan konvensi soal.
  b. h*(n) dengan Dijkstra, cek admissible, analisis h(B) untuk d3 = 0..9.

Konvensi: agenda berisi jalur; anak dibangkitkan menurut abjad; jalur tidak boleh memuat
simpul yang sama dua kali; bila nilai pembanding sama, jalur yang lebih dulu masuk agenda
didahulukan; solusi diumumkan saat T diambil dari agenda.

Jalankan: python soal_3.py
"""
import heapq

H = {"S": 12, "A": 10, "B": 15, "C": 8, "D": 14, "E": 5, "T": 0}


def graf(d3):
    sisi = [("S", "A", 5), ("S", "B", 9), ("A", "C", 3), ("A", "D", 11), ("B", "D", 10),
            ("C", "E", 4), ("C", "T", 11), ("D", "E", 11), ("E", "T", 6), ("B", "T", 2 * d3 + 4)]
    G = {v: {} for v in H}
    for u, v, w in sisi:
        G[u][v] = w
        G[v][u] = w
    return G


def label(path, g, f=None):
    """Notasi soal: simpul_{jalur}-g, misalnya D_SA-16."""
    s = path[-1] + ("_" + "".join(path[:-1]) if len(path) > 1 else "") + f"-{g}"
    return s + (f" (f={f})" if f is not None else "")


def cari(G, h, nama, cetak=True):
    """UCS bila h = 0 untuk semua simpul, A* bila h = heuristik. Mengembalikan (jalur, g, ekspansi)."""
    urutan = 0
    agenda = [(h["S"], urutan, 0, ["S"])]  # (pembanding, urutan masuk, g, jalur)
    ekspansi = 0
    baris = []
    while agenda:
        f, _, g, path = heapq.heappop(agenda)
        node = path[-1]
        tampil = (lambda p, gg, ff: label(p, gg, ff if nama != "UCS" else None))
        if node == "T":
            baris.append((tampil(path, g, f), "Solusi ketemu"))
            break
        ekspansi += 1
        for v in sorted(G[node]):
            if v in path:
                continue
            urutan += 1
            g2 = g + G[node][v]
            heapq.heappush(agenda, (g2 + h[v], urutan, g2, path + [v]))
        hidup = sorted(agenda)
        baris.append((tampil(path, g, f), ", ".join(tampil(p, gg, ff) for ff, _, gg, p in hidup)))
    if cetak:
        print(f"\n### {nama}\n")
        print("| Langkah | Simpul-E | Simpul hidup (terurut) |")
        print("|---|---|---|")
        for k, (e, hdp) in enumerate(baris, 1):
            print(f"| {k} | {e} | {hdp} |")
        print(f"\nRute: {' → '.join(path)}, waktu tempuh = {g} menit, simpul diekspansi = {ekspansi}")
    return path, g, ekspansi


def dijkstra_ke_T(G):
    dist = {v: float("inf") for v in G}
    dist["T"] = 0
    pq = [(0, "T")]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:
            continue
        for v, w in G[u].items():
            if d + w < dist[v]:
                dist[v] = d + w
                heapq.heappush(pq, (dist[v], v))
    return dist


if __name__ == "__main__":
    d3 = 4
    G = graf(d3)
    print(f"d3 = {d3}, tol B-T = {2 * d3 + 4} menit")
    nol = {v: 0 for v in H}
    cari(G, nol, "UCS")
    cari(G, H, "A* (h dari soal)")

    print("\n### h*(n) varian d3 = 4\n")
    hs = dijkstra_ke_T(G)
    print("| n | h(n) | h*(n) | h ≤ h*? |")
    print("|---|---|---|---|")
    for v in H:
        print(f"| {v} | {H[v]} | {hs[v]} | {'ya' if H[v] <= hs[v] else 'TIDAK'} |")

    hs0 = dijkstra_ke_T({u: {v: w for v, w in nb.items() if {u, v} != {"B", "T"}} for u, nb in G.items()})
    print(f"\nSebelum tol dibuka: h*(B) = {hs0['B']} (h(B) = 15 masih admissible saat itu)")

    print("\n### Pengaruh d3 terhadap h*(B) dan optimalitas A* dengan h(B) = 15\n")
    print("| d3 | tol | h*(B) | h(B)=15 admissible? | rute optimum (UCS) | A* (h soal) | A* optimal? |")
    print("|---|---|---|---|---|---|---|")
    for d in range(10):
        Gd = graf(d)
        hsd = dijkstra_ke_T(Gd)
        pu, gu, _ = cari(Gd, nol, "UCS", cetak=False)
        pa, ga, _ = cari(Gd, H, "A*", cetak=False)
        print(f"| {d} | {2 * d + 4} | {hsd['B']} | {'ya' if 15 <= hsd['B'] else 'tidak'} | "
              f"{'-'.join(pu)} = {gu} | {'-'.join(pa)} = {ga} | {'ya' if ga == gu else 'TIDAK'} |")

    print("\n### Usulan h(B) = 4 (admissible untuk semua d3 = 0..9)\n")
    H2 = dict(H, B=4)
    # cek konsistensi h(u) <= w(u,v) + h(v) untuk semua d3
    konsisten = all(H2[u] <= w + H2[v] for d in range(10) for u, nb in graf(d).items() for v, w in nb.items())
    print("Konsisten (monoton) untuk semua d3:", konsisten)
    cari(G, H2, "A* dengan h(B) = 4, d3 = 4")
    print("\n| d3 | A* h(B)=15: ekspansi | A* h(B)=4: ekspansi | UCS: ekspansi | A* h(B)=4 optimal? |")
    print("|---|---|---|---|---|")
    for d in range(10):
        Gd = graf(d)
        _, gu, eu = cari(Gd, nol, "UCS", cetak=False)
        _, g1, e1 = cari(Gd, H, "A*", cetak=False)
        _, g2, e2 = cari(Gd, H2, "A*", cetak=False)
        print(f"| {d} | {e1} | {e2} | {eu} | {'ya' if g2 == gu else 'TIDAK'} |")
