#!/usr/bin/env python3
"""Clean reading edition of the SEE answers: questions, answers and diagrams only, book spacing.

  python3 clean_book.py            -> out/SEM_SEE_Answers_Clean.pdf
  python3 clean_book.py --only s03 -> preview/clean-s03.pdf + sheets
"""
import html as H
import os
import re
import sys

from pypdf import PdfReader, PdfWriter

import build
import gen

build.LABEL = 'SEE Answers'
TITLE = 'Software Engineering & Modelling (CS51) — SEE Answers 2024–2026'

CLEAN_CSS = '''
/* ---------- clean reading edition ---------- */
body { font-size: 10.7pt; line-height: 1.72; padding: 0 5mm; }
p { margin: 0 0 8.5pt; }
ul, ol { margin: 0 0 10pt; padding-left: 17pt; }
li { margin: 0 0 4.5pt; }
h2 { font-size: 14pt; margin: 22pt 0 9pt; color: var(--u-dark); display: block; }
h2::before { display: none; }
h3 { font-size: 11.8pt; margin: 16pt 0 6pt; }
h4 { font-size: 10.6pt; margin: 12pt 0 5pt; }

/* things that are not answer text */
.hook, .mmap, .think, .write, .trap, .recall, .mk, h2 .cnt, h3 .cnt, figcaption .draw,
.th-chips, .th-q, .th-num, .hook-note { display: none !important; }

/* topic header: plain title */
.th { display: block; background: none; color: var(--ink); border-radius: 0; padding: 0 0 10pt; margin: 0 0 14pt;
      border-bottom: 2px solid var(--u); }
.th::after { display: none; }
.th h1 { color: var(--u-dark); font-size: 22pt; margin: 2pt 0 0; letter-spacing: -.01em; }
.eyebrow { font-size: 8.4pt; font-weight: 800; letter-spacing: .14em; text-transform: uppercase; color: var(--u); }
.unit-banner { font-family: "Jakarta", sans-serif; font-weight: 800; font-size: 11pt; color: #fff; background: var(--u);
               border-radius: 8pt; padding: 7pt 12pt; margin: 0 0 16pt; }
.unit-banner span { font-weight: 600; opacity: .85; margin-left: 6pt; }

/* the questions asked, as quiet lines */
table.asked { border: 0; border-radius: 0; margin: 0 0 16pt; font-size: 9.4pt; line-height: 1.5; }
table.asked thead { display: none; }
table.asked td { border: 0 !important; background: none !important; padding: 2pt 6pt 2pt 0; color: var(--ink-2); }
table.asked td.yr { color: var(--u-dark); width: 19%; }
table.asked td.m { text-align: right; width: 10%; }
table.asked td.m b { background: none; color: var(--ink-2); padding: 0; font-weight: 700; }
table.asked td.m b::after { content: " marks"; font-weight: 500; }

/* boxes become plain text */
.def, .adv, .dis, .eg, .note { background: none !important; border: 0 !important; border-radius: 0 !important;
  padding: 0 !important; margin: 0 0 11pt !important; }
.def { border-left: 2.5pt solid var(--u) !important; padding-left: 11pt !important; }
.def::before { display: none !important; }
.def p:first-of-type { font-size: inherit; }
.def b { color: inherit; }
.adv::before, .dis::before, .eg::before, .note::before {
  font-size: 10.6pt !important; letter-spacing: 0 !important; text-transform: none !important; font-weight: 700 !important;
  color: var(--ink) !important; margin-bottom: 3pt !important; }
.adv::before { content: "Advantages"; } .dis::before { content: "Disadvantages"; } .eg::before { content: "Example"; }
.note { font-style: italic; color: var(--ink-2); }
.pc { display: block; margin: 0; }
.pc > .adv, .pc > .dis { margin: 0 0 11pt !important; }
.adv ul, .dis ul { padding-left: 17pt; }
.adv li::marker, .dis li::marker { content: "•  "; color: var(--u); font-weight: 700; }
.kw { background: none !important; font-weight: 700; padding: 0; }
.ml { color: inherit !important; font-size: inherit !important; font-weight: inherit !important; }

/* tables: neutral */
table { font-size: 9.6pt; line-height: 1.5; margin: 6pt 0 14pt; }
th { background: #eef1f6; color: var(--ink); }
th + th { border-left-color: var(--line); }
td { padding: 5pt 8pt; } th { padding: 5pt 8pt; }
td.rh { background: none !important; color: var(--ink); }
td.g, td.r, td.a { background: none !important; }
tbody tr:nth-child(even) td { background: none; }

/* figures */
figure.fig { margin: 14pt 0 16pt; }
figure.fig .canvas { background: #fff; border: 1px solid #edf0f4; padding: 10pt; }
figure.fig figcaption { font-size: 9pt; margin-top: 6pt; }
figure.fig figcaption b { color: var(--ink); }

/* steps: plain numbers */
ol.steps > li { padding-left: 24pt; margin-bottom: 6pt; }
ol.steps > li::before { background: none; color: var(--u-dark); border: 1.5px solid var(--u); }

/* title page and contents */
.tp { height: 255mm; display: flex; flex-direction: column; justify-content: center; }
.tp .k { font-size: 9pt; font-weight: 800; letter-spacing: .18em; text-transform: uppercase; color: #4338ca; }
.tp h1 { font-family: "Jakarta", sans-serif; font-size: 36pt; line-height: 1.08; font-weight: 800; color: #1f2a5c; margin: 8pt 0 10pt; letter-spacing: -.015em; }
.tp .s { font-size: 12.5pt; color: var(--ink-2); max-width: 125mm; }
.tp .units { margin-top: 18mm; border-top: 1px solid var(--line); }
.tp .units div { display: flex; gap: 12pt; padding: 7pt 0; border-bottom: 1px solid var(--line); font-size: 10.5pt; }
.tp .units b { width: 50pt; color: var(--u); }
.ct h1 { font-family: "Jakarta", sans-serif; font-size: 22pt; color: #1f2a5c; margin: 0 0 12pt; }
.ct a { color: inherit; text-decoration: none; display: block; }
.ct .cu { font-family: "Jakarta", sans-serif; font-weight: 800; font-size: 10.5pt; color: var(--u); margin: 11pt 0 3pt;
          letter-spacing: .02em; }
.ct .cr { display: flex; align-items: baseline; gap: 6pt; padding: 2.4pt 0; font-size: 10pt; }
.ct .cr .n { width: 16pt; color: var(--u); font-weight: 700; }
.ct .cr .dots { flex: 1; border-bottom: 1.2px dotted #c4c9d4; transform: translateY(-3pt); }
.ct .cr .pg { font-weight: 600; min-width: 18pt; text-align: right; font-variant-numeric: tabular-nums; }
'''


