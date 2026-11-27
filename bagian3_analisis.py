"""BAGIAN 3 - Analisis galat pangkas (truncation error) + grafik pendukung laporan.   [TEMPLATE: diisi teman 3]

Yang dianalisis (kriteria dosen: analisis kesalahan pangkas 30%):
  a) Diferensial: galat Beda Terpusat O(h^2) vs Beda Maju O(h) pada fungsi uji yang turunan eksaknya diketahui.
  b) Integral   : galat Simpson 1/3 dan 3/8 (keduanya O(h^4)) pada fungsi uji yang integral eksaknya diketahui.
  c) Plot galat vs h pada skala log-log, baca kemiringan garis (orde konvergensi).

Fungsi bantu sudah ada. Isi bagian TODO.
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from bagian1_diferensial import beda_terpusat   # punya Bagian 1 (sudah jadi)
# from bagian2_integral import simpson_13, simpson_38   # aktifkan setelah Bagian 2 selesai

HASIL = "hasil/"

# Fungsi uji: f(x) = sin(x). Turunan eksak = cos(x). Integral eksak 0..pi = 2.
f = np.sin
f_turunan = np.cos
x0 = 1.0
INTEGRAL_EKSAK = 2.0


def beda_maju(f, x, h):
    return (f(x + h) - f(x)) / h


def beda_pusat_1d(f, x, h):
    return (f(x + h) - f(x - h)) / (2 * h)


def orde(h_list, galat):
    """Kemiringan garis log-log galat terhadap h = orde konvergensi empiris."""
    return np.polyfit(np.log(h_list), np.log(galat), 1)[0]


def main():
    h_list = np.array([0.5, 0.25, 0.125, 0.0625, 0.03125])
    # TODO 1: galat_maju   = |beda_maju(f, x0, h) - f_turunan(x0)|   untuk tiap h
    # TODO 2: galat_pusat  = |beda_pusat_1d(f, x0, h) - f_turunan(x0)|
    # TODO 3: orde(h_list, galat_maju) dan orde(h_list, galat_pusat)  -> harusnya ~1 dan ~2
    # TODO 4: galat Simpson 1/3 dan 3/8 untuk n yang sama (n genap & kelipatan 3, mis. n = 6, 12, 24, 48), orde ~4
    # TODO 5: plot log-log -> hasil/bagian3_galat.png ; tabel h, galat, orde -> salin ke laporan
    # TODO 6: analisis pangkas pada data citra: bandingkan luas Simpson (Bagian 2) vs jumlah piksel langsung
    pass


if __name__ == "__main__":
    main()
