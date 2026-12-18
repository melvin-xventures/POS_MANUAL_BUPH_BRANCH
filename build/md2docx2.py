"""Convert XEMS_POS_Manual.md into a styled .docx (cover, TOC, parts, tables, call-outs)."""
import re
import sys
from pathlib import Path
from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, RGBColor, Cm
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
MD = ROOT / "XEMS_POS_Manual.md"
OUT = ROOT / "XEMS_POS_Manual.docx"

NAVY = RGBColor(0x1E, 0x3A, 0x8A)
BLUE = RGBColor(0x25, 0x63, 0xEB)
DARK = RGBColor(0x0F, 0x17, 0x2A)
GREY = RGBColor(0x64, 0x74, 0x8B)
CONTENT_CM = 17.0


def shade(el_owner, hex_fill):
    if hasattr(el_owner, "_tc"):
        pr = el_owner._tc.get_or_add_tcPr()
    else:
        pr = el_owner._p.get_or_add_pPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear"); shd.set(qn("w:color"), "auto"); shd.set(qn("w:fill"), hex_fill)
    pr.append(shd)


def left_bar(p, color):
    pPr = p._p.get_or_add_pPr()
    b = OxmlElement("w:pBdr")
    e = OxmlElement("w:left")
    e.set(qn("w:val"), "single"); e.set(qn("w:sz"), "24"); e.set(qn("w:space"), "8"); e.set(qn("w:color"), color)
    b.append(e); pPr.append(b)


def cell_margins(table, cm=0.12):
    tblPr = table._tbl.tblPr
    m = OxmlElement("w:tblCellMar")
    for side in ("top", "bottom", "left", "right"):
        e = OxmlElement(f"w:{side}")
        e.set(qn("w:w"), str(int(cm * 567 if side in ("left", "right") else 40))); e.set(qn("w:type"), "dxa")
        m.append(e)
    tblPr.append(m)


def runs(p, text, bold=False, color=None, size=None):
    for tok in re.split(r"(<br>|!\[[^\]]*\]\([^)]+\)|\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`)", text):
        if not tok:
            continue
        if tok == "<br>":
            p.add_run().add_break()
            continue
        if tok.startswith("!["):   # inline icon, e.g. in a table cell
            src = re.match(r"!\[[^\]]*\]\(([^)]+)\)", tok).group(1)
            ir = p.add_run(); ir.add_picture(str(ROOT / src), height=Cm(0.75))
            # lower the icon so the text sits on its vertical centre, not its bottom edge
            pos = OxmlElement("w:position"); pos.set(qn("w:val"), "-14")
            ir._r.get_or_add_rPr().append(pos)
            p.add_run("  ")
            continue
        if tok.startswith("**"):
            r = p.add_run(tok[2:-2]); r.bold = True
        elif tok.startswith("*") and len(tok) > 2:
            r = p.add_run(tok[1:-1]); r.italic = True
        elif tok.startswith("`"):
            r = p.add_run(tok[1:-1]); r.font.name = "Consolas"
        else:
            r = p.add_run(tok)
        if bold:
            r.bold = True
        if color is not None:
            r.font.color.rgb = color
        if size:
            r.font.size = Pt(size)


def field(run, instr):
    for tag in ("begin", None, "separate", "end"):
        if tag is None:
            it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = instr; run._r.append(it)
        else:
            fc = OxmlElement("w:fldChar"); fc.set(qn("w:fldCharType"), tag); run._r.append(fc)


def page_break(doc):
    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)


