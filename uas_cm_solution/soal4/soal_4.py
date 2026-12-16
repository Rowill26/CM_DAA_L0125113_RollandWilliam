import heapq
import itertools
import time

import numpy as np

from algoritma_tim import boston, buat_instans, daftar_jujur, deferred_acceptance

KOSONG = -1


class Instansi:
    def __init__(self, daftar, prioritas, kap):
        self.daftar = [list(map(int, d)) for d in daftar]
        self.prioritas = prioritas  # makin kecil makin diutamakan
        self.kap = list(map(int, kap))
        self.n = len(daftar)
        self.L = len(daftar[0])
        self.rank = [{s: r + 1 for r, s in enumerate(d)} for d in self.daftar]

    def r(self, i, s):
        return self.L + 1 if s == KOSONG else self.rank[i][s]

    def lebih_suka(self, i, s, t):
        """Apakah murid i lebih menyukai s (harus ada di daftar) daripada t."""
        return s in self.rank[i] and self.r(i, s) < self.r(i, t)


def envy_permanen(I, tempat, x, sx):
    """Apakah menempatkan murid x di sx menimbulkan justified envy dengan murid yang sudah ditempatkan."""
    for y, sy in enumerate(tempat):
        if sy != KOSONG and I.lebih_suka(x, sy, sx) and I.prioritas[x, sy] < I.prioritas[y, sy]:
            return f"M{x + 1} iri pada M{y + 1} di S{sy + 1}"
        if sx != KOSONG and I.lebih_suka(y, sx, sy) and I.prioritas[y, sx] < I.prioritas[x, sx]:
            return f"M{y + 1} iri pada M{x + 1} di S{sx + 1}"
    return None


def stabil(I, tempat):
    sisa = I.kap[:]
    for s in tempat:
        if s != KOSONG:
            sisa[s] -= 1
    for i, si in enumerate(tempat):
        for s in I.daftar[i]:
            if not I.lebih_suka(i, s, si):
                continue
            if sisa[s] > 0:
                return False
            if any(tempat[y] == s and I.prioritas[i, s] < I.prioritas[y, s] for y in range(I.n)):
                return False
    return True


def heuristik(I, k, sisa):
    total = 0
    for i in range(k, I.n):
        ada = [I.r(i, s) for s in I.daftar[i] if sisa[s] > 0]
        total += min(ada) if ada else I.L + 1
    return total


def label(tempat):
    return "(" + ",".join("∅" if s == KOSONG else str(s + 1) for s in tempat) + ")" if tempat else "( )"


def cari(I, pakai_h=True, cetak=False):
    """A* (pakai_h=True) atau UCS (pakai_h=False). Seri f -> yang lebih dulu masuk agenda."""
    hf = (lambda k, sisa: heuristik(I, k, sisa)) if pakai_h else (lambda k, sisa: 0)
    urut = itertools.count()
    h0 = hf(0, I.kap)
    agenda = [(h0, next(urut), 0, (), tuple(I.kap))]
    dibangkitkan, diekspansi, dipangkas = 1, 0, 0
    langkah = []
    while agenda:
        f, _, g, tempat, sisa = heapq.heappop(agenda)
        k = len(tempat)
        if k == I.n:
            if stabil(I, tempat):
                langkah.append((label(tempat), g, f, "TUJUAN (stabil) -> berhenti", []))
                return tempat, g, dibangkitkan, diekspansi, dipangkas, langkah
            langkah.append((label(tempat), g, f, "lengkap tetapi tidak stabil -> dibuang", []))
            continue
        diekspansi += 1
        anak = []
        for s in I.daftar[k] + [KOSONG]:
            if s != KOSONG and sisa[s] == 0:
                continue
            alasan = envy_permanen(I, tempat, k, s)
            nama = "∅" if s == KOSONG else f"S{s + 1}"
            if alasan:
                dipangkas += 1
                anak.append(f"M{k + 1}→{nama}: dipangkas ({alasan})")
                continue
            sisa2 = list(sisa)
            if s != KOSONG:
                sisa2[s] -= 1
            g2 = g + I.r(k, s)
            h2 = hf(k + 1, sisa2)
            dibangkitkan += 1
            heapq.heappush(agenda, (g2 + h2, next(urut), g2, tempat + (s,), tuple(sisa2)))
            anak.append(f"M{k + 1}→{nama}: g={g2}, h={h2}, f={g2 + h2}")
        langkah.append((label(tempat), g, f, "ekspansi", anak))
    return None, None, dibangkitkan, diekspansi, dipangkas, langkah


def cetak_instansi(inst, daftar):
    n, m = inst["jarak"].shape
    print("Jarak murid–sekolah (km) dan daftar pilihan jujur (L = 3):\n")
    print("| Murid | " + " | ".join(f"S{s + 1}" for s in range(m)) + " | Pilihan 1 | Pilihan 2 | Pilihan 3 |")
    print("|---|" + "---|" * (m + 3))
    for i in range(n):
        print(f"| M{i + 1} | " + " | ".join(f"{inst['jarak'][i, s]:.2f}" for s in range(m)) + " | "
              + " | ".join(f"S{s + 1}" for s in daftar[i]) + " |")
    print("\nKuota: " + ", ".join(f"S{s + 1} = {k}" for s, k in enumerate(inst["kap"])))
    print("Mutu sekolah: " + ", ".join(f"S{s + 1} = {q:.2f}" for s, q in enumerate(inst["mutu"])))
    print("Urutan prioritas sekolah (jarak terdekat dahulu):")
    for s in range(m):
        urut = np.argsort(inst["prioritas"][:, s])
        print(f"  S{s + 1}: " + " > ".join(f"M{i + 1}" for i in urut))


