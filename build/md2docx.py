"""Convert POS_User_Manual.md (simple Markdown subset) into a styled .docx."""
import re
from pathlib import Path
from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, RGBColor, Cm, Inches

ROOT = Path(__file__).resolve().parent.parent
MD = ROOT / "POS_User_Manual.md"
OUT = ROOT / "POS_User_Manual.docx"

GREEN = RGBColor(0x1F, 0x7A, 0x1F)
DARK = RGBColor(0x1F, 0x29, 0x37)
CONTENT_W = Cm(17.0)


def shade(cell_or_par, hex_fill):
    el = cell_or_par._tc if hasattr(cell_or_par, "_tc") else cell_or_par._p
    pr = el.get_or_add_tcPr() if hasattr(cell_or_par, "_tc") else el.get_or_add_pPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hex_fill)
    pr.append(shd)


def par_border(p, color):
    pPr = p._p.get_or_add_pPr()
    b = OxmlElement("w:pBdr")
    left = OxmlElement("w:left")
    left.set(qn("w:val"), "single")
    left.set(qn("w:sz"), "24")
    left.set(qn("w:space"), "8")
    left.set(qn("w:color"), color)
    b.append(left)
    pPr.append(b)


def add_runs(p, text, base_bold=False, color=None):
    # **bold**, *italic*, `code`
    for tok in re.split(r"(\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`)", text):
        if not tok:
            continue
        if tok.startswith("**"):
            r = p.add_run(tok[2:-2]); r.bold = True
        elif tok.startswith("*"):
            r = p.add_run(tok[1:-1]); r.italic = True
        elif tok.startswith("`"):
            r = p.add_run(tok[1:-1]); r.font.name = "Consolas"
        else:
            r = p.add_run(tok)
        if base_bold:
            r.bold = True
        if color is not None:
            r.font.color.rgb = color


def add_toc(doc):
    p = doc.add_paragraph()
    r = p.add_run()
    for tag, txt in (("begin", None), (None, 'TOC \\o "1-2" \\h \\z \\u'), ("separate", None), ("end", None)):
        if tag:
            fc = OxmlElement("w:fldChar"); fc.set(qn("w:fldCharType"), tag); r._r.append(fc)
            if tag == "separate":
                t = OxmlElement("w:t"); t.text = "Right-click and choose Update Field to build the table of contents."; r._r.append(t)
        else:
            it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = txt; r._r.append(it)


def table(doc, rows):
    hdr, body = rows[0], rows[1:]
    t = doc.add_table(rows=1, cols=len(hdr))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, h in enumerate(hdr):
        c = t.rows[0].cells[i]
        c.text = ""
        add_runs(c.paragraphs[0], h, base_bold=True, color=RGBColor(255, 255, 255))
        shade(c, "1F7A1F")
    for ri, row in enumerate(body):
        cells = t.add_row().cells
        for i, v in enumerate(row[:len(hdr)]):
            cells[i].text = ""
            add_runs(cells[i].paragraphs[0], v)
            if ri % 2:
                shade(cells[i], "F1F5F9")
    n = len(hdr)
    if hdr[0] == "#":
        widths = {2: [1.2, 15.8], 3: [1.2, 4.6, 11.2], 4: [1.2, 4.2, 3.0, 8.6]}.get(n)
        if n == 4 and hdr[-1] == "Section":
            widths = [1.2, 4.4, 9.4, 2.0]
    elif n == 2:
        widths = [5.0, 12.0]
    elif n == 3:
        widths = [5.0, 5.0, 7.0]
    elif n == 4:
        widths = [4.0, 4.4, 6.6, 2.0]
    else:
        widths = None
    if widths:
        t.autofit = False
        for row in t.rows:
            for c, w in zip(row.cells, widths):
                c.width = Cm(w)
    for row in t.rows:
        for c in row.cells:
            for p in c.paragraphs:
                p.paragraph_format.space_after = Pt(1)
                for r in p.runs:
                    r.font.size = Pt(9.5)
    doc.add_paragraph()


