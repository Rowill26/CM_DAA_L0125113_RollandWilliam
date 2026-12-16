"""
Salinan TANPA PERUBAHAN dari kode tim: kode/simulasi_ppdb.py baris 13-160
(repo https://github.com/Rowill26/Perbandingan-Algoritma-Gale-Shapley-dan-Boston-Mechanism,
commit 1d9d894). Hanya bagian pembangkitan instans dan algoritma DA/Boston yang disalin.
"""
import heapq
import json
import os
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "hasil")


# ---------------------------------------------------------------------------
# 1. Pembangkitan instans
# ---------------------------------------------------------------------------
def buat_instans(n, m, rng, rasio_kapasitas=0.95, luas_km=20.0,
                 bobot_jarak=1.0, bobot_mutu=6.0, sd_noise=1.5):
    """Membangkitkan n murid dan m sekolah di wilayah persegi luas_km x luas_km.

    - Prioritas sekolah: jarak domisili ke sekolah (lebih dekat = lebih tinggi),
      pemecah seri acak kecil.
    - Preferensi murid (utilitas sebenarnya): -bobot_jarak*jarak + bobot_mutu*mutu + noise.
      Mutu sekolah ~ U(0,1) sehingga sebagian sekolah menjadi 'favorit'.
    """
    pos_murid = rng.uniform(0, luas_km, size=(n, 2))
    pos_sek = rng.uniform(0, luas_km, size=(m, 2))
    jarak = np.sqrt(((pos_murid[:, None, :] - pos_sek[None, :, :]) ** 2).sum(-1))  # n x m (km)

    total = int(round(rasio_kapasitas * n))
    kap = np.full(m, total // m, dtype=int)
    kap[: total - kap.sum()] += 1

    mutu = rng.uniform(0, 1, size=m)
    util = -bobot_jarak * jarak + bobot_mutu * mutu[None, :] + rng.normal(0, sd_noise, size=(n, m))

    # skor prioritas: makin kecil makin diutamakan
    prioritas = jarak + rng.uniform(0, 1e-6, size=(n, m))
    return {"jarak": jarak, "kap": kap, "util": util, "prioritas": prioritas, "mutu": mutu}


def daftar_jujur(util, L):
    """L sekolah teratas menurut utilitas sebenarnya (urutan menurun)."""
    L = min(L, util.shape[1])
    idx = np.argpartition(-util, L - 1, axis=1)[:, :L]
    urut = np.take_along_axis(util, idx, axis=1).argsort(axis=1)[:, ::-1]
    return np.take_along_axis(idx, urut, axis=1)


def sekolah_aman(inst, jujur, mekanisme=None):
    """Sekolah 'aman' bagi murid i: jarak i ke s lebih kecil dari 'jarak batas' s, yaitu
    jarak murid terakhir yang diterima di s ketika semua murid jujur pada `mekanisme`
    (bawaan: Boston; versi revisi memakai mekanisme yang sedang berlaku).
    Analog dengan melihat jarak/nilai batas tahun sebelumnya. Sekolah yang tidak penuh
    dianggap aman bagi semua murid."""
    alg = boston if mekanisme is None else mekanisme
    hasil, _ = alg(jujur, inst["prioritas"], inst["kap"])
    m = len(inst["kap"])
    batas = np.full(m, np.inf)
    terisi = np.bincount(hasil[hasil >= 0], minlength=m)
    for s in range(m):
        if terisi[s] >= inst["kap"][s]:
            batas[s] = inst["prioritas"][hasil == s, s].max()
    return inst["prioritas"] < batas[None, :]


def daftar_tukar(jujur):
    """Manipulasi sederhana: menukar pilihan 1 dan 2."""
    d = jujur.copy()
    if d.shape[1] >= 2:
        d[:, [0, 1]] = d[:, [1, 0]]
    return d


def daftar_strategis(inst, jujur, aman):
    """Heuristik 'main aman': pilihan 1 = sekolah aman dengan utilitas tertinggi,
    lalu sisa daftar jujur (tanpa duplikasi), dipotong ke panjang L."""
    n, L = jujur.shape
    util = inst["util"]
    hasil = jujur.copy()
    u_aman = np.where(aman, util, -np.inf)
    terbaik = u_aman.argmax(axis=1)
    punya = np.isfinite(u_aman.max(axis=1))
    for i in np.nonzero(punya)[0]:
        s = terbaik[i]
        sisa = [x for x in jujur[i] if x != s]
        hasil[i] = [s] + sisa[: L - 1]
    return hasil


# ---------------------------------------------------------------------------
# 2. Algoritma
# ---------------------------------------------------------------------------
def deferred_acceptance(daftar, prioritas, kap):
    """Gale-Shapley sisi murid. O(n*L*log c). Mengembalikan (penempatan, jumlah_lamaran)."""
    n, L = daftar.shape
    m = len(kap)
    tampung = [[] for _ in range(m)]  # max-heap via (-skor, murid)
    ptr = np.zeros(n, dtype=int)
    hasil = np.full(n, -1, dtype=int)
    bebas = list(range(n))
    lamaran = 0
    while bebas:
        i = bebas.pop()
        if ptr[i] >= L:
            continue
        s = daftar[i, ptr[i]]
        ptr[i] += 1
        lamaran += 1
        skor = prioritas[i, s]
        h = tampung[s]
        if len(h) < kap[s]:
            heapq.heappush(h, (-skor, i))
            hasil[i] = s
        elif -h[0][0] > skor:  # murid i lebih diutamakan daripada yang terburuk
            _, j = heapq.heapreplace(h, (-skor, i))
            hasil[i] = s
            hasil[j] = -1
            bebas.append(j)
        else:
            bebas.append(i)
    return hasil, lamaran


def boston(daftar, prioritas, kap):
    """Immediate Acceptance. Putaran r: murid yang belum diterima melamar pilihan ke-r;
    penerimaan bersifat final. O(n*L*log n)."""
    n, L = daftar.shape
    sisa = kap.copy()
    hasil = np.full(n, -1, dtype=int)
    lamaran = 0
    for r in range(L):
        belum = np.nonzero(hasil == -1)[0]
        if belum.size == 0:
            break
        tujuan = daftar[belum, r]
        lamaran += belum.size
        skor = prioritas[belum, tujuan]
        urut = np.lexsort((skor, tujuan))  # kelompokkan per sekolah, lalu prioritas
        for k in urut:
            s = tujuan[k]
            if sisa[s] > 0:
                hasil[belum[k]] = s
                sisa[s] -= 1
    return hasil, lamaran


# ---------------------------------------------------------------------------
# 3. Metrik
# ---------------------------------------------------------------------------
