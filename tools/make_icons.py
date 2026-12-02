"""Buat ikon aplikasi ArtStudio (gaya squircle) ke branding/icons/*.svg."""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "branding" / "icons"

W = 'fill="#fff"'
LINE = 'fill="none" stroke="#fff" stroke-width="44" stroke-linecap="round" stroke-linejoin="round"'

# nama: (warna atas, warna bawah, gambar di kanvas 1024)
ICONS = {
    # Foto/gambar: kuas di atas bingkai
    "gimp": ("#a8a29e", "#57534e",
             f'<rect x="196" y="260" width="520" height="440" rx="56" {LINE}/>'
             f'<path d="M232 640 L390 480 L500 590 L570 520 L690 640" {LINE}/>'
             f'<path d="M846 150 L600 440 L560 530 L650 490 L896 200 Z" fill="#fde68a"/>'),
    # Vektor: mata pena dan garis lengkung
    "inkscape": ("#3b4a6b", "#101828",
                 f'<path d="M512 150 L690 440 L600 640 H424 L334 440 Z" {W}/>'
                 f'<path d="M512 170 V420" stroke="#1d2940" stroke-width="30" stroke-linecap="round"/>'
                 f'<circle cx="512" cy="452" r="52" fill="#1d2940"/>'
                 f'<rect x="404" y="668" width="216" height="62" rx="20" {W}/>'
                 f'<path d="M190 830 C 330 740, 450 900, 580 830 S 760 760, 836 800" fill="none" stroke="#38bdf8" stroke-width="46" stroke-linecap="round"/>'),
    # Video: papan klaper
    "kdenlive": ("#38bdf8", "#1d4ed8",
                 f'<rect x="192" y="420" width="640" height="380" rx="56" {W}/>'
                 f'<path d="M186 300 L792 170 L822 304 L216 436 Z" {W}/>'
                 f'<path d="M300 276 L398 396 M470 240 L568 360 M640 204 L738 322" stroke="#1d4ed8" stroke-width="52"/>'
                 f'<path d="M440 524 L640 626 L440 728 Z" fill="#2563eb"/>'),
    # Lukis digital: palet
    "krita": ("#f9a8d4", "#be185d",
              f'<path d="M512 170 C270 170 160 340 180 520 C202 724 380 860 540 842 C640 830 600 730 650 690 C720 636 856 700 858 500 C860 300 716 170 512 170 Z" {W}/>'
              f'<circle cx="340" cy="420" r="62" fill="#ef4444"/><circle cx="500" cy="320" r="62" fill="#f59e0b"/>'
              f'<circle cx="680" cy="390" r="62" fill="#22c55e"/><circle cx="350" cy="610" r="62" fill="#3b82f6"/>'),
    # Audio: headphone + gelombang
    "audacity": ("#fbbf24", "#c2410c",
                 f'<path d="M224 640 V500 C224 120 800 120 800 500 V640" {LINE}/>'
                 f'<rect x="176" y="560" width="150" height="260" rx="64" {W}/><rect x="698" y="560" width="150" height="260" rx="64" {W}/>'
                 f'<path d="M400 650 V730 M458 580 V800 M516 630 V750 M574 540 V840 M632 640 V740" {LINE}/>'),
    # PhotoCraft: gunung dan matahari
    "photocraft": ("#a78bfa", "#5b21b6",
                   f'<circle cx="680" cy="340" r="100" fill="#fde047"/>'
                   f'<path d="M150 780 L400 400 L560 640 L660 520 L874 780 Z" {W}/>'),
    # VectorCraft: pen tool
    "vectorcraft": ("#fb923c", "#b91c1c",
                    f'<path d="M512 170 L720 520 L624 720 H400 L304 520 Z" {W}/>'
                    f'<path d="M512 190 V470" stroke="#c2410c" stroke-width="32"/>'
                    f'<circle cx="512" cy="520" r="60" fill="#c2410c"/>'
                    f'<rect x="372" y="756" width="280" height="90" rx="24" {W}/>'),
    # FilmCraft: rol film
    "filmcraft": ("#34d399", "#065f46",
                  f'<circle cx="512" cy="512" r="330" {W}/>'
                  + "".join(f'<circle cx="{x}" cy="{y}" r="82" fill="#047857"/>' for x, y in
                            [(512, 322), (693, 453), (624, 666), (400, 666), (331, 453)])
                  + '<circle cx="512" cy="512" r="44" fill="#047857"/>'),
    # LightCraft: diafragma lensa
    "lightcraft": ("#67e8f9", "#0e7490",
                   f'<circle cx="512" cy="512" r="320" {LINE}/>'
                   f'<path d="M512 192 L628 392 M789 352 L673 552 M789 672 L558 672 M512 832 L396 632 M235 672 L351 472 M235 352 L466 352" {LINE}/>'),
    # PdfCraft: dokumen
    "pdfcraft": ("#f87171", "#991b1b",
                 f'<path d="M270 160 H620 L780 320 V820 Q780 864 736 864 H270 Q226 864 226 820 V204 Q226 160 270 160 Z" {W}/>'
                 f'<path d="M620 160 V320 H780 Z" fill="#fecaca"/>'
                 f'<path d="M320 460 H690 M320 580 H690 M320 700 H540" stroke="#dc2626" stroke-width="48" stroke-linecap="round"/>'),
    # SoundCraft: fader mixer
    "soundcraft": ("#c084fc", "#86198f",
                   f'<path d="M300 200 V824 M512 200 V824 M724 200 V824" {LINE}/>'
                   f'<rect x="226" y="580" width="148" height="100" rx="30" {W}/>'
                   f'<rect x="438" y="320" width="148" height="100" rx="30" {W}/>'
                   f'<rect x="650" y="490" width="148" height="100" rx="30" {W}/>'),
    # Sistem
    "files": ("#7dd3fc", "#0369a1",
              f'<path d="M170 300 Q170 250 220 250 H420 L492 322 H804 Q854 322 854 372 V420 H170 Z" fill="#e0f2fe"/>'
              f'<rect x="170" y="390" width="684" height="390" rx="50" {W}/>'),
    "terminal": ("#4b5563", "#111827",
                 f'<path d="M230 340 L390 480 L230 620" {LINE}/><path d="M460 660 H700" {LINE}/>'),
    "settings": ("#d1d5db", "#4b5563",
                 f'<circle cx="512" cy="512" r="250" fill="none" stroke="#fff" stroke-width="110" stroke-dasharray="110 86.3"/>'
                 f'<circle cx="512" cy="512" r="205" {W}/><circle cx="512" cy="512" r="90" fill="#6b7280"/>'),
    "trash": ("#f3f4f6", "#9ca3af",
              '<path d="M300 340 H724 L686 830 Q682 866 646 866 H378 Q342 866 338 830 Z" fill="#fff"/>'
              '<rect x="256" y="250" width="512" height="70" rx="35" fill="#fff"/>'
              '<rect x="420" y="170" width="184" height="60" rx="24" fill="#fff"/>'
              '<path d="M420 420 L434 770 M512 420 V770 M604 420 L590 770" stroke="#9ca3af" stroke-width="32" stroke-linecap="round"/>'),
}


def svg(top, bottom, art):
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" width="1024" height="1024">'
        f'<linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bottom}"/></linearGradient>'
        # margin 80 dan sudut 200: bentuk ikon ala dock
        '<rect x="80" y="92" width="864" height="864" rx="200" fill="#000" opacity=".22"/>'
        '<rect x="80" y="76" width="864" height="864" rx="200" fill="url(#g)"/>'
        '<rect x="84" y="80" width="856" height="856" rx="196" fill="none" stroke="#fff" stroke-opacity=".25" stroke-width="8"/>'
        f'<g transform="translate(92.2 88.2) scale(.82)">{art}</g></svg>'
    )


OUT.mkdir(parents=True, exist_ok=True)
for name, spec in ICONS.items():
    (OUT / f"{name}.svg").write_text(svg(*spec), encoding="utf-8")
print(len(ICONS), "ikon di", OUT)