def page(body):
    return ('<!doctype html><html lang="en"><head><meta charset="utf-8">'
            f'<title>{H.escape(TITLE)}</title><style>{build.CSS}{CLEAN_CSS}</style></head><body>'
            f'{body.replace("⏱", "")}</body></html>')


def strip_hook_refs(frag, tid):
    """Drop "(My Dog Eats Apples)"-style mentions of hook sentences from the running text."""
    for _, sent, _, _ in gen.hooks(tid):
        words = build.strip_tags(sent).split()
        if len(words) < 2:
            continue
        gap = r'(?:\s|<[^>]+>)*'
        pat = r'\s*\(' + gap + gap.join(re.escape(w) for w in words) + gap + r'\)'
        frag = re.sub(pat, '', frag)
    return frag


def clean_topic(t, first_in_unit):
    tid, ucls, un, short, _, _ = t
    frag = strip_hook_refs(build.read(tid), tid)
    eyebrow = f'<div class="eyebrow">Unit {un} · Question {int(tid[1:])}</div>'
    frag = frag.replace('<div class="th-main">', '<div class="th-main">' + eyebrow, 1)
    if first_in_unit:
        banner = f'<div class="unit-banner">Unit {un}<span>{H.escape(build.UNITS[un][1])}</span></div>'
        frag = re.sub(r'(<section class="topic[^"]*"[^>]*>)', lambda m: m.group(1) + banner, frag, count=1)
    return frag


