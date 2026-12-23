#!/usr/bin/env python3
"""Build the SE&M CIE-2 Memory Book.

  python3 build.py               -> out/SEM_SEE_Answer_Book.pdf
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
LABEL = 'SEE Answer Book'
TITLE = 'Software Engineering & Modelling (CS51) — SEE Answer Book: Repeated Questions 2024–2026'

# topic file, unit class, unit number, short title, repeat class, repeat label
TOPICS = [
    ('s01', 'u1', 1, 'Principles of agile methods', 'p3', 'Asked 3×'),
    ('s02', 'u1', 1, 'Scrum process', 'p3', 'Asked 3×'),
    ('s03', 'u1', 1, 'Waterfall model', 'p3', 'Asked 3×'),
    ('s04', 'u1', 1, 'Software engineering: definition, importance, attributes', 'p3', 'Asked 3×'),
    ('s05', 'u1', 1, 'Incremental development model', 'p2', 'Asked 2×'),
    ('s06', 'u1', 1, 'Code of ethics and ethical responsibilities', 'p2', 'Asked 2×'),
    ('s07', 'u2', 2, 'Functional and non-functional requirements', 'p3', 'Asked 3×'),
    ('s08', 'u2', 2, 'Requirements engineering process (spiral)', 'p3', 'Asked 3×'),
    ('s09', 'u2', 2, 'Requirements validation', 'p3', 'Asked 3×'),
    ('s10', 'u2', 2, 'SRS document (IEEE structure)', 'p3', 'Asked 3×'),
    ('s11', 'u2', 2, 'Use case and sequence diagrams', 'p2', 'Asked 2×'),
    ('s12', 'u2', 2, 'Translating the requirements model into design', 'p2', 'Asked 2×'),
    ('s13', 'u3', 3, 'Architectural views (4+1)', 'p3', 'Asked 3×'),
    ('s14', 'u3', 3, 'Architectural patterns', 'p2', 'Asked 2×'),
    ('s15', 'u3', 3, 'Software reuse levels', 'p2', 'Asked 2×'),
    ('s16', 'u3', 3, 'Design patterns', 'p2', 'Asked 2×'),
    ('s17', 'u3', 3, 'Object-oriented design using UML', 'p2', 'Asked 2×'),
    ('s18', 'u4', 4, 'Test-driven development', 'p3', 'Asked 3×'),
    ('s19', 'u4', 4, 'Legacy systems', 'p3', 'Asked 3×'),
    ('s20', 'u4', 4, 'Types of software maintenance', 'p2', 'Asked 2×'),
    ('s21', 'u4', 4, 'Acceptance testing', 'p2', 'Asked 2×'),
    ('s22', 'u4', 4, 'Component and interface testing', 'p2', 'Asked 2×'),
    ('s23', 'u5', 5, 'Risk management', 'p3', 'Asked 3×'),
    ('s24', 'u5', 5, 'Reviews and inspections', 'p3', 'Asked 3×'),
    ('s25', 'u5', 5, 'Software pricing and quality attributes', 'p2', 'Asked 2×'),
]
UNITS = {1: ('u1', 'Introduction, processes and agile'), 2: ('u2', 'Requirements, modelling and design'),
         3: ('u3', 'Architecture, design and implementation'), 4: ('u4', 'Testing and evolution'),
         5: ('u5', 'Project and quality management')}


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

    base = os.path.join(OUT, 'SEM_SEE_Answer_Book')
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
    for un in (1, 2, 3, 4, 5):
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
    w.add_metadata({'/Title': TITLE, '/Subject': 'SEE repeated questions 2024-2026, all five units'})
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
