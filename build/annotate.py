"""Annotate raw POS screenshots with highlight boxes, numbered badges and arrows.

Coordinates below are in the 1456x819 "screen frame" used while exploring
the app; they are scaled to the 2560x1440 captures automatically.
"""
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "raw"
OUT = ROOT / "images"
OUT.mkdir(exist_ok=True)

K = 2560 / 1456  # screen-frame -> capture pixels
RED = (220, 38, 38)
YEL = (255, 214, 0)
BLUE = (29, 78, 216)
FONT = "C:/Windows/Fonts/segoeuib.ttf"


def font(sz):
    try:
        return ImageFont.truetype(FONT, sz)
    except OSError:
        return ImageFont.load_default()


def s(v):
    return [round(x * K) for x in v]


BADGE_R = 22
SMALL = {"02_sales_menu": 13}


def badge(d, x, y, n, r=None):
    r = r or BADGE_R
    d.ellipse([x - r, y - r, x + r, y + r], fill=RED, outline="white", width=max(2, r // 6))
    f = font(round(r * 1.25) if n < 10 else round(r * 1.1))
    t = str(n)
    w = d.textlength(t, font=f)
    d.text((x - w / 2, y - r * 0.82), t, fill="white", font=f)


CLAMP = [0, 0, 99999, 99999]


def box(img, d, rect, n=None, hl=True, pos="tl"):
    x0, y0, x1, y1 = s(rect)
    pad = 4
    x0, y0, x1, y1 = x0 - pad, y0 - pad, x1 + pad, y1 + pad
    if (x1 - x0) * (y1 - y0) > 120000:  # big regions: outline only
        hl = False
    if hl:
        ov = Image.new("RGBA", img.size, (0, 0, 0, 0))
        ImageDraw.Draw(ov).rectangle([x0, y0, x1, y1], fill=YEL + (60,))
        img.alpha_composite(ov)
    d.rounded_rectangle([x0, y0, x1, y1], radius=8, outline=RED, width=5)
    if n is not None:
        bx, by = {"tl": (x0, y0), "tr": (x1, y0), "bl": (x0, y1), "br": (x1, y1),
                  "l": (x0 - 26, (y0 + y1) / 2), "r": (x1 + 26, (y0 + y1) / 2)}[pos]
        cx0, cy0, cx1, cy1 = CLAMP
        bx = min(max(bx, cx0 + 26), cx1 - 26)
        by = min(max(by, cy0 + 26), cy1 - 26)
        badge(d, bx, by, n)


def arrow(d, p0, p1, text=None, color=BLUE):
    x0, y0 = s(p0)
    x1, y1 = s(p1)
    d.line([x0, y0, x1, y1], fill=color, width=8)
    ang = math.atan2(y1 - y0, x1 - x0)
    L = 34
    pts = [(x1, y1),
           (x1 - L * math.cos(ang - 0.45), y1 - L * math.sin(ang - 0.45)),
           (x1 - L * math.cos(ang + 0.45), y1 - L * math.sin(ang + 0.45))]
    d.polygon(pts, fill=color)
    if text:
        f = font(30)
        w = d.textlength(text, font=f)
        tx = x0 - w / 2
        ty = y0 - 48 if y0 <= y1 else y0 + 10
        d.rounded_rectangle([tx - 14, ty - 6, tx + w + 14, ty + 44], radius=10, fill=color)
        d.text((tx, ty), text, fill="white", font=f)


BLUR = {"10_sales_history": [[1034, 300, 1086, 575]]}


def render(name, crop, boxes=(), arrows=(), out=None, maxw=1700):
    from PIL import ImageFilter
    global CLAMP, BADGE_R
    CLAMP = s(crop)
    BADGE_R = SMALL.get(name, 22)
    img = Image.open(RAW / f"{name}.png").convert("RGBA")
    for r in BLUR.get(name, []):
        rr = s(r)
        img.paste(img.crop(rr).filter(ImageFilter.GaussianBlur(9)), rr[:2])
    d = ImageDraw.Draw(img)
    for b in boxes:
        rect, n = b[0], b[1]
        pos = b[2] if len(b) > 2 else "tl"
        box(img, d, rect, n, pos=pos)
        d = ImageDraw.Draw(img)
    for a in arrows:
        arrow(d, *a)
    im = img.crop(s(crop)).convert("RGB")
    if im.width > maxw:
        im = im.resize((maxw, round(im.height * maxw / im.width)), Image.LANCZOS)
    im.save(OUT / f"{out or name}.png", optimize=True)


TR = [340, 228, 1115, 632]          # transaction screen crop
HIST = [360, 243, 1095, 612]

JOBS = [
    ("01_main_screen", [0, 0, 560, 42], [([0, 2, 292, 20], 1, "r")], [], "01a_title"),
    ("01_main_screen", [1000, 0, 1456, 120], [
        ([1285, 4, 1435, 21], 2, "l"),
        ([1308, 23, 1343, 36], 3, "tl"), ([1347, 23, 1452, 36], 4, "br")], [
        ((1150, 68), (1318, 41), "Start here: Sales menu")]),
    ("01_main_screen", [0, 700, 400, 819], [([1, 801, 91, 817], 5, "tr")], [], "01b_minimized"),
    ("02_sales_menu", [1050, 0, 1456, 175], [
        ([1308, 23, 1343, 36], None)] + [
        ([1309, 38 + i * 13.65, 1438, 48 + i * 13.65], i + 1, "l") for i in range(9)], []),
    ("03_system_menu", [1150, 0, 1456, 95], [
        ([1350, 36, 1452, 49], 1, "l"), ([1350, 51, 1452, 63], 2, "l")], []),
    ("10_sales_history", HIST, [
        ([369, 266, 425, 279], 1), ([473, 271, 527, 284], 2), ([531, 271, 591, 284], 3),
        ([595, 271, 744, 284], 4), ([748, 271, 910, 284], 5), ([918, 271, 970, 284], 6, "tr"),
        ([974, 271, 1022, 284], 7, "tr"), ([370, 304, 1086, 316], 8, "l"),
        ([370, 589, 1086, 603], 9, "bl")],
        [((700, 420), (600, 318), "Double-click a row to view items")]),
    ("11_history_details", [372, 148, 648, 408], [
        ([380, 166, 637, 194], 1), ([380, 357, 480, 394], 2, "bl"),
        ([516, 386, 560, 397], 3, "bl"), ([566, 386, 637, 397], 4, "br")], []),
    ("12_readings_menu", [360, 243, 800, 340], [
        ([372, 278, 457, 291], 1, "r"), ([372, 291, 457, 303], 2, "r"),
        ([372, 303, 457, 316], 3, "r")], []),
    ("20_transaction_empty", TR, [
        ([352, 241, 420, 257], 1), ([350, 258, 590, 275], 2, "l"), ([493, 246, 550, 258], 3, "tr"),
        ([350, 277, 590, 294], 4, "l"), ([598, 257, 698, 273], 5, "tr"), ([598, 279, 640, 291], 6, "r"),
        ([350, 297, 705, 538], 7, "l"), ([356, 543, 490, 582], 8, "l"), ([510, 545, 670, 580], 9, "tr"),
        ([355, 598, 470, 620], 10, "l"), ([719, 237, 1104, 527], 11, "tr"), ([720, 544, 822, 616], 12, "bl"),
        ([905, 530, 1102, 603], 13, "br")], []),
    ("21_item_search", TR, [
        ([372, 278, 588, 293], 1, "l"), ([618, 258, 697, 272], 2, "tr"),
        ([350, 361, 705, 373], 3, "l"), ([632, 296, 660, 538], 4, "tr")],
        [((520, 470), (520, 376), "Highlight item, press Enter")]),
    ("22_item_added", TR, [
        ([352, 241, 420, 257], 1), ([722, 263, 1085, 276], 2, "l"),
        ([720, 529, 780, 540], 3, "bl"), ([1035, 576, 1100, 600], 4, "br"),
        ([618, 258, 697, 272], 5, "tr"), ([372, 278, 588, 293], 6, "l")], []),
    ("23_payment_options", [270, 60, 760, 240], [
        ([290, 75, 495, 145], None), ([297, 100, 362, 112], 1, "l"), ([428, 129, 490, 141], 2, "br")], []),
    ("24_discount", [600, 330, 1110, 615], [
        ([666, 362, 722, 374], 1, "l"), ([668, 380, 790, 398], 2, "l"), ([745, 403, 789, 419], 3, "r"),
        ([736, 424, 791, 434], 4, "br"), ([905, 550, 1100, 566], 5, "br")], []),
    ("25_add_charge", [700, 230, 1112, 620], [
        ([878, 327, 1064, 341], 1, "l"), ([883, 355, 934, 376], 2, "l"),
        ([983, 355, 1064, 376], 3, "tr"), ([995, 386, 1065, 397], 4, "br")], []),
    ("26_unposted_warning", [620, 360, 880, 490], [([661, 384, 829, 468], None)],
        []),
    ("27_cancel_confirm", [620, 360, 880, 490], [([739, 451, 781, 463], 1, "l")],
        [((700, 485), (752, 466), "Yes = discard order")]),
    ("28_unposted_list", [488, 248, 968, 548], [
        ([578, 276, 660, 288], 1), ([670, 276, 798, 288], 2), ([806, 276, 853, 288], 3, "tr"),
        ([500, 294, 955, 506], 4, "l"), ([900, 510, 956, 521], 5, "br")], []),
    ("30_sales_returns", [398, 262, 1058, 592], [
        ([521, 294, 582, 307], 1), ([586, 294, 682, 307], 2), ([688, 294, 862, 307], 3),
        ([871, 294, 922, 308], 4, "tr"), ([409, 552, 490, 563], 5, "bl")], []),
    ("40_delivery_receipts", HIST, [
        ([503, 271, 562, 284], 1), ([567, 271, 663, 284], 2), ([669, 271, 849, 284], 3),
        ([859, 271, 910, 284], 4, "tr"), ([920, 271, 971, 284], 5, "tr")], []),
    ("41_new_dr", [408, 168, 1048, 625], [
        ([421, 197, 632, 221], 1), ([636, 197, 846, 221], 2), ([858, 196, 934, 221], 3, "tr"),
        ([944, 207, 996, 220], 4, "tr"), ([417, 228, 1040, 246], 5, "l"), ([420, 569, 670, 613], 6, "bl"),
        ([957, 570, 1028, 590], 7, "l"), ([957, 594, 1028, 614], 8, "l")], []),
    ("50_bodega_slip", HIST, [
        ([503, 271, 562, 284], 1), ([669, 271, 849, 284], 2), ([859, 271, 910, 284], 3, "tr"),
        ([920, 271, 971, 284], 4, "tr")], []),
    ("51_new_bs", [408, 168, 1048, 625], [
        ([421, 197, 632, 221], 1), ([636, 197, 846, 221], 2), ([858, 196, 934, 221], 3, "tr"),
        ([944, 207, 996, 220], 4, "tr"), ([957, 570, 1028, 590], 5, "l"), ([957, 594, 1028, 614], 6, "l")], []),
    ("60_senior_pwd", [462, 278, 992, 578], [
        ([580, 305, 662, 318], 1), ([672, 305, 800, 318], 2), ([808, 304, 856, 318], 3, "tr"),
        ([474, 539, 540, 550], 4, "bl"), ([718, 539, 765, 550], 5, "bl"), ([926, 539, 982, 550], 6, "br")], []),
    ("61_senior_new", [462, 278, 992, 578], [
        ([540, 499, 644, 521], 1, "l"), ([646, 499, 683, 521], 2, "tr"), ([691, 499, 795, 521], 3, "tr"),
        ([797, 497, 901, 520], 4, "tr"), ([540, 524, 668, 546], 5, "l"), ([671, 524, 901, 546], 6, "bl"),
        ([917, 507, 965, 520], 7, "r"), ([917, 531, 965, 545], 8, "r")], []),
    ("70_cashcount_unposted_warning", [620, 360, 870, 490], [([641, 384, 849, 468], None)], []),
    ("80_cashier_summary", [398, 262, 1058, 592], [
        ([516, 294, 574, 307], 1), ([580, 294, 676, 307], 2), ([682, 294, 858, 307], 3),
        ([866, 294, 917, 308], 4, "tr"), ([409, 551, 870, 563], 5, "bl")], []),
    ("90_admin_tools", [98, 136, 412, 386], [
        ([127, 178, 223, 197], 1, "r"), ([127, 203, 223, 221], 2, "r"),
        ([127, 227, 223, 246], 3, "r"), ([127, 251, 223, 270], 4, "r")], []),
]

if __name__ == "__main__":
    for job in JOBS:
        render(*job)
        print("ok", job[-1] if isinstance(job[-1], str) else job[0])
