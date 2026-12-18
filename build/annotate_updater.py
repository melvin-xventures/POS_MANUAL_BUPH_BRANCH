"""Annotate the Xventures Program Updater captures (raw3/u2_*.png, already upscaled 2x).

Coordinates are in the 2x pixel space. Version numbers (v4.48.226) are blurred via
the OCR boxes in ocr_226.json so the manual consistently shows v4.48.
"""
import json
from pathlib import Path
from annotate2 import render
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
R = ROOT / "raw3"
OCR = json.loads((Path(__file__).parent / "ocr_226.json").read_text(encoding="utf-8-sig"))


def job(name, out, boxes, dim=True, maxw=820):
    src = R / f"u2_{name}.png"
    w, h = Image.open(src).size
    blur = [tuple(b) for b in OCR.get(src.name, []) if isinstance(b, list) and len(b) == 4]
    render(src, out, 0, (0, 0, w, h), boxes=boxes, blur=blur, dim=dim, maxw=maxw)
    print("saved", out)


if __name__ == "__main__":
    # 1. First start: nothing installed yet
    job("u01_main", "u01_updater_main", [
        ((20, 84, 756, 196), 1, "l"), ((20, 212, 756, 324), 2, "l"), ((20, 340, 756, 452), 3, "l"),
        ((600, 120, 740, 164), 4, "t"), ((464, 478, 744, 516), 5, "l"), ((10, 478, 110, 516), 6, "r")])
    # 2. Install in progress (POS download at 82%)
    job("u_pos_02", "u02_updater_progress", [
        ((40, 140, 540, 236), 1, "t"), ((640, 150, 730, 186), 2, "t"), ((36, 250, 742, 292), 3, "l"),
        ((44, 300, 742, 338), 4, "l"), ((44, 344, 742, 380), 5, "b"), ((14, 484, 330, 520), 6, "r")])
    # 3. Finished: Printer Service shows Done, POS now offers Update
    job("u_prn_04", "u03_updater_done", [
        ((20, 84, 756, 196), 1, "l"), ((20, 212, 756, 324), 2, "l"), ((596, 240, 744, 294), 3, "t")])
    # 4. Crystal Reports already installed -> repair prompt
    job("u_cr_dialog", "u04_crystal_repair", [
        ((48, 94, 658, 214), 1, "t"), ((326, 250, 424, 284), 2, "b"), ((494, 250, 650, 284), 3, "b")],
        dim=False, maxw=700)
    # Progress strip: Download -> Launch -> Ready (no markers, just the sequence)
    ims = []
    for n in ("u_pos_01", "u_pos_03", "u_pos_04"):
        src = R / f"u2_{n}.png"
        tmp = f"_strip_{n}"
        w, h = Image.open(src).size
        blur = [tuple(b) for b in OCR.get(src.name, []) if isinstance(b, list) and len(b) == 4]
        render(src, tmp, 0, (0, 0, w, h), boxes=(), blur=blur, dim=False, maxw=w)
        ims.append(Image.open(ROOT / "images" / f"{tmp}.png"))
    gap = 28
    H = max(i.height for i in ims)
    W = sum(i.width for i in ims) + gap * (len(ims) - 1)
    strip = Image.new("RGB", (W, H), (255, 255, 255))
    x = 0
    for i in ims:
        strip.paste(i, (x, 0)); x += i.width + gap
    strip.save(ROOT / "images" / "u05_updater_stages.png", optimize=True)
    for n in ("u_pos_01", "u_pos_03", "u_pos_04"):
        (ROOT / "images" / f"_strip_{n}.png").unlink()
    print("saved u05_updater_stages", strip.size)