def table(doc, rows):
    hdr, body = rows[0], rows[1:]
    n = len(hdr)
    t = doc.add_table(rows=1, cols=n)
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell_margins(t)
    for i, h in enumerate(hdr):
        c = t.rows[0].cells[i]; c.text = ""
        runs(c.paragraphs[0], h, bold=True, color=RGBColor(255, 255, 255))
        shade(c, "1E3A8A")
    for ri, row in enumerate(body):
        cells = t.add_row().cells
        for i in range(n):
            v = row[i] if i < len(row) else ""
            cells[i].text = ""
            runs(cells[i].paragraphs[0], v)
            if ri % 2:
                shade(cells[i], "F1F5F9")
    # widths: '#' / 'Step' columns narrow, the rest by content length
    lens = []
    for i in range(n):
        L = max(len(re.sub(r"[*`]", "", re.sub(r"!\[[^\]]*\]\([^)]+\)", "xxxx", r[i] if i < len(r) else ""))) for r in rows)
        lens.append(min(max(L, 14), 70))
    fixed = {}
    for i, h in enumerate(hdr):
        if h in ("#", "Step", "Mark", "App") or (h == "Section" and i == n - 1):
            fixed[i] = {"Mark": 4.2, "Section": 1.8, "App": 1.7}.get(h, 1.2)
        if h == "Program" and any("![" in r[i] for r in body if i < len(r)):
            fixed[i] = 5.0
    rest = CONTENT_CM - sum(fixed.values())
    tot = sum(l for i, l in enumerate(lens) if i not in fixed)
    widths = [fixed.get(i, rest * lens[i] / tot) for i in range(n)]
    t.autofit = False
    for row in t.rows:
        for c, w in zip(row.cells, widths):
            c.width = Cm(w)
    for row in t.rows:
        for c in row.cells:
            for p in c.paragraphs:
                p.paragraph_format.space_after = Pt(0)
                for r in p.runs:
                    r.font.size = Pt(9.5)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)


def picture(doc, path, caption):
    w, h = Image.open(path).size
    if h / w > 1.15:                    # tall: receipts / slips
        width = 8.5
    elif w >= 1300:
        width = CONTENT_CM
    else:
        width = max(7.5, min(CONTENT_CM, CONTENT_CM * w / 1300))
    doc.add_picture(str(path), width=Cm(width))
    p = doc.paragraphs[-1]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.keep_with_next = True
    cap = doc.add_paragraph(); cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = cap.add_run(caption); r.italic = True; r.font.size = Pt(8.5); r.font.color.rgb = GREY


