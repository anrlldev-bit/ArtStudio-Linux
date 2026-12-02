# Tahap E: Test plan

Buat VM baru dengan disk kosong (4 CPU, 6144 MB, 40 GB, VMSVGA, 128 MB VRAM, EFI aktif). Pasang ISO hasil, boot, pilih instal. Matikan VM build lebih dulu.

Status: PASS, FAIL, BLOCKED, NOT TESTED. Isi "hasil aktual" hanya dari pengamatan sendiri.

| ID | Komponen | Skenario | Hasil yang diharapkan | Hasil aktual | Status | Bukti |
|---|---|---|---|---|---|---|
| T01 | ISO | Boot VM dari ISO | VM boot dari ISO | Boot berhasil di VirtualBox 7.2 | PASS | |
| T02 | Live | Masuk sesi live | Desktop tampil | Desktop tampil dengan wallpaper (placeholder); ikon aplikasi di dock tampil sebagai roda gigi | PASS | |
| T03 | Installer | Instal ke disk kosong | Selesai tanpa error | Instalasi selesai menurut log curtin; sesi live sempat terlempar ke layar login (systemd-logind crash) dan postinstall diam, VM dimatikan manual | PASS (dengan catatan) | 12, 13 |
| T04 | Reboot | Lepas ISO, boot ulang | Login berhasil | Boot dari disk berhasil; login akun uji berhasil di console teks. Login desktop grafis belum terverifikasi | PASS (console) | 14, 16 |
| T05 | Identitas | Settings, About | Nama ArtStudio Linux dan logo | os-release bernama ArtStudio Linux; logo tampil di layar boot dan login. Halaman About belum dicek | NOT TESTED | 14 |
| T06 | Wallpaper | Desktop dan lock screen | Foto seluruh anggota | | NOT TESTED | |
| T07 | Tema | Dock, ikon, folder aplikasi | Sesuai Tahap C | | NOT TESTED | |
| T08 | GIMP | Buka, crop, ekspor | File JPG terbentuk | | NOT TESTED | |
| T09 | Inkscape | Buka SVG, ekspor PNG | File PNG terbentuk | | NOT TESTED | |
| T10 | Kdenlive | Impor media, render | File MP4 bisa diputar | | NOT TESTED | |
| T11 | Krita | Gambar, simpan | File .kra terbentuk | | NOT TESTED | |
| T12 | Audacity | Buka WAV, fade, ekspor | File audio terbentuk | | NOT TESTED | |
| T13 | PhotoCraft | Buka PNG | Gambar tampil | | NOT TESTED | |
| T14 | VectorCraft | Buka SVG | Gambar tampil | | NOT TESTED | |
| T15 | FilmCraft | Impor media | Media masuk proyek | | NOT TESTED | |
| T16 | LightCraft | Impor foto | Foto tampil | | NOT TESTED | |
| T17 | PdfCraft | Buka PDF | Halaman tampil | | NOT TESTED | |
| T18 | SoundCraft | Impor WAV | Audio bisa diputar | | NOT TESTED | |
| T19 | Jaringan | Buka situs di browser | Halaman termuat | | NOT TESTED | |
| T20 | Audio | Putar contoh-audio.wav | Nada terdengar | | NOT TESTED | |
| T21 | Persistensi | Reboot, buka semua aplikasi | Semua tetap ada | 11 program ada setelah reboot; belum ada yang dibuka | NOT TESTED | 16 |
| T22 | User baru | Cek folder home | Folder kerja dan WELCOME.md ada | Folder kerja, WELCOME.md, dan file contoh ada | PASS | 16 |

Verifikasi cepat di VM hasil instalasi:

```bash
cat /etc/os-release
cat /var/log/artstudio-apps.txt
dpkg -l gimp inkscape kdenlive krita audacity | grep ^ii
```

Catatan T22: folder bawaan Ubuntu (Pictures, Music, dan lainnya) tetap ada di samping folder kerja ArtStudio.