def jejak_da(daftar, prioritas, kap):
    """DA versi putaran (untuk tabel manual). Hasil akhirnya sama dengan deferred_acceptance tim."""
    n, L = len(daftar), len(daftar[0])
    ptr = [0] * n
    tahan = {s: [] for s in range(len(kap))}
    bebas = list(range(n))
    putaran, lamaran = 0, 0
    while bebas:
        putaran += 1
        pelamar = {}
        for i in bebas:
            if ptr[i] < L:
                pelamar.setdefault(daftar[i][ptr[i]], []).append(i)
                ptr[i] += 1
                lamaran += 1
        if not pelamar:
            break
        bebas = [i for i in bebas if ptr[i] >= L and all(i not in v for v in pelamar.values())]
        teks = []
        for s in sorted(pelamar):
            calon = sorted(tahan[s] + pelamar[s], key=lambda i: prioritas[i, s])
            tahan[s], tolak = calon[:kap[s]], calon[kap[s]:]
            bebas += [i for i in tolak if ptr[i] < L]
            teks.append(f"S{s + 1}: pelamar {['M%d' % (i + 1) for i in pelamar[s]]}, "
                        f"tahan {['M%d' % (i + 1) for i in tahan[s]]}, tolak {['M%d' % (i + 1) for i in tolak]}")
        bebas = sorted(set(bebas))
        print(f"  Putaran {putaran}: " + "; ".join(teks))
    return putaran, lamaran


if __name__ == "__main__":
    import sys
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    rng = np.random.default_rng(1000)
    inst = buat_instans(N, 3, rng)
    daftar = daftar_jujur(inst["util"], 3)
    I = Instansi(daftar, inst["prioritas"], inst["kap"])

    print("=" * 78)
    print("INSTANSI (generator proyek, seed 1000, n = %d, m = 3, L = 3)" % N + "")
    print("=" * 78)
    cetak_instansi(inst, I.daftar)

    print("\n" + "=" * 78)
    print("ALGORITMA TIM")
    print("=" * 78)
    h_da, lam_da = deferred_acceptance(daftar, inst["prioritas"], inst["kap"])
    h_bo, lam_bo = boston(daftar, inst["prioritas"], inst["kap"])
    print("Jejak DA per putaran (dibuat ulang untuk tabel manual):")
    put, lam2 = jejak_da(I.daftar, inst["prioritas"], inst["kap"])
    print(f"DA (fungsi tim)     : {label(tuple(h_da))}, jumlah lamaran = {lam_da}, "
          f"total peringkat = {sum(I.r(i, s) for i, s in enumerate(h_da))}, stabil = {stabil(I, tuple(h_da))}")
    print(f"DA (versi putaran)  : {put} putaran, {lam2} lamaran")
    print(f"Boston (fungsi tim) : {label(tuple(h_bo))}, jumlah lamaran = {lam_bo}, "
          f"total peringkat = {sum(I.r(i, s) for i, s in enumerate(h_bo))}, stabil = {stabil(I, tuple(h_bo))}")

    for nama, pakai in (("A*", True), ("UCS", False)):
        print("\n" + "=" * 78)
        print(f"{nama} PADA RUANG STATUS")
        print("=" * 78)
        t0 = time.perf_counter()
        tempat, g, bangkit, eksp, pangkas, langkah = cari(I, pakai_h=pakai)
        dt = (time.perf_counter() - t0) * 1000
        if nama == "A*":
            for no, (st, gg, ff, ket, anak) in enumerate(langkah, 1):
                print(f"{no:2d}. Simpul-E {st} g={gg} f={ff}: {ket}")
                for a in anak:
                    print("      " + a)
        print(f"\nHasil {nama}: {label(tempat)}, total peringkat g = {g}")
        print(f"Simpul dibangkitkan = {bangkit}, diekspansi = {eksp}, aksi dipangkas = {pangkas}, "
              f"waktu = {dt:.2f} ms")
        print(f"Sama dengan DA? {tuple(h_da) == tempat}")

    print("\n" + "=" * 78)
    print("UJI KESESUAIAN A* = DA PADA 300 INSTANSI ACAK KECIL (n = 3..7)")
    print("=" * 78)
    cocok, total = 0, 0
    for seed in range(300):
        r = np.random.default_rng(seed)
        nn = 3 + seed % 5
        mm = 2 + seed % 2
        LL = min(mm, 2 + seed % 2)
        ins = buat_instans(nn, mm, r)
        dd = daftar_jujur(ins["util"], LL)
        hd, _ = deferred_acceptance(dd, ins["prioritas"], ins["kap"])
        t, *_ = cari(Instansi(dd, ins["prioritas"], ins["kap"]))
        total += 1
        cocok += tuple(hd) == t
    print(f"A* menghasilkan penempatan yang sama dengan DA pada {cocok} dari {total} instansi")

    print("\n" + "=" * 78)
    print("PERTUMBUHAN UPAYA (seed 1000, m = 3, L = 3)")
    print("=" * 78)
    print("| n | DA: lamaran | A*: dibangkitkan | A*: diekspansi | UCS: diekspansi | batas atas (L+1)^n |")
    print("|---|---|---|---|---|---|")
    for nn in range(4, 13):
        r = np.random.default_rng(1000)
        ins = buat_instans(nn, 3, r)
        dd = daftar_jujur(ins["util"], 3)
        _, lam = deferred_acceptance(dd, ins["prioritas"], ins["kap"])
        II = Instansi(dd, ins["prioritas"], ins["kap"])
        _, _, b1, e1, _, _ = cari(II, True)
        _, _, b2, e2, _, _ = cari(II, False)
        print(f"| {nn} | {lam} | {b1} | {e1} | {e2} | {4 ** nn} |")
