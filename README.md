# ArtStudio Linux

Distro turunan Ubuntu 24.04 LTS untuk kerja kreatif: edit gambar, vektor, video, foto, audio, dan PDF. Dibuat dengan [Cubic](https://launchpad.net/cubic) untuk tugas UAS Praktikum Sistem Operasi.

Proyek mahasiswa. Bukan distro resmi, tidak berafiliasi dengan Canonical maupun ArtCraft.

## Isi

- GNOME dengan tampilan gaya macOS: ikon sendiri, dock melayang, tombol jendela di kiri, panel transparan
- GIMP, Inkscape, Kdenlive, Krita, Audacity dari repositori Ubuntu
- PhotoCraft, VectorCraft, FilmCraft, LightCraft, PdfCraft, SoundCraft dari [ArtCraft](https://getartcraft.com/apps) (masih alpha atau dalam pengembangan, `.deb` dicek dengan SHA256)
- Folder kerja, panduan singkat, dan file contoh untuk user baru

## Struktur

```
branding/   logo, wallpaper, ikon aplikasi (SVG)
remaster/   customize.sh dan ui.sh, dijalankan di chroot Cubic
tools/      skrip Python pembuat logo, wallpaper, dan ikon
docs/       perancangan, panduan build, test plan, storyboard video
```

## Cara build

Butuh Ubuntu dengan Cubic dan ruang kosong 60 GB atau lebih. Panduan lengkap di [docs/D-panduan-remaster.md](docs/D-panduan-remaster.md). Ringkasnya:

1. Unduh `ubuntu-24.04.5.1-desktop-amd64.iso` dari releases.ubuntu.com dan cek SHA256.
2. Buat aset: `python tools/make_branding.py` dan `python tools/make_icons.py`
3. Buka proyek di Cubic, salin folder ini ke chroot, lalu:

   ```bash
   bash remaster/customize.sh --di-dalam-chroot
   ```

4. Isi Disk Name Cubic dengan format `ArtStudio-Linux 1.0 LTS "Noble Numbat" - Release amd64`. Format lain membuat installer Ubuntu gagal terbuka.
5. Generate ISO.

Foto kelompok untuk wallpaper: `python tools/make_branding.py foto.jpg --names "Nama 1, Nama 2"`.

## Status

ISO berhasil dibuat, boot di VirtualBox, dan terpasang ke VM. Belum diuji: membuka tiap aplikasi, instalasi ulang dari ISO terbaru, dan perangkat fisik. Hasil lengkap ada di [docs/E-pengujian.md](docs/E-pengujian.md).
