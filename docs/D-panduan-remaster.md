# Tahap D: Panduan remastering

Build sudah dijalankan 1 Desember 2026 memakai Cubic 2026.09.110 di WSL2 Ubuntu 24.04 (pengganti VM build di langkah 2). Hasil: `artstudio-linux-1.0-amd64.iso`, 7.757.033.472 byte, kompresi gzip, kernel 7.0.0-31. Syarat: ruang kosong 60 GB atau lebih (lihat Tahap A).

## 1. HOST: unduh dan verifikasi ISO

Unduh `ubuntu-24.04.5.1-desktop-amd64.iso` (5,8 GB) dan `SHA256SUMS` dari https://releases.ubuntu.com/24.04/ .

```powershell
Get-FileHash .\ubuntu-24.04.5.1-desktop-amd64.iso -Algorithm SHA256
```

Hasilnya harus sama dengan baris file tersebut di `SHA256SUMS`.

## 2. HOST: buat VM build

VirtualBox, New: Ubuntu 64-bit, 4 CPU, 6144 MB RAM, disk 80 GB dinamis, pasang ISO tadi, instal Ubuntu seperti biasa. Lalu pasang Guest Additions dan aktifkan Shared Folder yang berisi ISO dan folder `artstudio-linux`.

## 3. VM build: pasang Cubic

```bash
sudo apt-add-repository universe
sudo apt-add-repository ppa:cubic-wizard/release
sudo apt update
sudo apt install --no-install-recommends cubic
cubic --version
```

Catat versinya untuk laporan.

## 4. VM build: buat proyek Cubic

1. Salin ISO dan folder `artstudio-linux` ke disk VM, jangan kerja langsung di shared folder.
2. Buka Cubic, pilih folder proyek kosong, mis. `~/cubic-artstudio`.
3. Pilih ISO asli. Isi:
   - Volume ID: `ArtStudio Linux 1.0`
   - Disk name: `ArtStudio-Linux 1.0 LTS "Noble Numbat" - Release amd64`
   - Filename: `artstudio-linux-1.0-amd64.iso`
4. Next sampai muncul terminal chroot.

## 5. CHROOT: salin file dan jalankan skrip

Seret folder `artstudio-linux` ke jendela terminal Cubic (atau tombol Copy), lalu:

```bash
cd artstudio-linux
bash remaster/customize.sh --di-dalam-chroot
```

Verifikasi:

```bash
cat /var/log/artstudio-apps.txt
grep PRETTY_NAME /etc/os-release
cat /etc/dconf/db/local.d/00-artstudio
ls /etc/skel
```

Harus ada 5 aplikasi APT. Baris `GAGAL` hanya boleh pada aplikasi ArtCraft.

Setelah verifikasi, hapus salinan folder proyek dari chroot supaya tidak ikut ke ISO:

```bash
cd .. && rm -r artstudio-linux
```

## 6. Cubic: build ISO

1. Halaman paket: jangan hapus paket apa pun.
2. Halaman kompresi: `xz` (lebih kecil, lebih lama) atau `gzip` (lebih cepat).
3. Generate. Salin ISO dan checksum ke shared folder.

Screenshot setiap halaman untuk BAB III.

## Error umum

| Gejala | Penanganan |
|---|---|
| Installer "Something went wrong" saat dibuka | Disk name harus berformat `Nama versi LTS "Noble Numbat" - Release amd64`, lalu Generate ulang (terjadi pada build pertama) |
| `Tolak: skrip ini mengubah sistem` | Tambahkan `--di-dalam-chroot`, hanya di chroot |
| `$'\r': command not found` | `sed -i 's/\r$//' remaster/customize.sh` |
| `Unable to locate package kdenlive` | `add-apt-repository -y universe && apt-get update` |
| Download ArtCraft gagal | Cek jaringan di chroot, jalankan ulang skrip |
| `No space left on device` | Tambah disk VM build |
| Wallpaper tidak berubah di ISO | Jalankan `dconf update`, pastikan file wallpaper ada, build ulang |
