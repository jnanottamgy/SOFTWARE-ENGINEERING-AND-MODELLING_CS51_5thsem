#!/usr/bin/env python3
"""Build the SE&M CIE-2 Memory Book.

  python3 build.py               -> out/SEM_CIE2_Memory_Book.pdf
  python3 build.py --only t07    -> preview/t07.pdf + preview/t07/sheet-NN.png (two pages per sheet)
"""
import html as H
import os
import re
import subprocess
import sys

from pypdf import PdfReader, PdfWriter

ROOT = os.path.dirname(os.path.abspath(__file__))
FRAG = os.path.join(ROOT, 'fragments')
OUT = os.path.join(ROOT, 'out')
CSS = open(os.path.join(ROOT, 'styles.css'), encoding='utf-8').read()
LABEL = 'CIE-2 Memory Book'
TITLE = 'Software Engineering & Modelling (CS51) — CIE-2 Memory Book'

# topic file, unit class, unit number, short title, priority class, priority label
TOPICS = [
    ('t01', 'u3', 3, 'Architectural patterns', 'p3', '★★★ Must do'),
    ('t02', 'u3', 3, 'Design patterns', 'p2', '★★ High'),
    ('t03', 'u3', 3, 'Software reuse', 'p1', '★ Quick win'),
    ('t04', 'u4', 4, 'Test-driven development (TDD)', 'p3', '★★★ Must do'),
    ('t05', 'u4', 4, 'Legacy systems', 'p3', '★★★ Must do'),
    ('t06', 'u4', 4, 'Refactoring', 'p2', '★★ High'),
    ('t07', 'u5', 5, 'Risk management', 'p3', '★★★ Must do'),
    ('t08', 'u5', 5, 'Software pricing', 'p2', '★★ High'),
    ('t09', 'u5', 5, 'Types of people and motivation', 'p1', '★ Quick win'),
    ('t10', 'u5', 5, 'Teamwork', 'p1', '★ Quick win'),
    ('t11', 'u0', 5, 'Software quality', 'out', 'Outside CIE-2'),
]
UNITS = {3: ('u3', 'Design: patterns & reuse'), 4: ('u4', 'Testing & evolution'), 5: ('u5', 'Project management')}


def read(name):
    p = os.path.join(FRAG, name + '.html')
    return open(p, encoding='utf-8').read() if os.path.exists(p) else ''


# U+23F1 (stopwatch) only exists in FreeSerif here, which embeds as a Type 3 font: draw it instead.
CLOCK = ('<svg viewBox="0 0 12 12" width="8.5" height="8.5" style="display:inline-block;vertical-align:-0.5pt">'
         '<circle cx="6" cy="6.6" r="4.6" fill="none" stroke="currentColor" stroke-width="1.5"/>'
         '<path d="M6 4.2V6.8L7.8 7.8M4.6 1H7.4" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round"/></svg>')


def page(body, title=TITLE):
    body = body.replace('⏱', CLOCK)
    return ('<!doctype html><html lang="en"><head><meta charset="utf-8">'
            f'<title>{H.escape(title)}</title><style>{CSS}</style></head><body>{body}</body></html>')


def render(html_text, out_pdf, cover=False):
    tmp = out_pdf[:-4] + '.html'
    with open(tmp, 'w', encoding='utf-8') as f:
        f.write(html_text)
    cmd = ['node', os.path.join(ROOT, 'render.cjs'), tmp, out_pdf, f'--label={LABEL}'] + (['--cover'] if cover else [])
    subprocess.run(cmd, check=True)
    os.remove(tmp)


def strip_tags(s):
    s = re.sub(r'<span class="pmark">.*?</span>', '', s, flags=re.S)
    s = re.sub(r'<[^>]+>', '', s)
    return re.sub(r'\s+', ' ', H.unescape(s)).strip()


def add_markers(frag):
    """Invisible '@@id@@' text after every element carrying an id, so pass 1 can locate pages."""
    return re.sub(r'(<(h1|h2|section|div|figure)\b[^>]*\bid="([^"]+)"[^>]*>)',
                  lambda m: m.group(1) + f'<span class="pmark">@@{m.group(3)}@@</span>', frag)


def find_pages(pdf):
    txt = subprocess.run(['pdftotext', '-layout', pdf, '-'], capture_output=True, text=True, check=True).stdout
    pages = {}
    for i, ptxt in enumerate(txt.split('\f'), 1):
        for hid in re.findall(r'@@([A-Za-z0-9_.-]+)@@', ptxt):
            pages.setdefault(hid, i)
    r = PdfReader(pdf)
    for k, v in r.named_destinations.items():
        pages[k.lstrip('/')] = r.get_destination_page_number(v) + 1
    return pages


