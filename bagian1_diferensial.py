"""BAGIAN 1 - Diferensial numerik: gradien Beda Terpusat + ekstraksi tepi.

Rumus (h = jarak piksel):
    df/dx (i,j) ~ [ f(i, j+1) - f(i, j-1) ] / (2h)     galat O(h^2)
    df/dy (i,j) ~ [ f(i+1, j) - f(i-1, j) ] / (2h)
    G = sqrt(gx^2 + gy^2)     tepi = piksel dengan G >= ambang
Di batas citra beda terpusat tidak punya tetangga, dipakai beda maju/mundur (galat O(h)).
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import muat_citra, H_PIKSEL

HASIL = "hasil/"


def beda_terpusat(f, h=1.0):
    """Gradien (gx, gy) dengan Central Difference. f: matriks 2D, indeks [baris=y, kolom=x]."""
    gx = np.empty_like(f)
    gy = np.empty_like(f)
    # interior: beda terpusat
    gx[:, 1:-1] = (f[:, 2:] - f[:, :-2]) / (2 * h)
    gy[1:-1, :] = (f[2:, :] - f[:-2, :]) / (2 * h)
    # batas: beda maju (sisi awal) dan beda mundur (sisi akhir)
    gx[:, 0] = (f[:, 1] - f[:, 0]) / h
    gx[:, -1] = (f[:, -1] - f[:, -2]) / h
    gy[0, :] = (f[1, :] - f[0, :]) / h
    gy[-1, :] = (f[-1, :] - f[-2, :]) / h
    return gx, gy


def ekstraksi_tepi(f, h=1.0, frac=0.25):
    """Kembalikan (gx, gy, magnitudo, peta_tepi, ambang). Ambang = frac * magnitudo maksimum."""
    gx, gy = beda_terpusat(f, h)
    mag = np.hypot(gx, gy)
    ambang = frac * mag.max()
    return gx, gy, mag, mag >= ambang, ambang


def verifikasi():
    """Cek kode: (1) cocok dengan np.gradient, (2) galat vs turunan analitik fungsi Gauss."""
    img = muat_citra()
    gx, gy = beda_terpusat(img, H_PIKSEL)
    rx, ry = np.gradient(img, H_PIKSEL, axis=(1, 0))
    selisih = max(np.abs(gx - rx).max(), np.abs(gy - ry).max())

    n = 64
    y, x = np.mgrid[0:n, 0:n].astype(float)
    s = 8.0
    g = np.exp(-((x - 32) ** 2 + (y - 32) ** 2) / (2 * s * s))
    gx_ana = -(x - 32) / s ** 2 * g
    gx_num, _ = beda_terpusat(g, 1.0)
    galat = np.abs(gx_num - gx_ana)[:, 1:-1]       # interior saja
    return selisih, galat.max(), galat.mean()


def main():
    img = muat_citra()
    gx, gy, mag, tepi, ambang = ekstraksi_tepi(img, H_PIKSEL)
    selisih, galat_max, galat_rata = verifikasi()

    print(f"Ukuran citra        : {img.shape}")
    print(f"Intensitas min/maks : {img.min():.1f} / {img.max():.1f}")
    print(f"|gx| maks, |gy| maks: {np.abs(gx).max():.3f}, {np.abs(gy).max():.3f}")
    print(f"Magnitudo maks      : {mag.max():.3f}")
    print(f"Ambang tepi (25%)   : {ambang:.3f}")
    print(f"Jumlah piksel tepi  : {int(tepi.sum())} dari {tepi.size}")
    print(f"Maks |beda vs np.gradient|        : {selisih:.2e}")
    print(f"Galat vs analitik (Gauss) maks    : {galat_max:.2e}, rata-rata {galat_rata:.2e}")

    # contoh perhitungan manual 1 piksel (untuk tabel laporan)
    i, j = np.unravel_index(np.argmax(mag[1:-1, 1:-1]), mag[1:-1, 1:-1].shape)
    i, j = i + 1, j + 1   # piksel dengan gradien terbesar (di tepi objek)
    manual = (img[i, j + 1] - img[i, j - 1]) / (2 * H_PIKSEL)
    manual_y = (img[i + 1, j] - img[i - 1, j]) / (2 * H_PIKSEL)
    print(f"Contoh piksel (baris {i}, kolom {j}): f(j+1)={img[i,j+1]:.3f}, f(j-1)={img[i,j-1]:.3f}, gx={manual:.3f}")
    print(f"                                   f(i+1)={img[i+1,j]:.3f}, f(i-1)={img[i-1,j]:.3f}, gy={manual_y:.3f}, |G|={mag[i,j]:.3f}")

    fig, ax = plt.subplots(1, 4, figsize=(15, 3.8))
    for a, d, t, cm in zip(ax, [img, gx, gy, mag],
                           ["Citra asal f(x,y)", "Gradien gx (df/dx)", "Gradien gy (df/dy)", "Magnitudo |G|"],
                           ["gray", "RdBu", "RdBu", "magma"]):
        im = a.imshow(d, cmap=cm)
        a.set_title(t, fontsize=10); a.axis("off")
        fig.colorbar(im, ax=a, fraction=0.046)
    plt.tight_layout(); plt.savefig(HASIL + "bagian1_gradien.png", dpi=150); plt.close()

    fig, ax = plt.subplots(1, 2, figsize=(8, 4))
    ax[0].imshow(img, cmap="gray"); ax[0].set_title("Citra asal"); ax[0].axis("off")
    ax[1].imshow(tepi, cmap="gray"); ax[1].set_title("Tepi (beda terpusat, ambang 25%)"); ax[1].axis("off")
    plt.tight_layout(); plt.savefig(HASIL + "bagian1_tepi.png", dpi=150); plt.close()

    np.save(HASIL + "peta_tepi.npy", tepi)   # dipakai Bagian 2 & 3 jika perlu


if __name__ == "__main__":
    main()
