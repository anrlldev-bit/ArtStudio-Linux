"""Buat logo, wallpaper, boot watermark, dan file uji ArtStudio Linux.

Pemakaian:
  python tools/make_branding.py                          # wallpaper placeholder
  python tools/make_branding.py foto.jpg                 # satu foto bersama
  python tools/make_branding.py a.jpg b.jpg c.jpg        # satu foto per anggota
  python tools/make_branding.py foto.jpg --names "A, B, C"
"""
import argparse
import math
import struct
import wave
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
LOGO_DIR = ROOT / "branding" / "logo"
WALL_DIR = ROOT / "branding" / "wallpaper"
SAMPLE_DIR = ROOT / "remaster" / "samples"

CHARCOAL = (22, 21, 28)
OFFWHITE = (240, 238, 232)
VIOLET = (139, 92, 246)
CYAN = (34, 211, 238)

SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">
  <linearGradient id="t" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f472b6"/><stop offset="1" stop-color="#7c3aed"/></linearGradient>
  <rect width="512" height="512" rx="116" fill="#fff"/>
  <path d="M256 62C256 62 108 230 108 320C108 402 174 456 256 456C338 456 404 402 404 320C404 230 256 62 256 62Z" fill="url(#t)"/>
  <path d="M256 208L336 388H296L256 296L216 388H176Z" fill="#fff"/>
