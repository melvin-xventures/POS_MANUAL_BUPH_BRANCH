"""Convert XEMS_POS_Manual.md into a single self-contained HTML file (images embedded)."""
import base64
import re
from pathlib import Path
import markdown

ROOT = Path(__file__).resolve().parent.parent
MD = ROOT / "XEMS_POS_Manual.md"
OUT = ROOT / "XEMS_POS_Manual.html"

CSS = """
:root{--bg:#f8fafc;--paper:#ffffff;--ink:#0f172a;--muted:#64748b;--line:#e2e8f0;--acc:#2563eb;--navy:#1e3a8a;
--tip:#eff6ff;--tipbar:#2563eb;--warn:#fef2f2;--warnbar:#dc2626;--zebra:#f8fafc;--th:#1e3a8a;--thtext:#fff}
@media (prefers-color-scheme: dark){:root:not([data-theme="light"]){--bg:#0b1220;--paper:#111827;--ink:#e5e7eb;--muted:#94a3b8;
--line:#1f2937;--acc:#60a5fa;--navy:#93c5fd;--tip:#0c1a33;--tipbar:#3b82f6;--warn:#2a1215;--warnbar:#f87171;--zebra:#0f172a;--th:#1e3a8a;--thtext:#fff}}
:root[data-theme="dark"]{--bg:#0b1220;--paper:#111827;--ink:#e5e7eb;--muted:#94a3b8;--line:#1f2937;--acc:#60a5fa;--navy:#93c5fd;
--tip:#0c1a33;--tipbar:#3b82f6;--warn:#2a1215;--warnbar:#f87171;--zebra:#0f172a;--th:#1e3a8a;--thtext:#fff}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 "Segoe UI",system-ui,-apple-system,Roboto,Arial,sans-serif}
.layout{display:grid;grid-template-columns:290px minmax(0,1fr);max-width:1400px;margin:0 auto}
nav{position:sticky;top:0;height:100vh;overflow:auto;padding:24px 18px;border-right:1px solid var(--line);font-size:14px}
nav .brand{font-weight:700;color:var(--navy);margin-bottom:12px;line-height:1.3}
nav a{display:block;color:var(--ink);text-decoration:none;padding:3px 8px;border-radius:6px}
nav a:hover{background:var(--tip);color:var(--acc)}nav a.h1{font-weight:700;margin-top:12px;color:var(--navy)}
nav a.h3{padding-left:22px;color:var(--muted);font-size:13px}
main{padding:32px 48px 80px;min-width:0}
article{background:var(--paper);border:1px solid var(--line);border-radius:14px;padding:40px 48px;max-width:1040px}
h1{color:var(--navy);font-size:30px;line-height:1.25;margin:56px 0 8px;padding-top:24px;border-top:3px solid var(--acc)}
h1:first-child{margin-top:0;border:0;padding-top:0;font-size:34px}
h2{color:var(--navy);font-size:24px;margin:48px 0 10px;padding-bottom:6px;border-bottom:1px solid var(--line)}
h3{font-size:18px;margin:28px 0 8px}
p,li{max-width:80ch}a{color:var(--acc)}
figure{margin:18px 0 22px;text-align:center}
figure img{max-width:100%;height:auto;border:1px solid var(--line);border-radius:10px;box-shadow:0 2px 10px rgba(15,23,42,.08)}
figure img.tall{max-width:380px}
figcaption{color:var(--muted);font-size:13px;font-style:italic;margin-top:6px}
.tablewrap{overflow-x:auto;margin:10px 0 20px}
table{border-collapse:collapse;width:100%;font-size:14px}
th{background:var(--th);color:var(--thtext);text-align:left;padding:8px 10px;font-weight:600}
td{padding:7px 10px;border-bottom:1px solid var(--line);vertical-align:top}
tr:nth-child(even) td{background:var(--zebra)}
blockquote{margin:14px 0;padding:10px 16px;border-left:5px solid var(--tipbar);background:var(--tip);border-radius:0 10px 10px 0}
blockquote.warn{border-left-color:var(--warnbar);background:var(--warn)}
blockquote p{margin:4px 0}
.brief{max-width:none;margin:6px 0 18px;padding:10px 16px;background:var(--zebra);border:1px solid var(--line);
border-left:4px solid var(--navy);border-radius:0 10px 10px 0;font-size:15px}
code{font-family:Consolas,monospace;background:var(--tip);padding:1px 5px;border-radius:4px}
.top{position:fixed;right:20px;bottom:20px;background:var(--acc);color:#fff;border-radius:999px;padding:8px 14px;text-decoration:none;font-size:14px}
@media (max-width:900px){.layout{grid-template-columns:1fr}nav{position:static;height:auto;border-right:0;border-bottom:1px solid var(--line)}
main{padding:16px}article{padding:20px 16px;border-radius:10px}h1{font-size:24px}h1:first-child{font-size:26px}}
@media print{nav,.top{display:none}.layout{display:block}article{border:0;padding:0}main{padding:0}}
"""


