# Tahap B: Matriks aplikasi

Dicek 1 Desember 2026. Versi APT mengikuti repositori Ubuntu 24.04 pada saat build; salin dari `/var/log/artstudio-apps.txt`.

## Wajib (APT)

| Aplikasi | Kategori | Sumber resmi | Cara buka | Uji fungsi | Status |
|---|---|---|---|---|---|
| GIMP | Edit gambar | gimp.org | menu atau `gimp` | Buka contoh-gambar.png, crop, ekspor JPG | BELUM DIUJI |
| Inkscape | Vektor | inkscape.org | `inkscape` | Buka contoh-vektor.svg, ubah warna, ekspor PNG | BELUM DIUJI |
| Kdenlive | Video | kdenlive.org | `kdenlive` | Impor gambar dan audio, render MP4 5 detik | BELUM DIUJI |
| Krita | Digital painting | krita.org | `krita` | Kanvas baru, gambar kuas, simpan .kra | BELUM DIUJI |
| Audacity | Audio | audacityteam.org | `audacity` | Buka contoh-audio.wav, fade out, ekspor | BELUM DIUJI |

Dependensi diurus APT. Lisensi: perangkat lunak open source dari repositori Ubuntu.

## Tambahan ArtCraft (.deb dari GitHub `storytold/<app>`, diverifikasi dengan SHA256SUMS.txt)

| Aplikasi | Versi | Status menurut situs | Ukuran .deb | Fungsi | Uji fungsi | Status |
|---|---|---|---|---|---|---|
| PhotoCraft | 0.23.1 | Early alpha | 142 MB | Edit gambar | Buka PNG, simpan | BELUM DIUJI |
| VectorCraft | 0.25.1 | In development | 232 MB | Ilustrasi vektor | Buka SVG, simpan | BELUM DIUJI |
| FilmCraft | 0.21.0 | In development | 123 MB | Edit video | Proyek baru, impor media | BELUM DIUJI |
| LightCraft | 0.22.0 | In development | 135 MB | Foto dan RAW | Impor foto | BELUM DIUJI |
| PdfCraft | 0.23.0 | Early alpha | 164 MB | PDF | Buka contoh-dokumen.pdf | BELUM DIUJI |
| SoundCraft | 0.21.0 | In development | 30 MB | DAW | Impor WAV, putar | BELUM DIUJI |

- Sumber: https://getartcraft.com/apps dan halaman detail tiap aplikasi. Semua URL .deb merespons HTTP 200.
- Cara buka: dari menu aplikasi.
- Dependensi runtime: tidak disebut di situs.
- **Lisensi: situs hanya menulis "permissive licenses" tanpa nama lisensi.** Cek file LICENSE di tiap repositori sebelum mengunggah ISO ke publik.
- Kalau gagal dipasang atau tidak bisa jalan (misalnya GPU di VM tidak cukup), catat alasannya. Jangan dimasukkan ke hitungan 5 aplikasi.