def front(present, pages):
    units = ''.join(f'<div class="{build.UNITS[u][0]}"><b>Unit {u}</b>{H.escape(build.UNITS[u][1])}</div>' for u in (1, 2, 3, 4, 5))
    rows = []
    for u in (1, 2, 3, 4, 5):
        ts = [t for t in present if t[2] == u]
        if not ts:
            continue
        rows.append(f'<div class="{build.UNITS[u][0]}"><div class="cu">UNIT {u} · {H.escape(build.UNITS[u][1])}</div>')
        for t in ts:
            title = re.sub(r'\s+', ' ', build.title_of(t[0]))
            rows.append(f'<a href="#{t[0]}"><div class="cr"><span class="n">{int(t[0][1:])}</span><span>{H.escape(title)}</span>'
                        f'<span class="dots"></span><span class="pg">{pages.get(t[0], "00")}</span></div></a>')
        rows.append('</div>')
    return (f'<section class="tp" id="front-title"><div class="k">Software Engineering &amp; Modelling · CS51 / 23CS51</div>'
            f'<h1>SEE Answers<br>2024 – 2026</h1><div class="s">Answers and diagrams for the {len(present)} questions repeated in the last three '
            f'SEE papers, unit by unit.</div><div class="units">{units}</div></section>'
            f'<section class="ct pagebreak" id="front-contents"><h1>Contents</h1>{"".join(rows)}</section>')


def body(present, pages, markers):
    mk = build.add_markers if markers else (lambda s: s)
    parts = [mk(front(present, pages))]
    seen = set()
    for t in present:
        parts.append(mk(clean_topic(t, t[2] not in seen)))
        seen.add(t[2])
    return page('\n'.join(parts))


def main():
    present = [t for t in build.TOPICS if build.read(t[0])]
    if len(sys.argv) >= 3 and sys.argv[1] == '--only':
        t = next(t for t in present if t[0] == sys.argv[2])
        out = os.path.join(build.ROOT, 'preview', f'clean-{t[0]}.pdf')
        build.render(page(clean_topic(t, True)), out)
        print(out, len(PdfReader(out).pages), 'pages;', build.sheets(out, out[:-4], 70), 'sheets')
        return
    os.makedirs(build.OUT, exist_ok=True)
    base = os.path.join(build.OUT, 'SEM_SEE_Answers_Clean')
    build.render(body(present, {}, True), base + '.pass1.pdf')
    pages = build.find_pages(base + '.pass1.pdf')
    build.render(body(present, pages, False), base + '.body.pdf')
    w = PdfWriter()
    w.append(PdfReader(base + '.body.pdf'), import_outline=False)
    if 'front-contents' in pages:
        w.add_outline_item('Contents', pages['front-contents'] - 1)
    for u in (1, 2, 3, 4, 5):
        ts = [t for t in present if t[2] == u and t[0] in pages]
        if not ts:
            continue
        node = w.add_outline_item(f'Unit {u}: {build.UNITS[u][1]}', pages[ts[0][0]] - 1, bold=True)
        for t in ts:
            w.add_outline_item(f'{int(t[0][1:])}. {build.title_of(t[0])}', pages[t[0]] - 1, parent=node)
    w.add_metadata({'/Title': TITLE})
    w.page_mode = '/UseOutlines'
    with open(base + '.pdf', 'wb') as f:
        w.write(f)
    for ext in ('.pass1.pdf', '.body.pdf'):
        os.remove(base + ext)
    print(base + '.pdf', len(w.pages), 'pages')


if __name__ == '__main__':
    main()