def fill_pages(html_text, pages):
    """Replace {{pg:id}} placeholders with page numbers ('00' when unknown, same width)."""
    return re.sub(r'\{\{pg:([A-Za-z0-9_.-]+)\}\}', lambda m: str(pages.get(m.group(1), '00')), html_text)


def sheets(pdf, outdir, dpi=62):
    from PIL import Image
    os.makedirs(outdir, exist_ok=True)
    for f in os.listdir(outdir):
        os.remove(os.path.join(outdir, f))
    subprocess.run(['pdftoppm', '-r', str(dpi), '-png', pdf, os.path.join(outdir, 'p')], check=True)
    ps = sorted(f for f in os.listdir(outdir) if f.startswith('p-'))
    n = 0
    for i in range(0, len(ps), 2):
        ims = [Image.open(os.path.join(outdir, f)) for f in ps[i:i + 2]]
        w = sum(im.width for im in ims) + 12 * (len(ims) - 1)
        h = max(im.height for im in ims)
        sheet = Image.new('RGB', (w, h), (120, 120, 120))
        x = 0
        for im in ims:
            sheet.paste(im, (x, 0)); x += im.width + 12
        n += 1
        sheet.save(os.path.join(outdir, f'sheet-{n:02d}.png'))
    for f in ps:
        os.remove(os.path.join(outdir, f))
    return n


def preview(name, dpi=62):
    os.makedirs(os.path.join(ROOT, 'preview'), exist_ok=True)
    frag = read(name)
    if not frag:
        sys.exit(f'fragments/{name}.html not found')
    out = os.path.join(ROOT, 'preview', name + '.pdf')
    render(page(frag), out, cover=(name == 'cover'))
    n = len(PdfReader(out).pages)
    s = sheets(out, os.path.join(ROOT, 'preview', name), dpi)
    print(f'{out}: {n} pages -> {s} sheets in preview/{name}/ (sheet-01.png = pages 1-2, sheet-02.png = pages 3-4, ...)')


def title_of(t):
    m = re.search(r'<h1\b[^>]*>(.*?)</h1>', read(t), flags=re.S)
    return strip_tags(m.group(1)) if m else t


def full():
    import gen  # generated pages: contents, memory map, recall test, flashcards
    os.makedirs(OUT, exist_ok=True)
    present = [t for t in TOPICS if read(t[0])]

    def assemble(pages, markers):
        mk = add_markers if markers else (lambda s: s)
        parts = [mk(fill_pages(gen.front(present), pages))]
        parts += [mk(gen.number_figures(read(t[0]), t[0])) for t in present]
        parts.append(mk(fill_pages(gen.back(present), pages)))
        return page('\n'.join(parts))

    base = os.path.join(OUT, 'SEM_CIE2_Memory_Book')
    render(assemble({}, True), base + '.pass1.pdf')
    pages = find_pages(base + '.pass1.pdf')
    render(assemble(pages, False), base + '.body.pdf')
    render(page(gen.cover(present)), base + '.cover.pdf', cover=True)

    w = PdfWriter()
    w.append(PdfReader(base + '.cover.pdf'), import_outline=False)
    off = len(w.pages)
    w.append(PdfReader(base + '.body.pdf'), import_outline=False)
    for hid, label in gen.FRONT_OUTLINE:
        if hid in pages:
            w.add_outline_item(label, off + pages[hid] - 1)
    for un in (3, 4, 5):
        ts = [t for t in present if t[2] == un]
        first = next((pages.get(t[0]) for t in ts if t[0] in pages), None)
        if first is None:
            continue
        node = w.add_outline_item(f'Unit {un}: {UNITS[un][1]}', off + first - 1, bold=True)
        for t in ts:
            if t[0] in pages:
                w.add_outline_item(f'{int(t[0][1:])}. {title_of(t[0])}', off + pages[t[0]] - 1, parent=node)
    for hid, label in gen.BACK_OUTLINE:
        if hid in pages:
            w.add_outline_item(label, off + pages[hid] - 1, bold=True)
    w.add_metadata({'/Title': TITLE, '/Subject': 'CIE-2: Unit 3 (from architectural patterns), Unit 4, Unit 5'})
    w.page_mode = '/UseOutlines'
    with open(base + '.pdf', 'wb') as f:
        w.write(f)
    for ext in ('.pass1.pdf', '.body.pdf', '.cover.pdf'):
        if os.path.exists(base + ext):
            os.remove(base + ext)
    print(f'{base}.pdf: {len(w.pages)} pages; {len(pages)} ids located')


if __name__ == '__main__':
    if len(sys.argv) >= 3 and sys.argv[1] == '--only':
        preview(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 62)
    else:
        full()
