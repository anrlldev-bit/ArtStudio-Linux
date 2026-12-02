# Tahap C: Identitas visual dan aset

| Peran | Warna |
|---|---|
| Dasar | Charcoal `#16151C` |
| Teks | Off-white `#F0EEE8` |
| Aksen utama | Violet `#8B5CF6` |
| Aksen kedua | Cyan `#22D3EE` |

Logo: huruf "A" violet dengan titik cyan di kotak charcoal.

## Struktur folder

```
artstudio-linux/
  branding/logo/        artstudio-logo.svg, .png, artstudio-watermark.png
  branding/wallpaper/   artstudio-wallpaper.png
  remaster/             customize.sh, WELCOME.md, samples/
  tools/                make_branding.py, make_report.py
  screenshots/          bukti asli dari VM kelompok
  docs/                 tahap A sampai H, laporan
```

Tema dan ikon memakai Yaru ungu bawaan Ubuntu, jadi tidak ada folder tema sendiri.

## Memasang foto anggota

Wallpaper saat ini masih **placeholder**. Dari folder `artstudio-linux`:

```powershell
python tools/make_branding.py "C:\path\foto-kelompok.jpg" --names "Nama 1, Nama 2, Nama 3"
```

Foto per orang juga bisa: berikan beberapa file sekaligus. Gunakan foto asli, bukan AI atau stok.

## Yang diterapkan `customize.sh`

- Wallpaper desktop dan lock screen
- Nama distro di `os-release` (halaman About) dan `/etc/issue`
- Logo di About, layar login, dan layar boot
- Mode gelap, tema Yaru ungu, dock di bawah dengan aplikasi kreatif
- Folder aplikasi per kategori
- Folder kerja, panduan, dan file contoh untuk setiap user baru

Mode terang bisa dipilih di Settings, Appearance. Installer Ubuntu sendiri tetap bermerek Ubuntu.
