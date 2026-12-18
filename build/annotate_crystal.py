"""Crystal Reports first-time install images for section 1.2 (from raw3/u_cr*.png)."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from annotate2 import render

ROOT = Path(__file__).resolve().parent.parent
R, OUT = ROOT / "raw3", ROOT / "images"
BLUE = (37, 99, 235)


def up(name, box=None, k=2):
    im = Image.open(R / f"{name}.png").convert("RGB")
    if box:
        im = im.crop(box)
    return im.resize((im.width * k, im.height * k), Image.LANCZOS)


def font(sz, bold=True):
    for f in (("segoeuib.ttf" if bold else "segoeui.ttf"), "arial.ttf"):
        try:
            return ImageFont.truetype(f, sz)
        except OSError:
            pass
    return ImageFont.load_default()


def badge(d, x, y, n, r=20):
    d.ellipse([x - r - 3, y - r - 3, x + r + 3, y + r + 3], fill="white")
    d.ellipse([x - r, y - r, x + r, y + r], fill=BLUE)
    f = font(int(r * 1.15))
    t = str(n)
    d.text((x - d.textlength(t, font=f) / 2, y - r * 0.72), t, font=f, fill="white")


def framed(im, pad=14):
    """Card with soft shadow."""
    W, H = im.width + pad * 2, im.height + pad * 2
    bg = Image.new("RGB", (W, H), (255, 255, 255))
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rectangle([pad + 2, pad + 4, pad + im.width + 2, pad + im.height + 4], fill=(0, 0, 0, 60))
    sh = sh.filter(ImageFilter.GaussianBlur(5))
    bg.paste(sh, (0, 0), sh)
    bg.paste(im, (pad, pad))
    ImageDraw.Draw(bg).rectangle([pad, pad, pad + im.width - 1, pad + im.height - 1], outline=(203, 213, 225))
    return bg


if __name__ == "__main__":
    # 1. Crystal Reports missing: button reads "Install Crystal Reports"
    src = R / "u2_cr_missing.png"
    up("u_cr_missing").save(src)
    render(src, "u06_crystal_missing", 0, (0, 0, 776, 530),
           boxes=[((492, 478, 756, 520), 1, "t"), ((10, 478, 110, 520), 2, "t")], blur=[(314, 150, 418, 182)], maxw=820)
    print("saved u06_crystal_missing")

    # 2. Status bar while downloading / installing
    strips = [up(n, (0, 236, 389, 265)) for n in ("u_crd_02", "u_crd_06", "u_crd_10")]
    W = max(s.width for s in strips)
    img = Image.new("RGB", (W + 60, sum(s.height for s in strips) + 16 * 4), "white")
    d = ImageDraw.Draw(img)
    y = 16
    for i, s in enumerate(strips, 1):
        img.paste(s, (60, y))
        ImageDraw.Draw(img).rectangle([60, y, 60 + s.width - 1, y + s.height - 1], outline=(203, 213, 225))
        badge(d, 28, y + s.height // 2, i, 16)
        y += s.height + 16
    img.save(OUT / "u07_crystal_download.png", optimize=True)
    print("saved u07_crystal_download", img.size)

    # 3. Installer pages (Windows installer, run by the updater)
    pages = ["u_cr_msi2", "u_cr_msi4", "u_cr_msi8", "u_cr_msi10", "u_cr_msi19", "u_cr_msi20"]
    ims = [framed(Image.open(R / f"{p}.png").convert("RGB")) for p in pages]
    cw, ch = max(i.width for i in ims), max(i.height for i in ims)
    cols, gap, M = 3, 26, 26
    rows = (len(ims) + cols - 1) // cols
    grid = Image.new("RGB", (M + cols * cw + (cols - 1) * gap, M + rows * ch + (rows - 1) * gap), "white")
    d = ImageDraw.Draw(grid)
    for k, im in enumerate(ims):
        x, y = M + (k % cols) * (cw + gap), M + (k // cols) * (ch + gap)
        grid.paste(im, (x, y))
        badge(d, x - 4, y - 4, k + 1, 18)
    grid.save(OUT / "u08_crystal_wizard.png", optimize=True)
    print("saved u08_crystal_wizard", grid.size)

    # 4. Back in the updater: installed message, button now shows the version
    end = Image.open(R / "u_cr_end.png").convert("RGB")
    bb = end.convert("L").point(lambda v: 255 if v < 236 else 0).getbbox()
    end = end.crop((0, 0, end.width, min(end.height, bb[3] + 2)))
    src = R / "u2_cr_end.png"
    import numpy as np
    a = np.array(end.resize((end.width * 2, end.height * 2), Image.LANCZOS)).astype(int)
    a[a.sum(axis=2) < 40] = [241, 245, 249]      # window-shadow areas PrintWindow returns as black
    Image.fromarray(a.astype("uint8")).save(src)
    render(src, "u09_crystal_done", 0, (0, 0, 784, 846),
           boxes=[((466, 484, 744, 522), 1, "t"), ((150, 612, 720, 712), 2, "t"), ((588, 764, 738, 808), 3, "l")],
           blur=[(326, 150, 418, 182)], maxw=820)
    print("saved u09_crystal_done")
