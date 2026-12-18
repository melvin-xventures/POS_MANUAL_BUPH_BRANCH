"""Draw the cashier daily-workflow and single-sale flow diagrams."""
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent.parent / "images"
F = "C:/Windows/Fonts/segoeui.ttf"
FB = "C:/Windows/Fonts/segoeuib.ttf"
GREEN, DARK, BLUE, AMBER, RED = (34, 139, 34), (31, 41, 55), (29, 78, 216), (217, 119, 6), (185, 28, 28)
ARR = "\u2192"   # right arrow
UPDN = "\u2191 \u2193"


def f(sz, b=False):
    return ImageFont.truetype(FB if b else F, sz)


def node(d, cx, cy, title, sub, color, w=330, h=120):
    x0, y0 = cx - w // 2, cy - h // 2
    d.rounded_rectangle([x0 + 6, y0 + 8, x0 + w + 6, y0 + h + 8], 18, fill=(203, 213, 225))
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], 18, fill="white", outline=color, width=5)
    d.rounded_rectangle([x0, y0, x0 + w, y0 + 44], 18, fill=color)
    d.rectangle([x0, y0 + 26, x0 + w, y0 + 44], fill=color)
    t = f(26, True)
    d.text((cx - d.textlength(title, font=t) / 2, y0 + 6), title, fill="white", font=t)
    s = f(22)
    for i, line in enumerate(sub.split("\n")):
        d.text((cx - d.textlength(line, font=s) / 2, y0 + 52 + i * 28), line, fill=DARK, font=s)


def arrow(d, p0, p1, color=(75, 85, 99)):
    d.line([p0, p1], fill=color, width=6)
    a = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    L = 22
    d.polygon([p1, (p1[0] - L * math.cos(a - .5), p1[1] - L * math.sin(a - .5)),
               (p1[0] - L * math.cos(a + .5), p1[1] - L * math.sin(a + .5))], fill=color)


def daily():
    W, H = 1700, 700
    im = Image.new("RGB", (W, H), (248, 250, 252))
    d = ImageDraw.Draw(im)
    d.text((40, 24), "Cashier Daily Workflow", fill=DARK, font=f(40, True))
    d.text((40, 76), f"Start of shift  {ARR}  selling  {ARR}  end of shift", fill=(100, 116, 139), font=f(24))
    row1 = [("1  Log in", "Cashier user code\n& password", GREEN),
            ("2  Open Transaction", f"Sales {ARR} Transaction", GREEN),
            ("3  Ring up sales", "Scan / search items,\nqty, discount", BLUE),
            ("4  Post & tender", "Insert: cash / G-Cash /\ncard, print receipt", BLUE)]
    row2 = [("8  Log out", f"xVentures {ARR} Logout", GREEN),
            ("7  Readings", "X-Reading (shift)\nZ-Reading (day)", AMBER),
            ("6  Cash Count", "Count drawer by\ndenomination", AMBER),
            ("5  Clear unposted", "Ctrl+U: post or\ncancel all held sales", RED)]
    xs = [230, 630, 1030, 1430]
    for (t, s_, c), x in zip(row1, xs):
        node(d, x, 220, t, s_, c)
    for (t, s_, c), x in zip(row2, xs):
        node(d, x, 540, t, s_, c)
    for i in range(3):
        arrow(d, (xs[i] + 170, 220), (xs[i + 1] - 172, 220))
        arrow(d, (xs[i + 1] - 170, 540), (xs[i] + 172, 540))
    arrow(d, (1430, 286), (1430, 474))
    d.text((800, 330), "Repeat steps 3 - 4 for every customer", fill=BLUE, font=f(24, True))
    d.text((1450, 360), "end of shift", fill=(100, 116, 139), font=f(22))
    im.save(OUT / "00_daily_workflow.png")


def sale():
    W, H = 1700, 330
    im = Image.new("RGB", (W, H), (248, 250, 252))
    d = ImageDraw.Draw(im)
    d.text((40, 24), "One Sale - Keyboard Flow", fill=DARK, font=f(40, True))
    steps = [("F2", "Scan barcode or\ntype name (F5)", BLUE),
             (f"{UPDN}  Enter", "Pick the item\nfrom results", BLUE),
             ("qty  Enter", "Item added to\nPre-Ordered List", BLUE),
             ("F12 / F10", "Optional: discount\nor extra charge", AMBER),
             ("Insert", "Post order, enter\ncash, print", GREEN)]
    xs = [190, 520, 850, 1180, 1510]
    for (t, s_, c), x in zip(steps, xs):
        node(d, x, 200, t, s_, c, w=290, h=130)
    for i in range(4):
        arrow(d, (xs[i] + 147, 200), (xs[i + 1] - 149, 200))
    im.save(OUT / "00_sale_flow.png")


if __name__ == "__main__":
    daily()
    sale()
    print("ok")
