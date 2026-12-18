"""Sample printouts (Printer Service / Crystal Reports layouts) and flow diagrams.

All amounts, names and numbers are SAMPLE data for training only.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "images"
F = "C:/Windows/Fonts/"


def fnt(sz, w="r"):
    name = {"r": "calibri.ttf", "b": "calibrib.ttf", "m": "consola.ttf", "s": "segoeui.ttf",
            "sb": "segoeuib.ttf", "sl": "segoeuisl.ttf"}[w]
    return ImageFont.truetype(F + name, sz)


STORE = ["YOUR STORE NAME", "M. Roxas St., Poblacion, Valencia City, Bukidnon",
         "TIN# XXX-XXX-XXX-XXX NonVAT", "MIN 000000000000", "S/N : SAMPLE-0001"]
FOOT = ["XVENTURES SOFTWARE DEVELOPMENT & SERVICES", "POS Provider - Accreditation details", "print here"]


class Paper:
    """Simple top-to-bottom text layout on a narrow (thermal) or wide paper."""

    def __init__(self, width=560, margin=28):
        self.W, self.m = width, margin
        self.ops, self.y = [], margin

    def text(self, t, size=22, w="r", align="l", gap=4, color=(20, 20, 20)):
        self.ops.append(("t", t, size, w, align, self.y, color))
        self.y += size + gap

    def row(self, left, right, size=22, w="r", indent=0, gap=4, mid=None, midx=None):
        self.ops.append(("r", left, right, size, w, self.y, indent, mid, midx))
        self.y += size + gap

    def rule(self, style="-", gap=8):
        self.ops.append(("l", style, self.y + gap // 2))
        self.y += gap + 2

    def space(self, h=10):
        self.y += h

    def render(self, out, label="SAMPLE"):
        H = self.y + self.m
        pad = 26
        img = Image.new("RGB", (self.W + pad * 2, H + pad * 2), (241, 245, 249))
        sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).rectangle([pad + 3, pad + 6, pad + self.W + 3, pad + H + 6], fill=(0, 0, 0, 60))
        img.paste(sh.filter(ImageFilter.GaussianBlur(7)), (0, 0), sh.filter(ImageFilter.GaussianBlur(7)))
        d = ImageDraw.Draw(img)
        d.rectangle([pad, pad, pad + self.W, pad + H], fill="white")
        X0, X1 = pad + self.m, pad + self.W - self.m
        for op in self.ops:
            if op[0] == "t":
                _, t, sz, w, al, y, col = op
                f = fnt(sz, w)
                tw = d.textlength(t, font=f)
                x = {"l": X0, "c": (X0 + X1 - tw) / 2, "r": X1 - tw}[al]
                d.text((x, pad + y), t, font=f, fill=col)
            elif op[0] == "r":
                _, l, r, sz, w, y, ind, mid, midx = op
                f = fnt(sz, w)
                d.text((X0 + ind, pad + y), l, font=f, fill=(20, 20, 20))
                if mid is not None:
                    d.text((X0 + midx, pad + y), mid, font=f, fill=(20, 20, 20))
                d.text((X1 - d.textlength(r, font=f), pad + y), r, font=f, fill=(20, 20, 20))
            else:
                _, st, y = op
                if st == "=":
                    d.line([X0, pad + y - 2, X1, pad + y - 2], fill=(30, 30, 30), width=2)
                    d.line([X0, pad + y + 2, X1, pad + y + 2], fill=(30, 30, 30), width=2)
                elif st == "-":
                    for x in range(X0, X1, 12):
                        d.line([x, pad + y, x + 6, pad + y], fill=(120, 120, 120), width=1)
                else:
                    d.line([X0, pad + y, X1, pad + y], fill=(200, 200, 200), width=1)
        # SAMPLE watermark ribbon
        wm = Image.new("RGBA", img.size, (0, 0, 0, 0))
        wd = ImageDraw.Draw(wm)
        f = fnt(70, "b")
        tw = wd.textlength(label, font=f)
        wd.text(((img.width - tw) / 2, img.height / 2 - 40), label, font=f, fill=(220, 38, 38, 38))
        wm = wm.rotate(28, center=(img.width / 2, img.height / 2))
        img = Image.alpha_composite(img.convert("RGBA"), wm).convert("RGB")
        img.save(OUT / f"{out}.png", optimize=True)
        print("saved", out)


def header(p, title=None):
    p.text(STORE[0], 24, "b", "c")
    for s in STORE[1:]:
        p.text(s, 19, "r", "c", 2)
    if title:
        p.space(6)
        p.text(title, 22, "b", "c")


def receipt():
    p = Paper(560)
    header(p)
    p.space(10)
    p.text("SI #0468400", 28, "b")
    p.text("12/16/2026  02:45:12 PM", 20)
    p.text("Clerk : 1839  /  Cashier : TRAINEE, CASHIER", 20)
    p.rule("-")
    p.row("Qty  Item(s)", "Total", 21, "b")
    p.row("10", "55.00", 21, mid="BIOGESIC 500MG TAB (PIECE)", midx=50)
    p.text("@ 5.50", 19, "r", "l", 6, (90, 90, 90))
    p.ops[-1] = ("t", "          @ 5.50", 19, "r", "l", p.ops[-1][5], (90, 90, 90))
    p.row("5", "55.00", 21, mid="YAKULT (PIECE)", midx=50)
    p.ops.append(("t", "          @ 11.00", 19, "r", "l", p.y, (90, 90, 90)))
    p.y += 25
    p.rule("-")
    p.row("QC 15     SUB-TOTAL", "110.00", 23, "b")
    p.row("Discount 0%", "0.00", 22, indent=110)
    p.rule("thin")
    p.row("AMOUNT DUE", "110.00", 27, "b", indent=60)
    p.row("TENDERED", "200.00", 24, indent=80)
    p.row("CHANGE", "90.00", 30, "b", indent=80)
    p.space(8)
    for a, b in (("VATable", "0.00"), ("VAT-Exempt", "110.00"), ("VAT Zero-Rated", "0.00"), ("VAT Amount", "0.00")):
        p.row(a, b, 19, indent=150, gap=2)
    p.space(10)
    p.text("This Serves as your Sales Invoice", 21, "b", "c")
    p.space(6)
    for k in ("SOLD TO   WALK-IN", "ADDRESS   ____________________", "TIN       ____________________",
              "BUSINESS STYLE  ______________", "SIGNATURE ____________________"):
        p.text(k, 19, "r", "l", 6)
    p.space(6)
    p.text(FOOT[0], 17, "r", "c", 2)
    p.text("Accreditation / Permit details print here", 17, "r", "c", 2)
    p.render("pr_receipt_si")


def xreading():
    p = Paper(560)
    header(p, "END OF SHIFT REPORT ( X - READING )")
    p.space(6)
    p.text("Date : 12/16/2026  05:01 PM", 20, "b")
    p.text("TRAINEE, CASHIER", 20, "b")
    p.row("SI #", "0468201 - 0468400", 20, "b")
    p.row("Beginning Cash", "2,000.00", 20, "b")
    p.text("Sales", 20, "b")
    p.row("Cash", "18,442.33", 20, indent=24, mid=None)
    p.row("Credit", "7,393.08", 20, indent=24)
    p.row("Services", "0.00", 20, indent=24)
    p.row("Total Sales", "25,835.41", 20, "b")
    p.row("Cash Returns", "0.00", 20, "b")
    p.row("Credit Returns", "0.00", 20, "b")
    p.rule("thin")
    for a, b in (("Total Cash", "20,442.33"), ("Collections", "4,500.00"), ("Expenses", "0.00"),
                 ("Deposits / Cashout", "0.00"), ("Sales Manual OR", "0.00"), ("Other Income", "0.00"),
                 ("Cash on Hand", "24,942.33"), ("Actual Cash Count", "24,950.00"), ("Short / Over", "7.67")):
        p.row(a, b, 20, "b")
    p.space(10)
    p.text(FOOT[0], 17, "r", "c", 2)
    p.render("pr_xreading")


def zreading():
    p = Paper(560)
    header(p, "DAILY SALES REPORT ( Z - READING )")
    p.space(4)
    p.text("DATE : 12/16/2026", 20, "b")
    p.row("SI #", "0468001 - 0468400", 20, "b")
    p.row("Reset Counter", "0", 20, "b")
    for a, b in (("Beginning Cash", "4,000.00"),):
        p.row(a, b, 20, "b")
    p.text("Sales", 20, "b")
    for a, b in (("Cash", "36,884.66"), ("Credit", "14,786.16"), ("Services", "0.00")):
        p.row(a, b, 20, indent=24)
    for a, b in (("Total Sales", "51,670.82"), ("Cash Returns", "120.00"), ("Credit Returns", "0.00")):
        p.row(a, b, 20, "b")
    p.rule("thin")
    for a, b in (("Total Cash", "40,764.66"), ("Collections", "24,815.47"), ("Cash on Hand", "65,580.13"),
                 ("Actual Cash Count", "65,604.85"), ("Short / Over", "24.72")):
        p.row(a, b, 20, "b")
    p.rule("thin")
    for a, b in (("Grand Beg. Sales", "8,144,533.95"), ("Grand End. Sales", "8,196,204.77"),
                 ("Grand Sales of the Day", "51,670.82"), ("Gross Sales POS", "51,670.82"),
                 ("VATable Sales", "0.00"), ("VAT Amount", "0.00"), ("VAT Exempt Sales", "51,670.82"),
                 ("Regular Discounts", "0.00"), ("Special Discounts (SC/PWD)", "1,114.50"),
                 ("Returns", "120.00"), ("Void Transactions", "0.00"), ("Total Deductions", "1,234.50"),
                 ("Net Sales", "50,436.32")):
        p.row(a, b, 20, "b" if a in ("Grand Sales of the Day", "Net Sales", "Total Deductions") else "r")
    p.rule("=")
    p.row("TOTAL NET SALES", "50,436.32", 22, "b")
    p.space(6)
    p.text("Remarks: ________________________", 19)
    p.render("pr_zreading")


def cashcount():
    p = Paper(560)
    header(p, "CASH COUNT #0616")
    p.text("12/16/2026  05:01 PM", 21, "b")
    p.text("TRAINEE, CASHIER", 21, "b")
    p.space(4)
    for a, b in (("Cash Sales", "18,442.33"), ("Credit Sales", "7,393.08"), ("SI # Returns", "0.00"),
                 ("CI # Returns", "0.00"), ("Collections", "4,500.00")):
        p.row(a, b, 21)
        p.rule("thin", 4)
    p.row("Net Cash", "22,942.33", 22, "b")
    p.row("Cash Count", "22,950.00", 22, "b")
    p.row("Addon Cash", "0.00", 22, "b")
    p.rule("=")
    p.row("Short/Over", "7.67", 22)
    p.text("Memo", 19)
    p.space(10)
    p.text("DENOMINATIONS", 21, "b", color=(13, 128, 128))
    p.row("", "TOTAL", 20, "b", mid="QUANTITY", midx=120)
    rows = [("1,000", 15), ("500", 10), ("200", 6), ("100", 9), ("50", 4), ("20", 5), ("10", 3), ("5", 2),
            ("1", 10), ("25c", 0), ("10c", 0), ("5c", 0), ("1c", 0)]
    total = 0
    for dname, q in rows:
        v = {"25c": .25, "10c": .10, "5c": .05, "1c": .01}.get(dname) or float(dname.replace(",", ""))
        amt = v * q
        total += amt
        p.row(f"{dname:>6}  x", f"{amt:,.2f}", 20, mid=(str(q) if q else "") + "      =", midx=150)
    p.rule("=")
    p.row("", f"{total:,.2f}", 22, "b", mid="TOTAL", midx=150)
    p.space(30)
    p.text("______________________________", 20, "r", "c")
    p.text("TRAINEE, CASHIER", 19, "r", "c")
    p.render("pr_cashcount")


def form(title, no, meta, cols, rows, totals, sign, out, width=1100):
    p = Paper(width, 40)
    p.text(STORE[0], 30, "b", "c")
    p.text(STORE[1], 19, "r", "c")
    p.space(8)
    p.text(title, 28, "b", "c", 2)
    p.text(no, 22, "b", "c", 10)
    for (a, b), (c, dd) in meta:
        p.ops.append(("t", f"{a}: {b}", 19, "r", "l", p.y, (20, 20, 20)))
        p.ops.append(("t", f"{c}: {dd}", 19, "r", "r", p.y, (20, 20, 20)))
        p.y += 26
    p.space(6)
    p.rule("thin")
    xs = [c[1] for c in cols]
    p.ops.append(("hdr", cols, p.y))
    p.y += 30
    for r in rows:
        p.ops.append(("cells", cols, r, p.y))
        p.y += 28
    p.rule("thin")
    for a, b in totals:
        p.row(a, b, 21, "b", indent=width - 420)
    p.space(40)
    n = len(sign)
    p.ops.append(("sign", sign, p.y))
    p.y += 60
    # extend Paper.render via ops handler
    _render_form(p, out)


def _render_form(p, out):
    base_ops = [o for o in p.ops if o[0] in ("t", "r", "l")]
    extra = [o for o in p.ops if o[0] not in ("t", "r", "l")]
    p.ops = base_ops
    p.render(out + "_tmp")
    img = Image.open(OUT / f"{out}_tmp.png")
    d = ImageDraw.Draw(img)
    pad = 26
    X0 = pad + p.m
    X1 = pad + p.W - p.m
    for o in extra:
        if o[0] == "hdr":
            _, cols, y = o
            d.rectangle([X0, pad + y - 2, X1, pad + y + 26], fill=(241, 245, 249))
            for name, x, al in cols:
                f = fnt(19, "b")
                tx = X0 + x if al == "l" else X0 + x - d.textlength(name, font=f)
                d.text((tx, pad + y + 2), name, font=f, fill=(30, 41, 59))
        elif o[0] == "cells":
            _, cols, r, y = o
            for (name, x, al), v in zip(cols, r):
                f = fnt(19)
                tx = X0 + x if al == "l" else X0 + x - d.textlength(v, font=f)
                d.text((tx, pad + y), v, font=f, fill=(20, 20, 20))
        elif o[0] == "sign":
            _, sign, y = o
            n = len(sign)
            w = (X1 - X0) / n
            for i, s in enumerate(sign):
                cx = X0 + w * i + w / 2
                d.line([cx - w / 2 + 20, pad + y + 20, cx + w / 2 - 20, pad + y + 20], fill=(60, 60, 60), width=1)
                f = fnt(18)
                d.text((cx - d.textlength(s, font=f) / 2, pad + y + 26), s, font=f, fill=(60, 60, 60))
    img.save(OUT / f"{out}.png", optimize=True)
    (OUT / f"{out}_tmp.png").unlink()
    print("saved", out)


def forms():
    form("PURCHASE ORDER", "PO#0000616",
         [(("Vendor", "GOLDEN CENTURY MARKETING (1003)"), ("Date", "12/16/2026")),
          (("Ref. No", "SAMPLE-0001"), ("Terms", "30 Days"))],
         [("#", 0, "l"), ("ITEM", 40, "l"), ("QTY", 640, "r"), ("RATE", 800, "r"), ("AMOUNT", 1020, "r")],
         [("1", "BIOGESIC 500MG TAB (PIECE)", "500", "4.72", "2,360.00"),
          ("2", "NEOZEP FORTE TAB (PIECE)", "300", "5.10", "1,530.00"),
          ("3", "YAKULT (PIECE)", "120", "9.10", "1,092.00")],
         [("TOTAL", "₱4,982.00")], ["Prepared by", "Checked by", "Approved by"], "pr_po")
    form("RECEIVING / VOUCHER PAYABLE", "VPT#0001450",
         [(("Vendor", "GOLDEN CENTURY MARKETING (1003)"), ("Receive Date", "12/16/2026")),
          (("Invoice #", "INV-SAMPLE-1001"), ("Due Date", "01/15/2027"))],
         [("ITEM", 0, "l"), ("LOT#", 470, "l"), ("EXPIRY", 600, "l"), ("QTY", 800, "r"), ("COST", 900, "r"),
          ("AMOUNT", 1020, "r")],
         [("BIOGESIC 500MG TAB (PIECE)", "L2412A", "12/31/2028", "500", "4.72", "2,358.50")],
         [("AMOUNT DUE", "₱2,358.50")], ["Received by", "Checked by", "Approved by"], "pr_vpt")
    form("JOURNAL VOUCHER", "JV#0006405",
         [(("Journal Date", "12/16/2026"), ("Book", "General Journal Register - JV#")),
          (("Memo", "Petty cash replenishment"), ("Prepared", "12/16/2026"))],
         [("ACCOUNT", 0, "l"), ("REMARKS", 430, "l"), ("DEBIT", 860, "r"), ("CREDIT", 1020, "r")],
         [("253  Petty Cash Fund", "Replenish petty cash", "1,000.00", ""),
          ("111  Cash on Hand", "Replenish petty cash", "", "1,000.00")],
         [("TOTAL DEBIT / CREDIT", "1,000.00 / 1,000.00")], ["Prepared by", "Checked by", "Approved by"], "pr_jv")
    form("OFFICIAL RECEIPT (COLLECTION)", "OR#0007090",
         [(("Received from", "SAMPLE MEMBER (00000)"), ("Payment Date", "12/16/2026")),
          (("Account", "Cash on Hand (111)"), ("Ref # / Check No.", "-"))],
         [("DESCRIPTION", 0, "l"), ("DUE DATE", 520, "l"), ("ORIG. AMOUNT", 800, "r"), ("PAYMENT", 1020, "r")],
         [("CI#0468359 - Credit sale", "01/15/2027", "2,653.38", "1,500.00")],
         [("TOTAL RECEIVED", "₱1,500.00")], ["Received by", "Cashier"], "pr_or")


# ---------------------------------------------------------------- diagrams
BLUE, TEAL, AMBER, SLATE, GREEN = (37, 99, 235), (13, 148, 136), (217, 119, 6), (71, 85, 105), (22, 163, 74)


ICONS = {k: Image.open(OUT / f"icon_{k}.png").convert("RGBA") for k in ("pos", "xems", "printer")}


def icon(img, key, x, y, size):
    """Paste an app icon with a white disc behind it so it reads on any header colour."""
    ic = ICONS[key].resize((size, size), Image.LANCZOS)
    pad = max(4, size // 10)
    disc = Image.new("RGBA", (size + pad * 2,) * 2, (0, 0, 0, 0))
    ImageDraw.Draw(disc).ellipse([0, 0, disc.width - 1, disc.height - 1], fill=(255, 255, 255, 255))
    img.paste(disc, (x - pad, y - pad), disc)
    img.paste(ic, (x, y), ic)


def _box(d, x, y, w, h, title, sub, col, img=None, ico=None):
    d.rounded_rectangle([x + 3, y + 5, x + w + 3, y + h + 5], 16, fill=(226, 232, 240))
    d.rounded_rectangle([x, y, x + w, y + h], 16, fill="white", outline=col, width=3)
    hh = 70 if ico else 44
    d.rounded_rectangle([x, y, x + w, y + hh], 16, fill=col)
    d.rectangle([x, y + hh - 16, x + w, y + hh], fill=col)
    f = fnt(24, "sb")
    if ico:
        icon(img, ico, x + 18, y + 9, 52)
        d.text((x + 86, y + (hh - 30) / 2), title, font=f, fill="white")
    else:
        d.text((x + (w - d.textlength(title, font=f)) / 2, y + 7), title, font=f, fill="white")
    fs = fnt(19, "s")
    yy = y + hh + 12
    for line in sub:
        d.text((x + 16, yy), "•  " + line, font=fs, fill=(30, 41, 59))
        yy += 27


def _arrow(d, p0, p1, label=None, col=SLATE, lo=(0, -26)):
    import math
    d.line([p0, p1], fill=col, width=4)
    a = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    L = 16
    d.polygon([p1, (p1[0] - L * math.cos(a - .45), p1[1] - L * math.sin(a - .45)),
               (p1[0] - L * math.cos(a + .45), p1[1] - L * math.sin(a + .45))], fill=col)
    if label:
        f = fnt(18, "sb")
        mx, my = (p0[0] + p1[0]) / 2 + lo[0], (p0[1] + p1[1]) / 2 + lo[1]
        w = d.textlength(label, font=f)
        d.rounded_rectangle([mx - w / 2 - 10, my - 2, mx + w / 2 + 10, my + 24], 12, fill="white", outline=col, width=2)
        d.text((mx - w / 2, my), label, font=f, fill=col)


def system_flow():
    W, H = 1700, 730
    img = Image.new("RGB", (W, H), (248, 250, 252))
    d = ImageDraw.Draw(img)
    f = fnt(30, "sb")
    d.text((40, 24), "How XEMS, the POS and the Printer Service work together", font=f, fill=(15, 23, 42))
    _box(d, 40, 100, 420, 300, "POS v4.48", [
        "Cashier log-in (Workforce)", "Ring up items, discounts", "Cash / GCash / Credit / QR", "Sales history, returns",
        "Cash Count, X & Z readings", "Senior / PWD registry", "Prints its own receipts & slips"], GREEN, img, "pos")
    _box(d, 640, 100, 420, 300, "XEMS (Accounting System)", [
        "Branches, Workforce, Permissions", "Item master, prices, shelves", "Members / Senior / Vendors",
        "Chart of accounts, payment terms", "PO, Receiving, Collections, JV", "Reports & financial statements",
        "Sends print jobs to Printer Service"], BLUE, img, "xems")
    _box(d, 1240, 100, 420, 300, "Printer Service", [
        "Made for XEMS", "Runs in the system tray", "Crystal Reports layouts", "PO, receiving voucher, CV",
        "Official receipt, JV, stock transfer", "Report grids", "Must be running to print"], AMBER, img, "printer")
    _box(d, 240, 500, 1020, 190, "Shared database (MySQL server)", [
        "One database feeds the POS and XEMS: an item or price saved in XEMS is what the POS sells",
        "Every posted POS sale, return and cash count appears in XEMS reports right away",
        "Credit (charge) sales become member receivables; collections reduce them",
        "Receiving adds stock and payables; POS sales reduce stock"], SLATE)
    _arrow(d, (634, 225), (466, 225), "items, prices, users", BLUE, (0, -34))
    _arrow(d, (466, 310), (634, 310), "sales, cash counts", GREEN, (0, 8))
    _arrow(d, (1066, 262), (1234, 262), "print jobs", AMBER, (0, -34))
    _arrow(d, (250, 400), (420, 500), None, GREEN)
    _arrow(d, (850, 400), (850, 500), None, BLUE)
    # receipt printer note for the POS
    f2 = fnt(17, "s")
    d.text((1300, 450), "The POS does not use the", font=f2, fill=(100, 116, 139))
    d.text((1300, 472), "Printer Service: it prints", font=f2, fill=(100, 116, 139))
    d.text((1300, 494), "directly to the receipt printer.", font=f2, fill=(100, 116, 139))
    img.save(OUT / "flow_system.png", optimize=True)
    print("saved flow_system")


def chain(out, title, steps, col, ico=None):
    W = 1700
    n = len(steps)
    bw, gap = (W - 80 - (n - 1) * 46) / n, 46
    H = 270
    img = Image.new("RGB", (W, H), (248, 250, 252))
    d = ImageDraw.Draw(img)
    tx = 40
    if ico:
        icon(img, ico, 44, 18, 42); tx = 100
    d.text((tx, 22), title, font=fnt(28, "sb"), fill=(15, 23, 42))
    for i, (t, sub) in enumerate(steps):
        x = 40 + i * (bw + gap)
        d.rounded_rectangle([x + 3, 85, x + bw + 3, 245], 14, fill=(226, 232, 240))
        d.rounded_rectangle([x, 80, x + bw, 240], 14, fill="white", outline=col, width=3)
        d.ellipse([x + 14, 94, x + 50, 130], fill=col)
        fn = fnt(20, "sb")
        d.text((x + 32 - d.textlength(str(i + 1), font=fn) / 2, 98), str(i + 1), font=fn, fill="white")
        ft = fnt(21, "sb")
        words, line, yy = t.split(), "", 96
        lines = []
        for w_ in words:
            if d.textlength(line + " " + w_, font=ft) > bw - 70:
                lines.append(line.strip()); line = w_
            else:
                line += " " + w_
        lines.append(line.strip())
        for ln in lines:
            d.text((x + 60, yy), ln, font=ft, fill=(15, 23, 42)); yy += 26
        fs = fnt(17, "s")
        yy = max(yy, 140) + 8
        for s in sub:
            words, line = s.split(), ""
            for w_ in words:
                if d.textlength(line + " " + w_, font=fs) > bw - 30:
                    d.text((x + 16, yy), line.strip(), font=fs, fill=(51, 65, 85)); yy += 22; line = w_
                else:
                    line += " " + w_
            d.text((x + 16, yy), line.strip(), font=fs, fill=(51, 65, 85)); yy += 26
        if i < n - 1:
            _arrow(d, (x + bw + 6, 160), (x + bw + gap - 6, 160), None, col)
    img.save(OUT / f"{out}.png", optimize=True)
    print("saved", out)


if __name__ == "__main__":
    receipt(); xreading(); zreading(); cashcount(); forms(); system_flow()
    chain("flow_setup", "XEMS one-time setup (do this before the POS can sell)", [
        ("Branches & Payment Terms", ["General › Branches", "General › Payment Terms"]),
        ("Workforce & Permissions", ["Staff codes = POS clerk / cashier codes", "Permission Preset"]),
        ("Chart of Accounts", ["Beginning › Chart Accounts", "+ Direct Balances"]),
        ("Item setup", ["Category, Sub-Category, Drug Class, Generic, Packaging, Shelves"]),
        ("Vendors & Members", ["Merchants › Vendors / Members / Senior Citizen"]),
        ("Prices & stock", ["Price Management", "Receiving loads stock"])], BLUE, "xems")
    chain("flow_purchasing", "Purchasing cycle in XEMS", [
        ("Purchase Order", ["Transactions › Purchase Order", "Vendor + items + qty"]),
        ("Receiving", ["Load PO with [Insert]", "Lot #, expiry, cost", "Creates VPT# and adds stock"]),
        ("Voucher Payable", ["Bills from vendor", "Due date from terms"]),
        ("Check Issuance", ["Pay the voucher", "Prints check voucher"]),
        ("Reports", ["Account Payable Ledger", "Aging (Vendors)", "Purchases per Vendor"])], TEAL, "xems")
    chain("flow_daily", "A cashier's day in the POS", [
        ("Log in", ["Check date & time", "Receipt printer ready"]),
        ("Sell", ["F2 search / scan", "Qty + Enter", "Insert = Post Order"]),
        ("Take payment", ["Cash tendered + Clerk Code", "Ctrl+O other payments"]),
        ("Clear held sales", ["Ctrl+U: post or cancel every unposted sale"]),
        ("Cash Count", ["Count by denomination", "Prints cash count slip"]),
        ("Readings & log out", ["X-Reading per shift", "Z-Reading once at day end"])], GREEN, "pos")