</svg>
"""


def font(size, bold=False):
    for name in (("segoeuib.ttf", "DejaVuSans-Bold.ttf") if bold else ("segoeui.ttf", "DejaVuSans.ttf")):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default(size)


def logo(size):
    """Sama dengan SVG di atas, digambar 4x lalu diperkecil agar halus."""
    n = size * 4
    k = n / 512

    def bez(p0, p1, p2, p3):
        return [tuple(k * ((1 - t) ** 3 * a + 3 * (1 - t) ** 2 * t * b + 3 * (1 - t) * t * t * c + t ** 3 * d)
                      for a, b, c, d in zip(p0, p1, p2, p3)) for t in (i / 60 for i in range(61))]

    drop = (bez((256, 62), (256, 62), (108, 230), (108, 320)) + bez((108, 320), (108, 402), (174, 456), (256, 456))
            + bez((256, 456), (338, 456), (404, 402), (404, 320)) + bez((404, 320), (404, 230), (256, 62), (256, 62)))
    # gradien diagonal dari kiri atas ke kanan bawah kotak tetes
    ramp = Image.new("L", (2, 2))
    ramp.putdata([0, 128, 128, 255])
    box = (int(108 * k), int(62 * k), int(404 * k), int(456 * k))
    bw, bh = box[2] - box[0], box[3] - box[1]
    t = ramp.resize((bw * 2, bh * 2), Image.BILINEAR).crop((bw // 2, bh // 2, bw // 2 + bw, bh // 2 + bh))
    grad = Image.new("RGB", (n, n), (124, 58, 237))
    grad.paste(Image.composite(Image.new("RGB", (bw, bh), (124, 58, 237)), Image.new("RGB", (bw, bh), (244, 114, 182)), t), box[:2])
    mask = Image.new("L", (n, n), 0)
    ImageDraw.Draw(mask).polygon(drop, fill=255)
    im = Image.new("RGBA", (n, n), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, n - 1, n - 1], radius=116 * k, fill="white")
    im.paste(grad, (0, 0), mask)
    d.polygon([(x * k, y * k) for x, y in [(256, 208), (336, 388), (296, 388), (256, 296), (216, 388), (176, 388)]], fill="white")
    return im.resize((size, size), Image.LANCZOS)


def wallpaper(photos, names):
    w, h = 1920, 1080
    im = Image.new("RGB", (w, h), CHARCOAL)
    d = ImageDraw.Draw(im)

    # Latar bergelombang gaya desktop modern.
    d.rectangle([0, 0, w, h], fill=(37, 99, 235))
    for base, amp, phase, color in ((260, 130, 0.4, (109, 40, 217)), (580, 120, 2.2, (190, 24, 93)), (900, 90, 4.1, (249, 115, 22))):
        pts = [(x, base + amp * math.sin(x / 300 + phase)) for x in range(0, w + 20, 20)]
        d.polygon(pts + [(w, h), (0, h)], fill=color)

    # Area foto menyisakan ruang panel atas, dock kiri, dan judul bawah.
    left, top, right, bottom = 140, 70, 1860, 850
    if not photos:
        d.rounded_rectangle([left, top, right, bottom], radius=24, fill=CHARCOAL)
        d.text((w / 2, (top + bottom) / 2), "TEMPAT FOTO SELURUH ANGGOTA KELOMPOK", font=font(48, True), fill=OFFWHITE, anchor="mm")
    else:
        cols = len(photos) if len(photos) <= 4 else math.ceil(len(photos) / 2)
        rows = math.ceil(len(photos) / cols)
        gap = 16
        cw = (right - left - gap * (cols - 1)) // cols
        ch = (bottom - top - gap * (rows - 1)) // rows
        for i, path in enumerate(photos):
            src = ImageOps.exif_transpose(Image.open(path)).convert("RGB")
            # Foto bersama tidak dipotong (contain); foto per orang dipotong ke sel (fit).
            tile = ImageOps.contain(src, (cw, ch), Image.LANCZOS) if len(photos) == 1 else ImageOps.fit(src, (cw, ch), Image.LANCZOS, centering=(0.5, 0.35))
            x = left + (i % cols) * (cw + gap) + (cw - tile.width) // 2
            y = top + (i // cols) * (ch + gap) + (ch - tile.height) // 2
            im.paste(tile, (x, y))

    mark = logo(120)
    im.paste(mark, (140, 890), mark)
    d.text((290, 885), "ArtStudio Linux", font=font(64, True), fill=OFFWHITE)
    d.text((293, 970), "Create Without Limits.", font=font(32), fill=OFFWHITE)
    if names:
        d.text((right, 975), names, font=font(28), fill=OFFWHITE, anchor="ra")
    return im


def samples():
    SAMPLE_DIR.mkdir(parents=True, exist_ok=True)
    img = Image.new("RGB", (1280, 720), CHARCOAL)
    d = ImageDraw.Draw(img)
    for i, color in enumerate((VIOLET, CYAN, OFFWHITE)):
        d.ellipse([200 + i * 300, 210, 500 + i * 300, 510], fill=color)
    img.save(SAMPLE_DIR / "contoh-gambar.png")
    img.save(SAMPLE_DIR / "contoh-dokumen.pdf")
    (SAMPLE_DIR / "contoh-vektor.svg").write_text(SVG, encoding="utf-8")
    with wave.open(str(SAMPLE_DIR / "contoh-audio.wav"), "wb") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(44100)
        f.writeframes(b"".join(struct.pack("<h", int(8000 * math.sin(2 * math.pi * 440 * n / 44100))) for n in range(44100 * 3)))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("photos", nargs="*", type=Path)
    ap.add_argument("--names", default="")
    args = ap.parse_args()
    Image.init()  # simpan PDF butuh plugin JPEG sudah terdaftar

    LOGO_DIR.mkdir(parents=True, exist_ok=True)
    WALL_DIR.mkdir(parents=True, exist_ok=True)
    (LOGO_DIR / "artstudio-logo.svg").write_text(SVG, encoding="utf-8")
    logo(512).save(LOGO_DIR / "artstudio-logo.png")
    logo(96).save(LOGO_DIR / "artstudio-watermark.png")
    wallpaper(args.photos, args.names).save(WALL_DIR / "artstudio-wallpaper.png")
    samples()
    print("Selesai:", WALL_DIR / "artstudio-wallpaper.png", "(placeholder)" if not args.photos else "")


if __name__ == "__main__":
    main()
