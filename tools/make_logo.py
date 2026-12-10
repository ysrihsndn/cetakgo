"""Pembuat logo CetakGo.

Menghasilkan SVG (teks sudah diubah menjadi path, jadi tampil sama di semua
perangkat) dan PNG ke folder assets/.

Jalankan ulang bila ingin mengubah warna/ukuran:
    pip install fonttools cairosvg
    python tools/make_logo.py
"""
from pathlib import Path

import cairosvg
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"
OUT.mkdir(exist_ok=True)

FONT_CANDIDATES = [
    ROOT / "tools" / "Poppins-Bold.ttf",
    Path("/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"),
]

# Palet: tinta cetak (CMYK) + navy
NAVY = "#0E2A47"
NAVY_DARK_BG = "#18406B"
CYAN = "#00AEEF"
MAGENTA = "#E6007E"
YELLOW = "#FFD400"
BLACK_INK = "#1B1B1B"
LINE = "#C9D6E2"


def load_font() -> TTFont:
    for p in FONT_CANDIDATES:
        if p.exists():
            return TTFont(str(p))
    raise SystemExit("Font Poppins-Bold.ttf tidak ditemukan. Taruh di tools/.")


def text_path(font, text, size, x, baseline, tracking=0.0):
    """Ubah teks menjadi path SVG. Mengembalikan (d, x_akhir)."""
    glyphs = font.getGlyphSet()
    cmap = font.getBestCmap()
    scale = size / font["head"].unitsPerEm
    cursor = x
    parts = []
    for ch in text:
        name = cmap[ord(ch)]
        pen = SVGPathPen(glyphs)
        glyphs[name].draw(TransformPen(pen, (scale, 0, 0, -scale, cursor, baseline)))
        parts.append(pen.getCommands())
        cursor += glyphs[name].width * scale + tracking
    return " ".join(parts), cursor


def icon_group(bg=NAVY):
    """Ikon 512x512: lembar kertas + bar warna CMYK + lencana 'go'."""
    return f"""
  <rect width="512" height="512" rx="116" fill="{bg}"/>
  <path d="M152 88H316L388 160V404a20 20 0 0 1-20 20H152a20 20 0 0 1-20-20V108a20 20 0 0 1 20-20Z" fill="#FFFFFF"/>
  <path d="M316 88L388 160H336a20 20 0 0 1-20-20Z" fill="{CYAN}"/>
  <rect x="170" y="196" width="130" height="16" rx="8" fill="{LINE}"/>
  <rect x="170" y="232" width="176" height="16" rx="8" fill="{LINE}"/>
  <rect x="170" y="268" width="104" height="16" rx="8" fill="{LINE}"/>
  <rect x="160" y="336" width="30" height="30" rx="6" fill="{CYAN}"/>
  <rect x="196" y="336" width="30" height="30" rx="6" fill="{MAGENTA}"/>
  <rect x="232" y="336" width="30" height="30" rx="6" fill="{YELLOW}"/>
  <rect x="268" y="336" width="30" height="30" rx="6" fill="{BLACK_INK}"/>
  <circle cx="382" cy="394" r="72" fill="{MAGENTA}" stroke="{bg}" stroke-width="16"/>
  <path d="M352 394H408M386 368L412 394L386 420" fill="none" stroke="#FFFFFF" stroke-width="19" stroke-linecap="round" stroke-linejoin="round"/>
"""


def write(name, svg):
    path = OUT / name
    path.write_text(svg, encoding="utf-8")
    return path


def main():
    font = load_font()

    # ---- ikon ----
    icon_svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" '
        'role="img" aria-label="CetakGo">'
        f"{icon_group()}</svg>"
    )
    write("cetakgo-icon.svg", icon_svg)

    # ---- logo horizontal ----
    size, base, gap = 292, 352, 64
    x0 = 512 + gap
    d1, x1 = text_path(font, "Cetak", size, x0, base, tracking=-4)
    d2, x2 = text_path(font, "Go", size, x1 + 8, base, tracking=-4)
    width = int(x2 + 24)

    def lockup(word_color, bg):
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} 512" '
            'role="img" aria-label="CetakGo">'
            f"{icon_group(bg)}"
            f'<path d="{d1}" fill="{word_color}"/>'
            f'<path d="{d2}" fill="{MAGENTA}"/>'
            "</svg>"
        )

    write("cetakgo-logo.svg", lockup(NAVY, NAVY))
    write("cetakgo-logo-dark.svg", lockup("#FFFFFF", NAVY_DARK_BG))

    # ---- PNG ----
    def png(svg_name, out_name, **kw):
        cairosvg.svg2png(url=str(OUT / svg_name), write_to=str(OUT / out_name), **kw)

    png("cetakgo-icon.svg", "cetakgo-icon-512.png", output_width=512, output_height=512)
    png("cetakgo-icon.svg", "cetakgo-favicon-64.png", output_width=64, output_height=64)
    png("cetakgo-logo.svg", "cetakgo-logo.png", output_width=1200)
    png("cetakgo-logo-dark.svg", "cetakgo-logo-dark.png", output_width=1200)
    print("Selesai ->", OUT)


if __name__ == "__main__":
    main()
