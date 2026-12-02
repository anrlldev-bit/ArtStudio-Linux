#!/usr/bin/env bash
# Jalankan DI DALAM CHROOT Cubic, sebagai root, basis Ubuntu 24.04 amd64.
# Salin dulu folder artstudio-linux (berisi remaster/ dan branding/) ke chroot.
#   bash remaster/customize.sh --di-dalam-chroot [--izinkan-placeholder]
set -euo pipefail

[[ " $* " == *" --di-dalam-chroot "* ]] || { echo "Tolak: skrip ini mengubah sistem. Jalankan hanya di chroot Cubic dengan --di-dalam-chroot." >&2; exit 1; }
[[ $EUID -eq 0 ]] || { echo "Harus root." >&2; exit 1; }
. /etc/os-release
[[ ${VERSION_ID:-} == "24.04" ]] || { echo "Basis harus Ubuntu 24.04, terdeteksi: ${VERSION_ID:-?}" >&2; exit 1; }

HERE=$(cd "$(dirname "$0")" && pwd)
BRAND="$HERE/../branding"
for f in logo/artstudio-logo.png logo/artstudio-logo.svg logo/artstudio-watermark.png wallpaper/artstudio-wallpaper.png; do
  [[ -f "$BRAND/$f" ]] || { echo "Aset hilang: branding/$f. Jalankan tools/make_branding.py dulu." >&2; exit 1; }
done

export DEBIAN_FRONTEND=noninteractive
LOG=/var/log/artstudio-apps.txt
: > "$LOG"

echo "== Aplikasi dari repositori Ubuntu (wajib) =="
apt-get update
apt-get install -y software-properties-common
add-apt-repository -y universe
apt-get update
APT_APPS=(gimp inkscape kdenlive krita audacity)
apt-get install -y "${APT_APPS[@]}" dconf-cli curl ca-certificates
for p in "${APT_APPS[@]}"; do
  echo "$p $(dpkg-query -W -f='${Version}' "$p") apt" >> "$LOG"
done

echo "== Aplikasi ArtCraft (tambahan, boleh gagal) =="
ARTCRAFT=(photocraft:0.23.1 vectorcraft:0.25.1 filmcraft:0.21.0 lightcraft:0.22.0 pdfcraft:0.23.0 soundcraft:0.21.0)
TMP=$(mktemp -d)
for item in "${ARTCRAFT[@]}"; do
  app=${item%:*}; ver=${item#*:}
  deb="$app-$ver-linux-x86_64.deb"
  url="https://github.com/storytold/$app/releases/download/v$ver"
  if mkdir -p "$TMP/$app" \
     && curl -fL --retry 3 -o "$TMP/$app/$deb" "$url/$deb" \
     && curl -fL --retry 3 -o "$TMP/$app/SHA256SUMS.txt" "$url/SHA256SUMS.txt" \
     && grep -E "[ *]$deb\$" "$TMP/$app/SHA256SUMS.txt" > "$TMP/$app/check.txt" \
     && (cd "$TMP/$app" && sha256sum -c check.txt) \
     && apt-get install -y "$TMP/$app/$deb"; then
    echo "$app $ver deb $url/$deb" >> "$LOG"
  else
    echo "$app $ver GAGAL" >> "$LOG"
  fi
  rm -rf "${TMP:?}/$app"
done
rm -rf "$TMP"

echo "== Branding =="
install -Dm644 "$BRAND/logo/artstudio-logo.svg" /usr/share/icons/hicolor/scalable/apps/artstudio.svg
install -Dm644 "$BRAND/logo/artstudio-logo.png" /usr/share/pixmaps/artstudio.png
install -Dm644 "$BRAND/wallpaper/artstudio-wallpaper.png" /usr/share/backgrounds/artstudio/wallpaper.png

# ID dan VERSION_CODENAME sengaja tidak diubah: apt dan tool Ubuntu membacanya.
[[ -f /usr/lib/os-release.ubuntu ]] || cp /usr/lib/os-release /usr/lib/os-release.ubuntu
sed -i -e 's/^PRETTY_NAME=.*/PRETTY_NAME="ArtStudio Linux 1.0"/' -e 's/^NAME=.*/NAME="ArtStudio Linux"/' /usr/lib/os-release
sed -i '/^LOGO=/d' /usr/lib/os-release
echo 'LOGO=artstudio' >> /usr/lib/os-release
echo 'ArtStudio Linux 1.0 \n \l' > /etc/issue

# Logo layar boot (tema Plymouth bawaan Ubuntu).
WM=/usr/share/plymouth/themes/spinner/watermark.png
if [[ -f $WM ]]; then
  [[ -f $WM.ubuntu ]] || cp "$WM" "$WM.ubuntu"
  install -m644 "$BRAND/logo/artstudio-watermark.png" "$WM"
  update-initramfs -u
fi

# Logo layar login.
install -m644 "$BRAND/logo/artstudio-watermark.png" /usr/share/pixmaps/artstudio-login.png
GDM=/etc/gdm3/greeter.dconf-defaults
if [[ -f $GDM ]] && ! grep -q artstudio "$GDM"; then
  printf "\n[org/gnome/login-screen]\nlogo='/usr/share/pixmaps/artstudio-login.png'\n" >> "$GDM"
fi

echo "== Default desktop (dconf) =="
# Cari nama file .desktop yang benar-benar terpasang, jangan ditebak.
desktop_of() {
  local f
  # Sebagian paket menaruh .desktop di paket -data; entri tersembunyi dilewati.
  while read -r f; do
    [[ -f $f ]] && ! grep -q '^NoDisplay=true' "$f" && { basename "$f"; return 0; }
  done < <(dpkg -L "$1" "$1-data" 2>/dev/null | grep -E '^/usr/share/applications/.*\.desktop$')
  return 0
}
list() {
  local out="" p d
  for p in "$@"; do
    d=$(desktop_of "$p")
    [[ -n $d ]] && out+="'$d', "
  done
  echo "[${out%, }]"
}

FAVS=$(list photocraft vectorcraft filmcraft gimp inkscape kdenlive krita audacity)
FAVS="['org.gnome.Nautilus.desktop', ${FAVS#[}"
FAVS=${FAVS/, ]/]}

