"""Annotate captures with a light, modern call-out style.

Style: soft dim outside the highlighted areas, thin blue rounded outline,
small numbered badges with a white ring, thin arrows with pill labels.
Names of staff/customers are blurred for privacy.

Coordinates are written in the screenshot scale they were measured in
(s = 0.7, 0.6, 0.5 or 1.0 of the 1456x819 frame) and converted to the
2560x1440 captures automatically.
"""
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "images"
OUT.mkdir(exist_ok=True)

ACC = (37, 99, 235)        # blue-600
ACC_D = (30, 64, 175)      # blue-800
FONT_B = "C:/Windows/Fonts/segoeuib.ttf"
FONT_R = "C:/Windows/Fonts/segoeui.ttf"
SS = 2                     # supersampling for smooth edges


def font(sz, bold=True):
    return ImageFont.truetype(FONT_B if bold else FONT_R, sz)


def conv(rect, s):
    if not s:                      # pixel mode: coordinates already in capture pixels
        return list(rect)
    k = (2560 / 1456) / s
    return [v * k for v in rect]


def render(src, out, s, crop, boxes=(), arrows=(), blur=(), dim=True, maxw=1500):
    img = Image.open(src).convert("RGB")
    # privacy blur first (in capture pixels)
    for r in blur:
        x0, y0, x1, y1 = [round(v) for v in conv(r, s)]
        reg = img.crop((x0, y0, x1, y1))
        small = reg.resize((max(1, reg.width // 6), max(1, reg.height // 6)), Image.BILINEAR)
        reg = small.resize(reg.size, Image.BILINEAR).filter(ImageFilter.GaussianBlur(4))
        img.paste(reg, (x0, y0))
    cx0, cy0, cx1, cy1 = conv(crop, s)
    img = img.crop((round(cx0), round(cy0), round(cx1), round(cy1)))
    scale = min(1.0, maxw / img.width)
    W, H = round(img.width * scale), round(img.height * scale)
    img = img.resize((W * SS, H * SS), Image.LANCZOS).convert("RGBA")
    f = scale * SS

    def tr(r):
        x0, y0, x1, y1 = conv(r, s)
        return [(x0 - cx0) * f, (y0 - cy0) * f, (x1 - cx0) * f, (y1 - cy0) * f]

    pad = 4 * SS
    rects = []
    for b in boxes:
        x0, y0, x1, y1 = tr(b[0])
        rects.append(([x0 - pad, y0 - pad, x1 + pad, y1 + pad], b[1] if len(b) > 1 else None,
                      b[2] if len(b) > 2 else "tl"))

    if dim and rects:
        mask = Image.new("L", img.size, 70)
        md = ImageDraw.Draw(mask)
        for r, _, _ in rects:
            md.rounded_rectangle(r, radius=6 * SS, fill=0)
        shade = Image.new("RGBA", img.size, (15, 23, 42, 255))
        shade.putalpha(mask)
        img = Image.alpha_composite(img, shade)

    d = ImageDraw.Draw(img)
    for r, _, _ in rects:
        d.rounded_rectangle([r[0] - SS, r[1] - SS, r[2] + SS, r[3] + SS], radius=7 * SS,
                            outline=(255, 255, 255, 230), width=2 * SS)
        d.rounded_rectangle(r, radius=6 * SS, outline=ACC + (255,), width=round(2.5 * SS))

    R = 12 * SS
    for r, n, pos in rects:
        if n is None:
            continue
        x0, y0, x1, y1 = r
        bx, by = {"tl": (x0, y0), "tr": (x1, y0), "bl": (x0, y1), "br": (x1, y1),
                  "l": (x0 - R - 3 * SS, (y0 + y1) / 2), "r": (x1 + R + 3 * SS, (y0 + y1) / 2),
                  "t": ((x0 + x1) / 2, y0 - R - 2 * SS), "b": ((x0 + x1) / 2, y1 + R + 2 * SS)}[pos]
        bx = min(max(bx, R + 2 * SS), img.width - R - 2 * SS)
        by = min(max(by, R + 2 * SS), img.height - R - 2 * SS)
        sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).ellipse([bx - R, by - R + 2 * SS, bx + R, by + R + 2 * SS], fill=(0, 0, 0, 70))
        img = Image.alpha_composite(img, sh.filter(ImageFilter.GaussianBlur(2 * SS)))
        d = ImageDraw.Draw(img)
        d.ellipse([bx - R, by - R, bx + R, by + R], fill=ACC + (255,), outline=(255, 255, 255, 255), width=2 * SS)
        fn = font(round(R * (1.15 if n < 10 else 0.95)))
        t = str(n)
        w = d.textlength(t, font=fn)
        d.text((bx - w / 2, by - R * 0.78), t, fill="white", font=fn)

    for a in arrows:
        (p0, p1, text) = a
        x0, y0 = tr(list(p0) + list(p0))[:2]
        x1, y1 = tr(list(p1) + list(p1))[:2]
        d.line([x0, y0, x1, y1], fill=ACC_D + (255,), width=round(2.5 * SS))
        ang = math.atan2(y1 - y0, x1 - x0)
        L = 12 * SS
        d.polygon([(x1, y1), (x1 - L * math.cos(ang - 0.5), y1 - L * math.sin(ang - 0.5)),
                   (x1 - L * math.cos(ang + 0.5), y1 - L * math.sin(ang + 0.5))], fill=ACC_D + (255,))
        if text:
            fn = font(13 * SS)
            w = d.textlength(text, font=fn)
            tx, ty = x0 - w / 2, (y0 - 30 * SS if y0 <= y1 else y0 + 6 * SS)
            tx = min(max(tx, 6 * SS), img.width - w - 16 * SS)
            d.rounded_rectangle([tx - 9 * SS, ty - 3 * SS, tx + w + 9 * SS, ty + 22 * SS], radius=11 * SS,
                                fill=(255, 255, 255, 245), outline=ACC_D + (255,), width=SS + 1)
            d.text((tx, ty - SS), text, fill=ACC_D, font=fn)

    img = img.convert("RGB").resize((W, H), Image.LANCZOS)
    img.save(OUT / f"{out}.png", optimize=True)
    return out


R2 = ROOT / "raw2"
R1 = ROOT / "raw"
FULL = (0, 30, 1019, 560)      # XEMS page body at s=0.7
TR = (230, 155, 790, 445)      # POS transaction area at s=0.7

JOBS = [
    # ---------------- XEMS ----------------
    dict(src=R2 / "x01_general_menu.png", out="x01_general_menu", s=0.7, crop=(0, 0, 790, 140), boxes=[
        ((8, 38, 170, 106), 1, "t"), ((175, 38, 335, 118), 2, "t"), ((340, 38, 505, 106), 3, "t"),
        ((4, 14, 22, 29), 4, "r"), ((60, 15, 92, 29), 5, "r")]),
    dict(src=R2 / "x03_sidemenu_inventory.png", out="x03_sidemenu", s=0.6, crop=(0, 10, 300, 180), boxes=[
        ((3, 41, 87, 51), 1, "r"), ((3, 55, 87, 125), 2, "r"), ((3, 130, 87, 141), 3, "r"),
        ((3, 143, 87, 154), 4, "r"), ((3, 156, 87, 167), 5, "r")], dim=False),
    dict(src=R2 / "x04_sidemenu_transactions.png", out="x04_sidemenu_transactions", s=0.6, crop=(0, 10, 260, 215),
         boxes=[((16, 82 + i * 11.6, 87, 92 + i * 11.6), i + 1, "r") for i in range(10)], dim=False),
    dict(src=R2 / "x02_branches.png", out="x02_branches", s=0.7, crop=FULL, boxes=[
        ((25, 67, 57, 80), 1), ((62, 67, 128, 80), 2, "tr"), ((958, 67, 988, 80), 3, "tl"),
        ((25, 86, 988, 96), 4, "l"), ((25, 547, 140, 558), 5, "tr"), ((860, 547, 988, 558), 6, "tl")],
         blur=[(608, 100, 798, 545)]),
    dict(src=R2 / "x05_chart_accounts.png", out="x05_chart_accounts", s=0.7, crop=FULL, boxes=[
        ((25, 67, 91, 80), 1, "tr"), ((25, 86, 66, 545), 2, "tr"), ((557, 86, 698, 545), 3, "tr"),
        ((700, 86, 835, 545), 4, "tr")]),
    dict(src=R2 / "x06_workforce.png", out="x06_workforce", s=0.7, crop=FULL, boxes=[
        ((243, 86, 273, 545), 1, "tr"), ((323, 86, 465, 545), 2, "tr"), ((466, 86, 608, 545), 3, "tr"),
        ((608, 86, 890, 545), 4, "tr"), ((25, 67, 115, 80), 5, "tr")],
         blur=[(37, 100, 226, 545), (275, 100, 320, 545)]),
    dict(src=R2 / "x10_inventory_listing.png", out="x10_inventory_listing", s=0.7, crop=FULL, boxes=[
        ((25, 84, 65, 96), 1, "tr"), ((68, 84, 206, 96), 2, "tr"), ((210, 84, 387, 96), 3, "tr"),
        ((797, 67, 988, 80), 4, "tl"), ((478, 100, 546, 125), 5, "tr"), ((750, 100, 945, 125), 6, "tl"),
        ((945, 100, 988, 125), 7, "tr")]),
    dict(src=R2 / "x11_item_view.png", out="x11_item_view", s=0.7, crop=FULL, boxes=[
        ((30, 68, 828, 88), 1, "tl"), ((193, 125, 500, 180), 2, "tl"), ((510, 125, 660, 180), 3, "tr"),
        ((35, 218, 345, 240), 4, "tl"), ((676, 182, 988, 260), 5, "tr"), ((676, 268, 988, 346), 6, "tr"),
        ((966, 542, 1006, 555), 7, "tl"), ((854, 542, 894, 555), 8, "tl")]),
    dict(src=R2 / "x20_po_listing.png", out="x20_po_listing", s=0.7, crop=FULL, boxes=[
        ((25, 67, 62, 80), 1), ((65, 67, 98, 80), 2, "tr"), ((101, 67, 195, 80), 3, "tr"),
        ((199, 67, 258, 80), 4, "tr"), ((925, 67, 957, 80), 5, "tl"), ((960, 67, 988, 80), 6, "tr"),
        ((608, 86, 700, 545), 7, "tr")], blur=[(896, 100, 988, 545)]),
    dict(src=R2 / "x21_po_item_search.png", out="x21_po_item_search", s=0.7, crop=(0, 30, 1019, 360), boxes=[
        ((30, 78, 341, 90), 1, "tr"), ((30, 94, 100, 102), 2, "r"), ((30, 143, 412, 232), 3, "tr"),
        ((380, 155, 410, 232), 4, "r")],
         arrows=[((560, 300), (415, 200), "Type part of the name, then pick the item")]),
    dict(src=R2 / "x22_po_new_sample.png", out="x22_po_new_sample", s=0.7, crop=(0, 30, 1019, 560), boxes=[
        ((30, 78, 341, 90), 1, "tr"), ((30, 95, 100, 102), 2, "r"), ((30, 143, 988, 158), 3, "tl"),
        ((30, 195, 988, 214), 4, "bl"), ((35, 230, 220, 254), 5, "tr"), ((35, 264, 497, 320), 6, "tr"),
        ((966, 542, 1006, 555), 7, "tl"), ((794, 542, 834, 555), 8, "tl")]),
    dict(src=R2 / "x23_receiving_listing.png", out="x23_receiving_listing", s=0.7, crop=FULL, boxes=[
        ((25, 67, 62, 80), 1), ((65, 67, 162, 80), 2, "tr"), ((165, 67, 221, 80), 3, "tr"),
        ((925, 67, 957, 80), 4, "tl"), ((884, 86, 988, 545), 5, "tl"), ((25, 548, 988, 558), 6, "bl")]),
    dict(src=R2 / "x24_receiving_new_sample.png", out="x24_receiving_new_sample", s=0.7, crop=FULL, boxes=[
        ((30, 85, 341, 98), 1, "tl"), ((283, 73, 342, 82), 2, "tr"), ((353, 73, 503, 98), 3, "tr"),
        ((515, 73, 663, 98), 4, "tr"), ((30, 127, 580, 151), 5, "tl"), ((14, 228, 1000, 242), 6, "tl"),
        ((677, 292, 990, 413), 7, "tr"), ((497, 543, 540, 553), 8, "tl"), ((966, 542, 1006, 555), 9, "tl")]),
    dict(src=R2 / "x25_collections_listing.png", out="x25_collections_listing", s=0.7, crop=FULL, boxes=[
        ((925, 67, 957, 80), 1, "tl"), ((132, 86, 227, 545), 2, "tr"), ((895, 86, 988, 545), 3, "tl"),
        ((800, 548, 890, 558), 4, "tl")], blur=[(228, 100, 415, 545), (513, 100, 700, 545)]),
    dict(src=R2 / "x26_collection_new.png", out="x26_collection_new", s=0.7, crop=FULL, boxes=[
        ((30, 85, 341, 98), 1, "tl"), ((291, 73, 342, 82), 2, "tr"), ((353, 85, 670, 110), 3, "tr"),
        ((272, 127, 580, 151), 4, "tr"), ((839, 127, 988, 151), 5, "tr"), ((30, 180, 988, 245), 6, "tl"),
        ((30, 253, 341, 298), 7, "tr"), ((966, 542, 1006, 555), 8, "tl")]),
    dict(src=R2 / "x27_je_listing.png", out="x27_je_listing", s=0.7, crop=FULL, boxes=[
        ((25, 67, 50, 80), 1), ((53, 67, 147, 80), 2, "tr"), ((925, 67, 957, 80), 3, "tl"),
        ((645, 86, 880, 545), 4, "tr")], blur=[(362, 100, 645, 545)]),
    dict(src=R2 / "x28_je_new_sample.png", out="x28_je_new_sample", s=0.7, crop=(0, 30, 1019, 300), boxes=[
        ((30, 74, 175, 98), 1, "tl"), ((192, 74, 503, 98), 2, "tr"), ((30, 141, 988, 156), 3, "l"),
        ((30, 160, 988, 174), 4, "l"), ((567, 196, 740, 213), 5, "bl"), ((30, 230, 424, 264), 6, "tr")]),
    dict(src=R2 / "x40_reports_index.png", out="x40_reports_index", s=0.7, crop=(230, 30, 790, 560), boxes=[
        ((263, 72, 485, 296), 1, "tr"), ((263, 326, 395, 552), 2, "tr"), ((440, 326, 575, 552), 3, "tr"),
        ((616, 326, 750, 462), 4, "tr")]),
    dict(src=R2 / "x41_rpt_cashier_summary.png", out="x41_rpt_cashier_summary", s=0.7, crop=(0, 10, 1019, 360), boxes=[
        ((345, 40, 530, 67), 1, "tl"), ((530, 40, 668, 67), 2, "tr"), ((678, 46, 705, 61), 3, "r"),
        ((886, 14, 918, 28), 4, "l"), ((25, 115, 990, 170), 5, "l"), ((880, 205, 990, 322), 6, "l")],
         blur=[(122, 115, 340, 165)]),
    dict(src=R2 / "x42_rpt_filters.png", out="x42_rpt_filters", s=0.7, crop=(560, 10, 1019, 200), boxes=[
        ((691, 45, 1005, 70), 1, "l"), ((691, 88, 1005, 104), 2, "l"), ((962, 108, 1003, 121), 3, "l")],
         blur=[(122, 115, 340, 165)]),
    dict(src=R2 / "x43_rpt_trial_balance.png", out="x43_rpt_trial_balance", s=0.7, crop=(150, 30, 870, 560), boxes=[
        ((348, 40, 664, 67), 1, "tl"), ((676, 46, 702, 61), 2, "r"), ((634, 88, 730, 555), 3, "tl"),
        ((730, 88, 826, 555), 4, "tr")], blur=[(250, 291, 630, 302)]),
    dict(src=R2 / "x44_rpt_sales_history.png", out="x44_rpt_sales_history", s=0.7, crop=FULL, boxes=[
        ((260, 40, 828, 67), 1, "tl"), ((862, 46, 912, 61), 2, "tr"), ((208, 93, 285, 555), 3, "tr"),
        ((900, 93, 988, 555), 4, "tl")], blur=[(285, 108, 497, 555)]),
    dict(src=R2 / "x45_rpt_inventory_summary.png", out="x45_rpt_inventory_summary", s=0.7, crop=(0, 30, 1019, 340), boxes=[
        ((350, 40, 497, 67), 1, "tl"), ((497, 40, 668, 67), 2, "tr"), ((678, 46, 692, 61), 3, "r"),
        ((25, 93, 995, 300), 4, "l")]),
    dict(src=R2 / "x46_rpt_income_statement.png", out="x46_rpt_income_statement", s=0.7, crop=(150, 30, 870, 560), boxes=[
        ((227, 118, 826, 208), 1, "tl"), ((227, 208, 826, 237), 2, "l"), ((227, 296, 826, 472), 3, "tl")]),
    # ---------------- POS ----------------
    dict(src=R2 / "p02_sales_menu.png", out="p02_sales_menu", s=0.5, crop=(560, 0, 728, 75), boxes=[
        ((651, 11, 670, 18), None)] + [((651, 18.5 + i * 6.8, 716, 24 + i * 6.8), i + 1, "l") for i in range(7)],
         dim=False, maxw=900),
    dict(src=R2 / "p10_transaction_empty.png", out="p10_transaction", s=0.7, crop=TR, boxes=[
        ((247, 168, 285, 180), 1, "tl"), ((246, 180, 412, 192), 2, "l"), ((345, 172, 381, 180), 3, "tr"),
        ((246, 193, 412, 206), 4, "l"), ((419, 179, 488, 191), 5, "tr"), ((419, 194, 460, 204), 6, "r"),
        ((245, 207, 494, 375), 7, "l"), ((262, 380, 316, 406), 8, "l"), ((350, 382, 470, 405), 9, "tr"),
        ((245, 418, 305, 434), 10, "l"), ((502, 165, 773, 368), 11, "tr"), ((504, 377, 575, 431), 12, "bl"),
        ((640, 370, 770, 428), 13, "br")]),
    dict(src=R2 / "p11_item_search.png", out="p11_item_search", s=0.7, crop=TR, boxes=[
        ((246, 193, 412, 206), 1, "l"), ((419, 179, 488, 191), 2, "tr"), ((246, 225, 494, 233), 3, "l"),
        ((440, 207, 462, 375), 4, "b"), ((288, 207, 350, 215), 5, "t")],
         arrows=[((380, 300), (330, 236), "Highlight the item, press Enter")]),
    dict(src=R2 / "p12_order_items.png", out="p12_order_items", s=0.7, crop=TR, boxes=[
        ((247, 168, 297, 180), 1, "tl"), ((505, 183, 770, 203), 2, "tr"), ((504, 369, 547, 378), 3, "l"),
        ((640, 370, 770, 428), 4, "br"), ((246, 193, 412, 206), 5, "l")]),
    dict(src=R2 / "p14_post_order_filled.png", out="p14_post_order", s=0.7, crop=(230, 130, 560, 315), boxes=[
        ((255, 157, 375, 183), 1, "r"), ((250, 192, 366, 208), 2, "r"), ((254, 211, 376, 246), 3, "r"),
        ((258, 250, 366, 261), 4, "r"), ((249, 265, 310, 292), 5, "l"), ((330, 264, 385, 292), 6, "r"),
        ((249, 294, 385, 304), 7, "r")], maxw=900),
    dict(src=R2 / "p15_clerk_code_required.png", out="p15_clerk_code", s=0.7, crop=(240, 130, 600, 340), boxes=[
        ((480, 267, 563, 326), None), ((258, 250, 366, 261), 1, "l")], maxw=1000),
    dict(src=R2 / "p16_discount.png", out="p16_discount", s=0.6, crop=(330, 140, 560, 290), boxes=[
        ((400, 215, 433, 224), 1, "l"), ((401, 227, 474, 239), 2, "l"), ((447, 241, 474, 251), 3, "r"),
        ((443, 253, 475, 261), 4, "r")], maxw=900),
    dict(src=R2 / "p17_payment_options.png", out="p17_payment_options", s=0.6, crop=(165, 40, 420, 160), boxes=[
        ((178, 55, 292, 117), 1, "r"), ((178, 138, 216, 146), 2, "l"), ((259, 138, 294, 146), 3, "r")], maxw=900),
    dict(src=R2 / "p20_sales_history.png", out="p20_sales_history", s=0.7, crop=(250, 170, 770, 430), boxes=[
        ((262, 185, 297, 196), 1, "tl"), ((305, 188, 349, 198), 2, "t"), ((352, 188, 390, 198), 3, "t"),
        ((392, 188, 435, 198), 4, "t"), ((437, 188, 520, 198), 5, "t"), ((524, 188, 637, 198), 6, "t"),
        ((643, 188, 671, 198), 7, "t"), ((676, 188, 748, 198), 8, "t"), ((258, 412, 360, 422), 9, "tr")],
         arrows=[((560, 330), (480, 232), "Double-click a sale to view / reprint")],
         blur=[(365, 212, 478, 402)]),
    dict(src=R2 / "p21_history_details.png", out="p21_history_details", s=0.7, crop=(370, 150, 645, 402), boxes=[
        ((381, 177, 637, 190), 1, "tl"), ((381, 358, 472, 394), 2, "tl"), ((517, 387, 563, 397), 3, "b"),
        ((567, 387, 636, 397), 4, "b")], maxw=1000),
    dict(src=R2 / "p22_readings_menu.png", out="p22_readings_menu", s=0.7, crop=(250, 170, 560, 240), boxes=[
        ((262, 185, 297, 196), None), ((262, 195, 316, 203), 1, "r"), ((262, 204, 316, 212), 2, "r")],
         blur=[(365, 212, 478, 402)], maxw=900),
    dict(src=R2 / "p23_xreading.png", out="p23_xreading", s=0.7, crop=(280, 165, 740, 390), boxes=[
        ((367, 183, 411, 194), 1, "t"), ((483, 183, 608, 194), 2, "t"), ((611, 183, 649, 194), 3, "t"),
        ((288, 209, 730, 232), 4, "l"), ((287, 364, 730, 373), 5, "b")], blur=[(328, 209, 388, 232)]),
]

# older captures (POS v4.48.168) re-rendered in the new style; measured at s=1.0
OLD = [
    ("28_unposted_list", (488, 248, 968, 548), [
        ((578, 276, 660, 288), 1), ((670, 276, 798, 288), 2), ((806, 276, 853, 288), 3, "tr"),
        ((500, 294, 955, 506), 4, "l"), ((900, 510, 956, 521), 5, "br")]),
    ("26_unposted_warning", (620, 360, 880, 490), [((661, 384, 829, 468), None)]),
    ("60_senior_pwd", (462, 278, 992, 578), [
        ((580, 305, 662, 318), 1), ((672, 305, 800, 318), 2), ((808, 304, 856, 318), 3, "tr"),
        ((474, 539, 540, 550), 4, "bl"), ((718, 539, 765, 550), 5, "bl"), ((926, 539, 982, 550), 6, "br")]),
    ("61_senior_new", (462, 278, 992, 578), [
        ((540, 499, 644, 521), 1, "l"), ((646, 499, 683, 521), 2, "tr"), ((691, 499, 795, 521), 3, "tr"),
        ((797, 497, 901, 520), 4, "tr"), ((540, 524, 668, 546), 5, "l"), ((671, 524, 901, 546), 6, "bl"),
        ((917, 507, 965, 520), 7, "r"), ((917, 531, 965, 545), 8, "r")]),
    ("70_cashcount_unposted_warning", (620, 360, 870, 490), [((641, 384, 849, 468), None)]),
    ("80_cashier_summary", (398, 262, 1058, 592), [
        ((516, 294, 574, 307), 1), ((580, 294, 676, 307), 2), ((682, 294, 858, 307), 3),
        ((866, 294, 917, 308), 4, "tr"), ((409, 551, 870, 563), 5, "bl")]),
    ("90_admin_tools", (98, 136, 412, 386), [
        ((127, 178, 223, 197), 1, "r"), ((127, 203, 223, 221), 2, "r"),
        ((127, 227, 223, 246), 3, "r"), ((127, 251, 223, 270), 4, "r")]),
    ("03_system_menu", (1150, 0, 1456, 95), [((1350, 36, 1452, 49), 1, "l"), ((1350, 51, 1452, 63), 2, "l")]),
]

if __name__ == "__main__":
    for j in JOBS:
        print("ok", render(**j))
    for name, crop, boxes in OLD:
        bl = [(1034, 300, 1086, 575)] if name == "80_cashier_summary" else []
        print("ok", render(R1 / f"{name}.png", "p_" + name, 1.0, crop, boxes,
                           blur=bl + ([(476, 330, 980, 530)] if name == "60_senior_pwd" else []),
                           maxw=1200))
