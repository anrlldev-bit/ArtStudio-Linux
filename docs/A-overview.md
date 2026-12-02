# Tahap A: Overview dan keputusan teknis

Status fakta: dicek 1 Desember 2026 ke situs resmi. Apa pun yang belum dijalankan ditandai **BELUM DIUJI**.

| Item | Keputusan | Alasan |
|---|---|---|
| Nama | ArtStudio Linux, "Create Without Limits." | Sesuai tugas |
| Basis | Ubuntu 24.04.5.1 LTS Desktop amd64, `ubuntu-24.04.5.1-desktop-amd64.iso` (6.250.332.160 byte) | LTS yang sudah matang. 26.04.1 tersedia, tetapi lebih baru sehingga risikonya lebih tinggi |
| Desktop | GNOME bawaan Ubuntu | Tidak perlu memasang desktop lain |
| Tool remaster | Cubic dari `ppa:cubic-wizard/release` (build 2026.09.110, ada untuk 24.04) | GUI, mengurus layer squashfs dan boot ISO |
| VM | VirtualBox 7.2 | Sudah terpasang di komputer pengerjaan |
| Aplikasi wajib | GIMP, Inkscape, Kdenlive, Krita, Audacity (APT) | Stabil, memenuhi syarat minimal 5 |
| Aplikasi tambahan | 6 aplikasi ArtCraft (.deb resmi) | Fokus tema, tetapi statusnya alpha atau pengembangan |

## Kebutuhan ruang disk

Perkiraan, bukan angka pasti:

| Kebutuhan | Ruang |
|---|---|
| ISO Ubuntu | 6,3 GB |
| Folder kerja Cubic | 15 sampai 20 GB |
| ISO hasil | 7 sampai 8 GB |
| Disk VM uji | 20 sampai 30 GB terpakai |
| **Total aman** | **60 GB atau lebih** |

Komputer pengerjaan hanya punya sekitar 15 GB kosong di `C:` saat dicek pada 1 Desember 2026. Kosongkan ruang atau pakai SSD eksternal sebelum Tahap D.

## Spesifikasi VM

| VM | CPU | RAM | Disk | VRAM |
|---|---|---|---|---|
| Build (Cubic) | 4 vCPU | 6 GB | 80 GB dinamis | 128 MB |
| Uji instalasi | 4 vCPU | 6 GB (minimal 4 GB) | 40 GB dinamis | 128 MB |

RAM host 15,7 GB, jadi jalankan satu VM saja pada satu waktu.
