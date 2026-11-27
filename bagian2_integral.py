"""BAGIAN 2 - Integral numerik: luas objek dengan Simpson 1/3 dan Simpson 3/8.   [TEMPLATE: diisi teman 2]

Ide: luas objek = integral lebar objek terhadap y.
    L(y) = jumlah piksel objek pada baris y (kali h)     ->  Luas = integral L(y) dy
Data L(y) sudah disiapkan di bawah. Tugasmu: isi 2 fungsi Simpson, jalankan, lengkapi tabel di laporan.

Rumus (n = jumlah pias, h = lebar pias):
    Simpson 1/3 (n genap)      : I ~ h/3  * [ f0 + 4*(f ganjil) + 2*(f genap dalam) + fn ]
    Simpson 3/8 (n kelipatan 3): I ~ 3h/8 * [ f0 + 3*(f bukan kelipatan 3) + 2*(f kelipatan 3 dalam) + fn ]
"""
import numpy as np
from common import muat_citra, mask_objek, H_PIKSEL

HASIL = "hasil/"


def siapkan_data():
    """Kembalikan (y, L): koordinat baris dan lebar objek per baris. SUDAH JADI, jangan diubah."""
    mask = mask_objek(muat_citra())
    L = mask.sum(axis=1) * H_PIKSEL
    y = np.arange(len(L)) * H_PIKSEL
    return y, L


def simpson_13(f, h):
    """TODO: hitung integral dengan Simpson 1/3. f = nilai di titik-titik berjarak h. Syarat: jumlah pias genap."""
    raise NotImplementedError("isi di sini")


def simpson_38(f, h):
    """TODO: hitung integral dengan Simpson 3/8. Syarat: jumlah pias kelipatan 3."""
    raise NotImplementedError("isi di sini")


def main():
    y, L = siapkan_data()
    h = H_PIKSEL
    n = len(L) - 1
    print(f"Jumlah pias n = {n}, h = {h}")
    # TODO 1: cek n genap? n kelipatan 3? Kalau tidak, atur rentang/gabungan (mis. 1/3 untuk sebagian, 3/8 untuk 3 pias terakhir)
    # TODO 2: hitung luas_13 = simpson_13(...), luas_38 = simpson_38(...)
    # TODO 3: pembanding: luas_piksel = mask.sum() * h**2  (hitung langsung jumlah piksel objek)
    # TODO 4: print hasil + selisih terhadap pembanding, simpan grafik L(y) ke hasil/bagian2_profil.png


if __name__ == "__main__":
    main()