def build():
    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Cm(21.0), Cm(29.7)
    sec.left_margin = sec.right_margin = Cm(2.0)
    sec.top_margin = Cm(1.7); sec.bottom_margin = Cm(1.6)
    st = doc.styles["Normal"]
    st.font.name = "Segoe UI"; st.font.size = Pt(10)
    st.element.rPr.rFonts.set(qn("w:eastAsia"), "Segoe UI")
    st.paragraph_format.space_after = Pt(4)
    for name, size, color in (("Heading 1", 22, NAVY), ("Heading 2", 16, NAVY), ("Heading 3", 12.5, DARK)):
        h = doc.styles[name]
        h.font.name = "Segoe UI Semibold"; h.font.size = Pt(size); h.font.color.rgb = color; h.font.bold = True
        h.element.rPr.rFonts.set(qn("w:eastAsia"), "Segoe UI Semibold")
        h.paragraph_format.space_before = Pt(10); h.paragraph_format.space_after = Pt(4)
        h.paragraph_format.keep_with_next = True

    fp = sec.footer.paragraphs[0]; fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    fp.add_run("XEMS & POS v4.48 — Operations Manual   ·   Page ")
    field(fp.add_run(), "PAGE")
    for r in fp.runs:
        r.font.size = Pt(8); r.font.color.rgb = GREY

    lines = MD.read_text(encoding="utf-8").splitlines()
    i, cover_done = 0, False
    while i < len(lines):
        s = lines[i].strip()
        if not cover_done and s.startswith("# "):
            cover_done = True
            for _ in range(4):
                doc.add_paragraph()
            p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run("Xventures Enterprise\nManagement System\n(XEMS)\n& Point of Sale v4.48"); r.bold = True
            r.font.size = Pt(28); r.font.color.rgb = NAVY
            p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run("Operations Manual"); r.font.size = Pt(20); r.font.color.rgb = BLUE
            doc.add_paragraph()
            doc.add_picture(str(ROOT / "images" / "flow_system.png"), width=Cm(16.5))
            doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
            doc.add_paragraph()
            p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run("Xventures Technologies\nXEMS (Accounting System) · POS – ACCTG – LTS v4.48 · "
                          "Xventures Printer Service")
            r.font.size = Pt(11); r.font.color.rgb = GREY
            i += 1
            while i < len(lines) and not lines[i].startswith("---"):
                i += 1
            page_break(doc)
            p = doc.add_paragraph(); r = p.add_run("Contents"); r.bold = True; r.font.size = Pt(20); r.font.color.rgb = NAVY
            field(doc.add_paragraph().add_run(), 'TOC \\o "1-2" \\h \\z \\u')
            page_break(doc)
            i += 1
            continue
        if s == "---" or not s:
            i += 1; continue
        if s.startswith("# "):
            page_break(doc)
            for _ in range(6):
                doc.add_paragraph()
            ico = {"Part A": "xems", "Part B": "pos", "Part C": "printer"}.get(s[2:8])
            if ico:
                doc.add_picture(str(ROOT / "images" / f"icon_{ico}.png"), width=Cm(3.2))
                doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
            title, tail = s[2:], None
            if title.endswith(" (Accounting System)"):
                title, tail = title[:-len(" (Accounting System)")], "(Accounting System)"
            h = doc.add_heading(title, level=1); h.alignment = WD_ALIGN_PARAGRAPH.CENTER
            if tail:   # own line after "System"
                h.add_run().add_break(); h.add_run(tail)
            for r in h.runs:
                r.font.size = Pt(30)
            i += 1
            continue
        if s.startswith("## "):
            title = s[3:]
            if not title.startswith("How to read"):
                page_break(doc)
            doc.add_heading(title, level=2)
        elif s.startswith("### "):
            doc.add_heading(s[4:], level=3)
        elif s.startswith("#### "):
            h = doc.add_heading(s[5:], level=4)
            for r in h.runs:
                r.font.size = Pt(11); r.font.color.rgb = BLUE; r.italic = False
        elif s.startswith("!["):
            m = re.match(r"!\[(.*?)\]\((.*?)\)", s)
            picture(doc, ROOT / m.group(2), m.group(1))
        elif s.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-{2,}:?", c) for c in cells):
                    rows.append(cells)
                i += 1
            table(doc, rows)
            continue
        elif s.startswith(">"):
            block = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                t = lines[i].strip()[1:].strip()
                if t:
                    block.append(t)
                i += 1
            for t in block:
                p = doc.add_paragraph()
                caution = "CAUTION" in t
                shade(p, "FEF2F2" if caution else "EFF6FF")
                left_bar(p, "DC2626" if caution else "2563EB")
                p.paragraph_format.left_indent = Cm(0.3)
                runs(p, t)
            continue
        elif re.match(r"^\d+\. ", s):
            num, rest = s.split(". ", 1)
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(0.9); p.paragraph_format.first_line_indent = Cm(-0.6)
            p.paragraph_format.space_after = Pt(3)
            r = p.add_run(f"{num}.\t"); r.bold = True; r.font.color.rgb = BLUE
            runs(p, rest)
        elif s.startswith("- "):
            p = doc.add_paragraph(style="List Bullet"); runs(p, s[2:])
        elif s.startswith("**In brief:**"):
            p = doc.add_paragraph()
            shade(p, "F1F5F9")
            left_bar(p, "1E3A8A")
            p.paragraph_format.left_indent = Cm(0.3)
            p.paragraph_format.space_after = Pt(8)
            runs(p, s, color=RGBColor(0x1E, 0x29, 0x3B))
        elif s.startswith("*") and s.endswith("*") and not s.startswith("**"):
            p = doc.add_paragraph(); runs(p, s, color=GREY, size=9)
        else:
            p = doc.add_paragraph(); runs(p, s)
            nxt = next((l.strip() for l in lines[i + 1:] if l.strip()), "")
            if nxt.startswith("!["):          # keep an image's description with the image
                p.paragraph_format.keep_with_next = True
        i += 1
    doc.save(OUT)
    print("saved", OUT)


if __name__ == "__main__":
    build()
