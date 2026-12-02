#!/usr/bin/env bash
# Tampilan gaya macOS: ikon sendiri, dock melayang, tombol jendela di kiri, panel transparan.
# Jalankan DI DALAM CHROOT setelah aplikasi terpasang (dipanggil juga oleh customize.sh).
set -euo pipefail
[[ " $* " == *" --di-dalam-chroot "* ]] || { echo "Tolak: jalankan hanya di chroot dengan --di-dalam-chroot." >&2; exit 1; }

HERE=$(cd "$(dirname "$0")" && pwd)
BRAND="$HERE/../branding"
THEME=/usr/share/icons/ArtStudio
APPS="$THEME/scalable/apps"
mkdir -p "$APPS"

# Nama ikon dibaca dari file .desktop yang terpasang, jangan ditebak.
use_icon() { # <svg> <paket>
  local f name
  while read -r f; do
    [[ -f $f ]] && ! grep -q '^NoDisplay=true' "$f" || continue
    name=$(sed -n 's/^Icon=//p' "$f" | head -n1)
    install -Dm644 "$BRAND/icons/$1.svg" "/usr/share/artstudio/icons/$1.svg"
    sed -i "s,^Icon=.*,Icon=/usr/share/artstudio/icons/$1.svg," "$f"
    echo "ikon $1 -> $f"
    return 0
  done < <(dpkg -L "$2" "$2-data" 2>/dev/null | grep -E '^/usr/share/applications/.*\.desktop$')
  echo "PERINGATAN: .desktop untuk $2 tidak ditemukan"
}
for p in gimp inkscape kdenlive krita audacity photocraft vectorcraft filmcraft lightcraft pdfcraft soundcraft; do
  use_icon "$p" "$p"
done
use_icon files nautilus
for pair in files:org.gnome.Nautilus files:system-file-manager terminal:org.gnome.Terminal terminal:utilities-terminal \
            settings:org.gnome.Settings settings:preferences-system trash:user-trash trash:user-trash-full; do
  install -m644 "$BRAND/icons/${pair%:*}.svg" "$APPS/${pair#*:}.svg"
done
cat > "$THEME/index.theme" <<EOF
[Icon Theme]
Name=ArtStudio
Inherits=Yaru-purple,Yaru,hicolor
Directories=scalable/apps

[scalable/apps]
Size=128
MinSize=16
MaxSize=512
Type=Scalable
Context=Applications
EOF

EXT=/usr/share/gnome-shell/extensions/artstudio@local
mkdir -p "$EXT"
cat > "$EXT/metadata.json" <<'EOF'
{"uuid":"artstudio@local","name":"ArtStudio Panel","description":"Panel transparan dan jam di kanan","shell-version":["46"]}
EOF
cat > "$EXT/extension.js" <<'EOF'
import * as Main from 'resource:///org/gnome/shell/ui/main.js';
import {Extension} from 'resource:///org/gnome/shell/extensions/extension.js';

export default class ArtStudioPanel extends Extension {
    enable() {
        this._clock = Main.panel.statusArea.dateMenu.container;
        this._center = this._clock.get_parent();
        this._center.remove_child(this._clock);
        Main.panel._rightBox.add_child(this._clock);
    }

    disable() {
        this._clock.get_parent().remove_child(this._clock);
        this._center.add_child(this._clock);
        this._clock = this._center = null;
    }
}
EOF
cat > "$EXT/stylesheet.css" <<'EOF'
#panel { background-color: rgba(20, 16, 40, 0.55); height: 28px; font-size: 13px; }
#dashtodockContainer #dash .dash-background { border-radius: 22px; border: 1px solid rgba(255,255,255,0.35); }
EOF

mkdir -p /etc/dconf/db/local.d
cat > /etc/dconf/db/local.d/10-artstudio-ui <<'EOF'
[org/gnome/desktop/interface]
icon-theme='ArtStudio'
color-scheme='default'
gtk-theme='Yaru-purple'

[org/gnome/desktop/wm/preferences]
button-layout='close,minimize,maximize:'

[org/gnome/shell]
enabled-extensions=['artstudio@local']

[org/gnome/shell/extensions/dash-to-dock]
dock-position='BOTTOM'
extend-height=false
dock-fixed=true
dash-max-icon-size=52
transparency-mode='FIXED'
background-opacity=0.35
custom-theme-shrink=false
running-indicator-style='DOTS'
show-mounts=false
show-trash=true
EOF
dconf update

# Logo login harus kecil; versi 512 px menutupi daftar user.
install -m644 "$BRAND/logo/artstudio-watermark.png" /usr/share/pixmaps/artstudio-login.png
GDM=/etc/gdm3/greeter.dconf-defaults
[[ -f $GDM ]] && sed -i "s,pixmaps/artstudio\.png,pixmaps/artstudio-login.png," "$GDM"
install -Dm644 "$BRAND/wallpaper/artstudio-wallpaper.png" /usr/share/backgrounds/artstudio/wallpaper.png
gtk-update-icon-cache -f "$THEME" >/dev/null 2>&1 || true
# Cache hicolor yang basi membuat ikon aplikasi tampil sebagai roda gigi.
gtk-update-icon-cache -f /usr/share/icons/hicolor >/dev/null 2>&1 || rm -f /usr/share/icons/hicolor/icon-theme.cache

echo "icon-theme: $(DCONF_PROFILE=user dconf read /org/gnome/desktop/interface/icon-theme)"
echo "UI selesai"
