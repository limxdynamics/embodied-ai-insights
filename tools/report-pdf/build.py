"""Build print-ready PDFs of a monthly report.

Usage (from the repository root):
    python3 tools/report-pdf/build.py monthly-report/2026-11

Writes embodied-ai-insights-<month>.pdf (Chinese) and
embodied-ai-insights-<month>-en.pdf (English) into the report folder.
Needs: python3 with markdown and beautifulsoup4, Node.js with playwright,
and the Noto Sans CJK and Liberation Sans fonts.
"""
import markdown, re, sys, pathlib, subprocess, tempfile

def to_html(src, lang):
    md=src.read_text(encoding='utf-8')
    md=re.sub(r'(?m)^<sub>[^\n]*releases/download[^\n]*</sub>\n?','',md)  # the PDF link line itself
    md=re.sub(r'(?m)^( {2,3})([-*] |\d+\. )', lambda m: '    '+m.group(2), md)
    base=src.parent
    repo='https://github.com/limxdynamics/embodied-ai-insights/blob/main/monthly-report/'+base.name+'/'
    # cover image: first <p align=center><img ...></p>
    cover=re.search(r'<img src="(images/cover[^"]+)"',md).group(1)
    md=re.sub(r'<p align="center">\s*<img src="images/cover[^"]+"[^>]*>\s*</p>\s*','',md,count=1)
    md=re.sub(r'<p align="center">\s*<b>中文</b>.*?</p>\s*|<p align="center">\s*<a href="README.md">.*?</p>\s*','',md,flags=re.S)
    html=markdown.markdown(md,extensions=['tables','toc','sane_lists','attr_list'])
    # absolute links for relative md links
    html=re.sub(r'href="(?!https?:|#|mailto:)([^"]+)"',lambda m:f'href="{repo}{m.group(1)}"',html)
    html=re.sub(r'src="(images/[^"]+)"',lambda m:f'src="file://{(base/m.group(1)).resolve()}"',html)
    from bs4 import BeautifulSoup
    soup=BeautifulSoup(html,'html.parser')
    # group each heading with the block that follows it, and each image paragraph with its following caption/blockquote
    for h in soup.find_all(['h2','h3']):
        nxt=h.find_next_sibling()
        if nxt is None: continue
        w=soup.new_tag('div',attrs={'class':'keep'}); h.insert_before(w); w.append(h.extract()); w.append(nxt.extract())
    for img in soup.find_all('img'):
        p=img.parent if img.parent.name=='p' else img
        nxt=p.find_next_sibling()
        if nxt is not None and nxt.name in ('blockquote',) :
            w=soup.new_tag('div',attrs={'class':'keep'}); p.insert_before(w); w.append(p.extract()); w.append(nxt.extract())
    html=str(soup)
    title=re.search(r'<h1[^>]*>(.*?)</h1>',html).group(1)
    html=re.sub(r'<h1[^>]*>.*?</h1>','',html,count=1)
    font='"Noto Sans CJK SC","Noto Sans CJK TC",sans-serif' if lang=='zh' else '"Liberation Sans","DejaVu Sans","Noto Sans CJK SC",sans-serif'
    doc=f'''<!doctype html><html><head><meta charset="utf-8"><style>
    @page {{ size: A4; margin: 18mm 16mm 18mm 16mm; }}
    body {{ font-family:{font}; color:#14181D; font-size:10.5pt; line-height:1.65; }}
    .cover {{ page-break-after: always; height: 250mm; display:flex; flex-direction:column; justify-content:center; }}
    .cover img {{ width:100%; border-radius:6px; }}
    .cover h1 {{ font-size:24pt; margin:14mm 0 4mm; }}
    .cover .meta {{ color:#4A5260; font-size:11pt; }}
    .cover .bar {{ width:28mm; height:3px; background:#D9342B; margin:6mm 0; }}
    h2 {{ font-size:15pt; border-left:4px solid #D9342B; padding-left:8px; margin:9mm 0 4mm; page-break-after: avoid; }}
    h3 {{ font-size:12pt; margin:6mm 0 2mm; page-break-after: avoid; }}
    p, li, blockquote, ul, ol {{ break-inside: avoid; }}\n.keep {{ break-inside: avoid; }}
    img {{ max-width:100%; max-height:205mm; width:auto; display:block; margin:3mm auto; page-break-inside: avoid; }}
    table {{ border-collapse:collapse; width:100%; font-size:9.5pt; margin:3mm 0; page-break-inside: avoid; }}
    th, td {{ border-bottom:1px solid #D3D0C8; padding:4px 6px; text-align:left; vertical-align:top; }}
    th {{ background:#F7F6F3; }}
    blockquote {{ margin:3mm 0; padding:2mm 4mm; background:#F7F6F3; border-left:3px solid #D3D0C8; color:#4A5260; font-size:9.5pt; }}
    a {{ color:#B3261E; text-decoration:none; }}
    sub {{ font-size:9pt; color:#4A5260; }}
    code {{ font-size:9pt; background:#F1F0ED; padding:0 3px; border-radius:3px; }}
    </style></head><body>
    <div class="cover"><img src="file://{(base/cover).resolve()}"><h1>{title.replace(' · ','<br>')}</h1><div class="bar"></div>
    <div class="meta">{'LimX Dynamics 开源团队' if lang=='zh' else 'LimX Dynamics Open Source Team'} · github.com/limxdynamics/embodied-ai-insights</div></div>
    {html}</body></html>'''
    return doc

HERE = pathlib.Path(__file__).resolve().parent

def main():
    folder = pathlib.Path(sys.argv[1]).resolve()
    month = folder.name
    y, m = month.split("-")
    months = ["January","February","March","April","May","June","July","August","September","October","November","December"]
    jobs = [("README.md", "zh", f"embodied-ai-insights-{month}.pdf", f"具身智能开源观察 · {y} 年 {int(m)} 月 · LimX Dynamics"),
            ("README_en.md", "en", f"embodied-ai-insights-{month}-en.pdf", f"Embodied AI Open-Source Watch · {months[int(m)-1]} {y} · LimX Dynamics")]
    for name, lang, pdf, footer in jobs:
        src = folder / name
        if not src.exists():
            continue
        with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as f:
            f.write(to_html(src, lang))
        subprocess.run(["node", str(HERE / "render.js"), f.name, str(folder / pdf), footer], check=True)
        print("wrote", folder / pdf)

if __name__ == "__main__":
    main()