mkdir -p /etc/dconf/profile /etc/dconf/db/local.d
[[ -f /etc/dconf/profile/user ]] || printf 'user-db:user\nsystem-db:local\n' > /etc/dconf/profile/user
grep -qx 'system-db:local' /etc/dconf/profile/user || echo 'system-db:local' >> /etc/dconf/profile/user

{
cat <<EOF
[org/gnome/desktop/background]
picture-uri='file:///usr/share/backgrounds/artstudio/wallpaper.png'
picture-uri-dark='file:///usr/share/backgrounds/artstudio/wallpaper.png'
picture-options='zoom'

[org/gnome/desktop/screensaver]
picture-uri='file:///usr/share/backgrounds/artstudio/wallpaper.png'

[org/gnome/desktop/interface]
color-scheme='prefer-dark'
gtk-theme='Yaru-purple-dark'
icon-theme='Yaru-purple'

[org/gnome/shell]
favorite-apps=$FAVS

[org/gnome/shell/extensions/dash-to-dock]
dock-position='BOTTOM'
extend-height=false
dash-max-icon-size=40

[org/gnome/desktop/app-folders]
folder-children=['Image', 'Vector', 'Video', 'Photo', 'Audio', 'Documents']
EOF
for row in "Image:gimp krita photocraft" "Vector:inkscape vectorcraft" "Video:kdenlive filmcraft" \
           "Photo:lightcraft" "Audio:audacity soundcraft" "Documents:pdfcraft"; do
  name=${row%%:*}
  # shellcheck disable=SC2086
  printf "\n[org/gnome/desktop/app-folders/folders/%s]\nname='%s'\napps=%s\n" "$name" "$name" "$(list ${row#*:})"
done
} > /etc/dconf/db/local.d/00-artstudio
dconf update

echo "== Folder kerja dan panduan untuk user baru =="
for d in "Creative Projects" Images Videos Audio Exports Templates; do
  mkdir -p "/etc/skel/$d"
done
cp "$HERE/WELCOME.md" "/etc/skel/Creative Projects/WELCOME.md"
cp "$HERE"/samples/* "/etc/skel/Creative Projects/"

apt-get clean
rm -rf /var/lib/apt/lists/*

echo "== Hasil pemasangan (salin ke laporan) =="
cat "$LOG"
grep -q GAGAL "$LOG" && echo "PERINGATAN: ada aplikasi ArtCraft yang gagal. 5 aplikasi apt tetap terpasang." || true

bash "$HERE/ui.sh" --di-dalam-chroot
