"""Modul bersama LK-04 Metode Numerik (dipakai Bagian 1, 2, 3).

JANGAN diubah sepihak. Kalau data asli dari dosen/LMS sudah ada,
cukup isi PATH_CITRA di bawah. Semua bagian otomatis memakai data yang sama.
"""
import numpy as np

# Isi dengan path citra asli (png/jpg) kalau ada. None = pakai data contoh.
PATH_CITRA = None

H_PIKSEL = 1.0  # jarak antar piksel (h), satuan piksel


def buat_citra_contoh(n=64):
    """Citra sintetis: objek mirip danau/pulau (gabungan 2 elips) di latar gelap.

    DATA CONTOH, bukan data tugas. Ganti dengan citra asli lewat PATH_CITRA.
    """
    y, x = np.mgrid[0:n, 0:n].astype(float)
    e1 = ((x - 30) / 18) ** 2 + ((y - 32) / 12) ** 2
    e2 = ((x - 40) / 10) ** 2 + ((y - 26) / 14) ** 2
    objek = np.minimum(e1, e2)                      # <1 berarti di dalam objek
    img = 40 + 160 / (1 + np.exp((objek - 1) * 12))  # tepi halus, 40..200
    return img


def muat_citra():
    """Kembalikan matriks intensitas 2D (float, skala abu-abu 0..255)."""
    if PATH_CITRA is None:
        return buat_citra_contoh()
    from PIL import Image
    return np.asarray(Image.open(PATH_CITRA).convert("L"), dtype=float)


def mask_objek(img, ambang=None):
    """Segmentasi sederhana: piksel objek = intensitas di atas ambang (default: titik tengah)."""
    if ambang is None:
        ambang = (img.min() + img.max()) / 2
    return img > ambang
