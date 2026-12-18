"""Render real Printer Service / POS PDF printouts to images for the manual.

Crops each page to its printed content, blurs staff names, and frames it
on a light 'paper with shadow' background.
"""
from pathlib import Path
import fitz
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "printouts"
OUT = ROOT / "images"
DPI = 160
K = DPI / 72

JOBS = {
    "ps_po": [],
    "ps_vpt": ["REMANDO, TESSY C."],
    "ps_jv": ["REMANDO, TESSY C."],
    "pos_receipt": ["Clerk : JORDAN"],
    "pos_xreading": ["LABRADOR, JORDAN A."],
}


def render(name, hide):
    d = fitz.open(SRC / f"{name}.pdf")
    p = d[0]
    blocks = [b[:4] for b in p.get_text("blocks")]
    draws = [dr["rect"] for dr in p.get_drawings()]
    rects = [fitz.Rect(b) for b in blocks] + draws
    x0 = max(0, min(r.x0 for r in rects) - 14)
    y0 = max(0, min(r.y0 for r in rects) - 14)
    x1 = min(p.rect.width, max(r.x1 for r in rects) + 14)
    y1 = min(p.rect.height, max(r.y1 for r in rects) + 14)
    clip = fitz.Rect(x0, y0, x1, y1)
    pix = p.get_pixmap(dpi=DPI, clip=clip)
    img = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
    import re
    tin = [fitz.Rect(w[:4]) for w in p.get_text("words") if re.search(r"\d{3}-\d{3}-\d{3}", w[4])]
    for r in [r for text in hide for r in p.search_for(text)] + tin:
        if True:
            bx = [round((r.x0 - x0) * K) - 4, round((r.y0 - y0) * K) - 3,
                  round((r.x1 - x0) * K) + 4, round((r.y1 - y0) * K) + 3]
            reg = img.crop(bx)
            reg = reg.resize((max(1, reg.width // 7), max(1, reg.height // 7))).resize(reg.size)
            img.paste(reg.filter(ImageFilter.GaussianBlur(3)), bx[:2])
    pad = 28
    W, H = img.width + pad * 2, img.height + pad * 2
    bg = Image.new("RGB", (W, H), (241, 245, 249))
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rectangle([pad + 3, pad + 6, pad + img.width + 3, pad + img.height + 6], fill=(0, 0, 0, 70))
    sh = sh.filter(ImageFilter.GaussianBlur(7))
    bg.paste(sh, (0, 0), sh)
    bg.paste(img, (pad, pad))
    ImageDraw.Draw(bg).rectangle([pad, pad, pad + img.width - 1, pad + img.height - 1], outline=(203, 213, 225))
    bg.save(OUT / f"real_{name}.png", optimize=True)
    print("saved real_" + name, bg.size)


if __name__ == "__main__":
    for n, hide in JOBS.items():
        render(n, hide + ["BUPHARCO", "OTC"])