def slug(t, seen):
    s = re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-") or "s"
    base, k = s, 2
    while s in seen:
        s = f"{base}-{k}"; k += 1
    seen.add(s)
    return s


def main():
    md = MD.read_text(encoding="utf-8")
    html = markdown.markdown(md, extensions=["tables"])
    # embed images, figures with captions
    from PIL import Image

    def fig(m):
        alt, src = m.group(1), m.group(2)
        p = ROOT / src
        w, h = Image.open(p).size
        data = base64.b64encode(p.read_bytes()).decode()
        cls = ' class="tall"' if h / w > 1.15 else ""
        return (f'<figure><img{cls} src="data:image/png;base64,{data}" alt="{alt}" loading="lazy" '
                f'width="{w}" height="{h}"><figcaption>{alt}</figcaption></figure>')
    html = re.sub(r'<p><img alt="([^"]*)" src="([^"]+)" ?/?></p>', fig, html)
    # inline icons left in table cells / text
    html = re.sub(r'<img alt="([^"]*)" src="(images/[^"]+)" ?/?>',
                  lambda m: (f'<img src="data:image/png;base64,{base64.b64encode((ROOT / m.group(2)).read_bytes()).decode()}" '
                             f'alt="{m.group(1)}" width="34" height="34" style="vertical-align:middle;margin:0 10px 0 0;'
                             f'border:0;box-shadow:none;display:inline">'), html)
    html = html.replace("<p><strong>In brief:</strong>", '<p class="brief"><strong>In brief:</strong>')
    html = re.sub(r"<table>",'<div class="tablewrap"><table>', html).replace("</table>", "</table></div>")
    html = re.sub(r"<blockquote>(.*?)</blockquote>",
                  lambda m: ('<blockquote class="warn">' if "CAUTION" in m.group(1) else "<blockquote>") + m.group(1)
                  + "</blockquote>", html, flags=re.S)
    # ids + nav
    seen, nav = set(), []

    def head(m):
        lvl, txt = m.group(1), m.group(2)
        plain = re.sub(r"<[^>]+>", "", txt)
        sid = slug(plain, seen)
        if lvl in ("1", "2", "3") and not plain.startswith("Xventures Enterprise Management System"):
            nav.append((lvl, sid, plain))
        ico = {"Part A": "xems", "Part B": "pos", "Part C": "printer"}.get(plain[:6]) if lvl == "1" else None
        if ico:
            b64 = base64.b64encode((ROOT / "images" / f"icon_{ico}.png").read_bytes()).decode()
            txt = (f'<img src="data:image/png;base64,{b64}" alt="" width="56" height="56" '
                   f'style="vertical-align:middle;margin-right:14px">') + txt
        if lvl == "1" and plain.startswith("Part A"):
            txt = txt.replace(" (Accounting System)", "<br>(Accounting System)")
        return f'<h{lvl} id="{sid}">{txt}</h{lvl}>'
    html = re.sub(r"<h([1-3])>(.*?)</h\1>", head, html)
    navh = "".join(
        f'<a class="h{"1" if l == "1" else ("2" if l == "2" else "3")}" href="#{s}">{t}</a>' for l, s, t in nav)
    page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>XEMS &amp; POS Manual</title><style>{CSS}</style></head><body>
<div class="layout"><nav><div class="brand">Xventures Enterprise Management System (Accounting System) &amp; POS v4.48<br><span style="font-weight:400;color:var(--muted)">Operations Manual</span></div>{navh}</nav>
<main><article>{html}</article></main></div><a class="top" href="#">↑ Top</a></body></html>"""
    OUT.write_text(page, encoding="utf-8")
    print("saved", OUT, round(OUT.stat().st_size / 1e6, 1), "MB")


if __name__ == "__main__":
    main()