def build():
    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Cm(21.0), Cm(29.7)
    sec.left_margin = sec.right_margin = Cm(2.0)
    sec.top_margin = sec.bottom_margin = Cm(1.8)

    st = doc.styles["Normal"]
    st.font.name = "Segoe UI"; st.font.size = Pt(10.5)
    st.element.rPr.rFonts.set(qn("w:eastAsia"), "Segoe UI")
    for name, size, color in (("Heading 1", 18, GREEN), ("Heading 2", 14, DARK), ("Heading 3", 12, DARK)):
        h = doc.styles[name]
        h.font.name = "Segoe UI Semibold"; h.font.size = Pt(size); h.font.color.rgb = color; h.font.bold = True

    # footer page number
    fp = sec.footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    fp.add_run("POS v4.48.168.11 User Manual  ·  Page ")
    r = fp.add_run()
    for tag, txt in (("begin", None), (None, "PAGE"), ("end", None)):
        if tag:
            fc = OxmlElement("w:fldChar"); fc.set(qn("w:fldCharType"), tag); r._r.append(fc)
        else:
            it = OxmlElement("w:instrText"); it.text = txt; r._r.append(it)
    for run in fp.runs:
        run.font.size = Pt(8); run.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)

    lines = MD.read_text(encoding="utf-8").splitlines()
    i = 0
    first_h1 = True
    while i < len(lines):
        ln = lines[i]
        s = ln.strip()
        if s.startswith("# ") and first_h1:
            # cover page
            first_h1 = False
            for _ in range(6):
                doc.add_paragraph()
            p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run("Point of Sale v4.48.168.11"); r.bold = True; r.font.size = Pt(30); r.font.color.rgb = GREEN
            p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run("User Manual"); r.font.size = Pt(24); r.font.color.rgb = DARK
            doc.add_paragraph()
            doc.add_picture(str(ROOT / "images" / "00_daily_workflow.png"), width=Cm(15))
            doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
            p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run("CES Hardware Depot Incorporated  ·  xVentures Technologies POS\nDecember 2026")
            r.font.size = Pt(12); r.font.color.rgb = RGBColor(0x47, 0x55, 0x69)
            # skip the subtitle lines that follow the title in the markdown
            i += 1
            while i < len(lines) and not lines[i].startswith("---"):
                i += 1
            doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
            p = doc.add_paragraph()
            r = p.add_run("Contents"); r.bold = True; r.font.size = Pt(18); r.font.color.rgb = GREEN
            add_toc(doc)
            doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
            i += 1
            continue
        if s == "---" or not s:
            i += 1
            continue
        if s.startswith("## "):
            title = s[3:]
            if not title.startswith("How to read") and doc.paragraphs and title[0].isdigit() and title.split(".")[0] not in ("1",):
                doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
            doc.add_heading(title, level=1)
        elif s.startswith("### "):
            doc.add_heading(s[4:], level=2)
        elif s.startswith("!["):
            m = re.match(r"!\[(.*?)\]\((.*?)\)", s)
            path = ROOT / m.group(2)
            from PIL import Image
            w, h = Image.open(path).size
            width = CONTENT_W if w >= 900 else Cm(max(8, 17.0 * w / 1100))
            if h / w > 0.9:
                width = Cm(12)
            doc.add_picture(str(path), width=width)
            doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
            cap = doc.add_paragraph(); cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r = cap.add_run(m.group(1)); r.italic = True; r.font.size = Pt(9); r.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)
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
                shade(p, "FEF2F2" if caution else "ECFDF5")
                par_border(p, "B91C1C" if caution else "15803D")
                p.paragraph_format.left_indent = Cm(0.3)
                add_runs(p, t)
            doc.add_paragraph()
            continue
        elif re.match(r"^\d+\. ", s):
            num, rest = s.split(". ", 1)
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(0.9)
            p.paragraph_format.first_line_indent = Cm(-0.6)
            p.paragraph_format.space_after = Pt(3)
            r = p.add_run(f"{num}.\t"); r.bold = True; r.font.color.rgb = GREEN
            add_runs(p, rest)
        elif s.startswith("- "):
            p = doc.add_paragraph(style="List Bullet")
            add_runs(p, s[2:])
        else:
            p = doc.add_paragraph()
            add_runs(p, s)
        i += 1
    doc.save(OUT)
    print("saved", OUT)


if __name__ == "__main__":
    build()
