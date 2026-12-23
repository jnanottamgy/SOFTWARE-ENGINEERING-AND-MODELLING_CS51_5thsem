"""Generated pages for the SEE Answer Book: cover, front matter, memory map, diagrams checklist, recall test.

Hooks are read from the topic fragments' .hook blocks, so the memory map always matches the answers.
Page numbers are written as {{pg:id}} and filled in by build.py after pass 1.
"""
import html as H
import re

import build

FRONT_OUTLINE = [('front-how', 'How this book works'), ('front-contents', 'Contents'),
                 ('front-map', 'Memory map: every hook')]
BACK_OUTLINE = [('back-draw', 'Diagrams checklist'), ('back-test', 'Recall test: fill in the blanks')]
UNIT_COL = {1: '#a5b4fc', 2: '#5eead4', 3: '#c4b5fd', 4: '#93c5fd', 5: '#fdba74'}
UNIT_SHORT = {1: 'Process & agile', 2: 'Requirements & modelling', 3: 'Architecture & design',
              4: 'Testing & evolution', 5: 'Project & quality mgmt'}


def topic(tid):
    return next(t for t in build.TOPICS if t[0] == tid)


def unit_topics(un, present):
    return [t for t in present if t[2] == un]


def hooks(tid):
    """[(what, sentence_html, [(letter, term)], is_main)] from the fragment's .hook blocks."""
    frag = build.read(tid)
    out = []
    parts = re.split(r'<div class="hook(?: sm)?"[^>]*>', frag)[1:]
    for p in parts:
        sent = re.search(r'<div class="hook-sent">(.*?)</div>', p, flags=re.S)
        if not sent:
            continue
        what = re.search(r'<span class="hook-what">(.*?)</span>', p[:sent.start()], flags=re.S)
        tag = re.search(r'<span class="hook-tag">(.*?)</span>', p[:sent.start()], flags=re.S)
        rest = p[sent.end():]
        nxt = re.search(r'<div class="hook-sent">', rest)
        if nxt:
            rest = rest[:nxt.start()]
        mp = re.search(r'<div class="hook-map">(.*?)</div>', rest, flags=re.S)
        keys = []
        if mp:
            for m in re.finditer(r'<span[^>]*>\s*<i>(.*?)</i>(.*?)</span>', mp.group(1), flags=re.S):
                keys.append((build.strip_tags(m.group(1)), build.strip_tags(m.group(2))))
        s_html = re.sub(r'<(?!/?b\b)[^>]+>', '', sent.group(1)).strip()
        out.append((build.strip_tags(what.group(1)) if what else '', s_html, keys,
                    bool(tag and 'main' in tag.group(1).lower())))
    return out


def main_hook(tid):
    hs = hooks(tid)
    for h in hs:
        if h[3]:
            return h
    return hs[0] if hs else None


def marks_of(tid):
    """Marks chips from the header: ['2024 · 8M', ...]."""
    return [build.strip_tags(m) for m in re.findall(r'<span class="mkc">(.*?)</span>', build.read(tid), flags=re.S)]


def n_hooks(present):
    return sum(len(hooks(t[0])) for t in present)


def n_diagrams(present):
    return sum(len(re.findall(r'<figure class="fig', build.read(t[0]))) for t in present)


COVER_CSS = '''<style>
  @page { size: A4; margin: 0; }
  body { margin: 0; }
  .cover { width: 210mm; height: 296.5mm; position: relative; overflow: hidden; background: #160d2e; color: #fff; }
  .cover .bg { position: absolute; inset: 0; }
  .cover .inner { position: absolute; left: 18mm; right: 18mm; top: 21mm; bottom: 16mm; display: flex; flex-direction: column; }
  .cover .eyebrow { display: flex; gap: 8pt; align-items: center; font-size: 8.5pt; letter-spacing: .2em; text-transform: uppercase; color: #f5c2e7; font-weight: 700; }
  .cover .eyebrow .pill { background: #db2777; color: #fff; padding: 3pt 9pt; border-radius: 20pt; letter-spacing: .12em; }
  .cover .title { font-family: "Jakarta", "InterWeb", sans-serif; font-size: 48pt; line-height: .98; font-weight: 800; margin: 12mm 0 0; letter-spacing: -.02em; }
  .cover .title .pk { color: #f472b6; }
  .cover .code { margin-top: 6mm; font-family: "Jakarta", sans-serif; font-size: 13pt; font-weight: 700; color: #fcd34d; letter-spacing: .04em; }
  .cover .lede { font-size: 12.3pt; color: #e9ddff; max-width: 112mm; line-height: 1.5; margin-top: 6mm; }
  .cover .lede b { color: #fff; }
  .cover .feat { display: flex; flex-wrap: wrap; gap: 6pt; margin-top: 7mm; max-width: 150mm; }
  .cover .feat span { font-size: 8.8pt; font-weight: 600; color: #f3e8ff; border: 1px solid rgba(255,255,255,.22); background: rgba(255,255,255,.06); padding: 4pt 10pt; border-radius: 20pt; }
  .cover .legend { margin-top: 6mm; margin-bottom: 7mm; display: flex; flex-wrap: wrap; gap: 5pt 12pt; font-size: 8.6pt; color: #e9ddff; }
  .cover .legend span { display: inline-flex; align-items: center; gap: 5pt; }
  .cover .legend i { width: 10pt; height: 10pt; border-radius: 3pt; display: inline-block; }
  .cover .sample { margin-top: auto; margin-bottom: 7mm; align-self: flex-start; background: rgba(255,255,255,.06); border: 1px solid rgba(244,114,182,.45); border-radius: 14pt; padding: 4mm 6mm 3.5mm; }
  .cover .sample .st { font-size: 7.6pt; font-weight: 800; letter-spacing: .16em; text-transform: uppercase; color: #f9a8d4; }
  .cover .sample .ss { font-family: "Jakarta", sans-serif; font-weight: 800; font-size: 22pt; margin: 2mm 0 2.5mm; color: #fff; }
  .cover .sample .ss b { color: #f472b6; }
  .cover .sample .sm { display: flex; align-items: center; gap: 5pt; font-size: 10pt; font-weight: 600; color: #f3e8ff; }
  .cover .sample .sm span:not(.ar) { background: rgba(255,255,255,.08); border: 1px solid rgba(255,255,255,.16); border-radius: 7pt; padding: 2pt 8pt; }
  .cover .sample .sm i { font-style: normal; font-weight: 800; color: #f472b6; }
  .cover .sample .sm .ar { color: #f9a8d4; }
  .cover .sample .sn { font-size: 8.4pt; color: #c9b8ef; margin-top: 2.5mm; }
  .cover .units { display: grid; grid-template-columns: repeat(3, 1fr); gap: 5mm; }
  .cover .u { background: rgba(255,255,255,.07); border: 1px solid rgba(255,255,255,.14); border-radius: 12pt; padding: 4.5mm 5mm 4mm; border-top: 4pt solid var(--c); }
  .cover .u .n { font-size: 7.6pt; font-weight: 800; letter-spacing: .16em; text-transform: uppercase; color: var(--c); }
  .cover .u .h { font-family: "Jakarta", sans-serif; font-size: 12pt; font-weight: 700; margin: 1.5mm 0 2mm; color: #fff; }
  .cover .u ul { list-style: none; padding: 0; margin: 0; font-size: 8.8pt; color: #ddd3fb; line-height: 1.45; }
  .cover .u li { margin: 0 0 1.5pt; padding-left: 9pt; position: relative; }
  .cover .u li::before { content: ""; position: absolute; left: 0; top: 5pt; width: 4pt; height: 4pt; border-radius: 50%; background: var(--c); }
  .cover .foot { margin-top: 6mm; display: flex; justify-content: space-between; align-items: flex-end; font-size: 8.4pt; color: #b9a8e0; line-height: 1.45; }
  .cover .foot b { color: #f3e8ff; font-weight: 600; }
</style>'''


def cover(present):
    n3 = sum(1 for t in present if t[4] == 'p3')
    cards = ''
    for un in (1, 2, 3, 4, 5):
        lis = ''.join(f'<li>{H.escape(t[3])}</li>' for t in unit_topics(un, present))
        cards += (f'<div class="u" style="--c:{UNIT_COL[un]}"><div class="n">Unit {un}</div>'
                  f'<div class="h">{UNIT_SHORT[un]}</div><ul>{lis}</ul></div>')
    marks = ''.join(f'<g transform="translate({560 + (i % 3) * 64} {150 + (i // 3) * 64}) rotate({(-5 + i * 3) % 9 - 4})">'
                    f'<rect x="0" y="0" width="54" height="54" rx="13" fill="{f}" stroke="{st}" stroke-width="2"/>'
                    f'<text x="27" y="35" font-family="Jakarta, sans-serif" font-weight="800" font-size="{fs}" text-anchor="middle" fill="#fff">{t}</text></g>'
                    for i, (t, f, st, fs) in enumerate([('6M', '#db2777', '#f472b6', 20), ('7M', '#2a1a4d', '#5b3f99', 20), ('8M', '#db2777', '#f472b6', 20),
                                                       ('10M', '#2a1a4d', '#5b3f99', 17), ('3×', '#db2777', '#f472b6', 22), ('2×', '#2a1a4d', '#5b3f99', 22)]))
    return COVER_CSS + ('<style>.cover .units { margin-top: auto !important; grid-template-columns: repeat(5, 1fr) !important; gap: 3mm !important; }'
                        ' .cover .u { padding: 3.5mm 3.5mm 3mm !important; } .cover .u .h { font-size: 10pt !important; }'
                        ' .cover .u ul { font-size: 7.6pt !important; } .cover .title { font-size: 46pt !important; }</style>') + f'''
<div class="cover">
  <svg class="bg" viewBox="0 0 794 1123" width="794" height="1123" xmlns="http://www.w3.org/2000/svg">
    <defs>
      <radialGradient id="cv-g1" cx="0.86" cy="0.15" r="0.55"><stop offset="0" stop-color="#db2777" stop-opacity=".5"/><stop offset="1" stop-color="#db2777" stop-opacity="0"/></radialGradient>
      <radialGradient id="cv-g2" cx="0.05" cy="0.8" r="0.55"><stop offset="0" stop-color="#4338ca" stop-opacity=".5"/><stop offset="1" stop-color="#4338ca" stop-opacity="0"/></radialGradient>
      <pattern id="cv-dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.1" fill="#ffffff" fill-opacity=".07"/></pattern>
    </defs>
    <rect width="794" height="1123" fill="url(#cv-g1)"/><rect width="794" height="1123" fill="url(#cv-g2)"/><rect width="794" height="1123" fill="url(#cv-dots)"/>
    {marks}
  </svg>
  <div class="inner">
    <div class="eyebrow"><span class="pill">SEE Answer Book</span><span>5th Semester · CS51 / 23CS51</span></div>
    <div class="title">Repeated<br>questions,<br><span class="pk">answered.</span></div>
    <div class="code">SOFTWARE ENGINEERING &amp; MODELLING · SEE 2024–2026</div>
    <div class="lede">Every topic repeated in the <b>2024, 2025 and 2026 SEE papers</b>, answered for <b>full marks</b>:
      each answer is <b>coded for the marks</b> it was asked for, every list has a <b>memory sentence</b>, and every diagram is drawn so you can <b>reproduce it fast</b>.</div>
    <div class="feat"><span>{len(present)} repeated topics</span><span>{n3} asked in all 3 papers</span><span>{n_hooks(present)} memory hooks</span>
      <span>{n_diagrams(present)} diagrams</span><span>Marks map for every answer</span><span>Unit-wise</span></div>
    <div class="legend">
      <span><i style="background:#0284c7"></i>Definition</span><span><i style="background:#ec4899"></i>Memory hook</span>
      <span><i style="background:#22c55e"></i>Advantages</span><span><i style="background:#ef4444"></i>Disadvantages · traps</span>
      <span><i style="background:#f59e0b"></i>Example</span><span><i style="background:#eab308"></i>Think of it like</span>
    </div>
    <div class="units">{cards}</div>
    <div class="foot">
      <div>Built from the <b>repeated-questions analysis (SEE 2024–2026)</b>, your class slides,<br><b>Sommerville, Software Engineering (10th ed)</b> and <b>Pressman</b>.</div>
      <div style="text-align:right">Companion to the<br><b>CIE-1 Guide and CIE-2 Memory Book</b></div>
    </div>
  </div>
</div>'''


def legend_box(cls, text, title=None):
    t = f' data-title="{title}"' if title else ''
    return f'<div class="{cls}"{t}><p>{text}</p></div>'


def contents(present):
    rows = []
    for un in (1, 2, 3, 4, 5):
        ts = unit_topics(un, present)
        if not ts:
            continue
        ucls, uname = build.UNITS[un]
        rows.append(f'<div class="{ucls}"><div class="tu"><span class="un">Unit {un}</span>{uname}'
                    f'<span style="margin-left:auto;font-size:7.6pt;font-family:InterWeb,sans-serif;font-weight:700;opacity:.85">Q{2*un-1} / Q{2*un}</span></div></div>')
        for t in ts:
            tid, cls, _, short, pcls, plabel = t
            mh = main_hook(tid)
            hk = build.strip_tags(mh[1]) if mh else ''
            mk = ' '.join(m.split('·')[-1].strip() for m in marks_of(tid))
            rows.append(f'<a href="#{tid}" class="{cls}"><div class="tr"><span class="n">{int(tid[1:])}</span>'
                        f'<span class="t">{H.escape(short)}</span><span class="h">“{H.escape(hk)}”</span>'
                        f'<span class="dots"></span><span class="pr" style="background:var(--u-soft);color:var(--u-dark)">{H.escape(mk)}</span>'
                        f'<span class="pr {pcls}">{plabel}</span><span class="pg">{{{{pg:{tid}}}}}</span></div></a>')
    rows.append('<div style="height:6pt"></div>')
    for hid, label in [('front-map', 'Memory map: every hook'), ('back-draw', 'Diagrams checklist'),
                       ('back-test', 'Recall test: fill in the blanks')]:
        rows.append(f'<a href="#{hid}"><div class="tx"><span>{label}</span><span class="dots"></span>'
                    f'<span class="pg" style="color:#1f2a5c">{{{{pg:{hid}}}}}</span></div></a>')
    return '\n'.join(rows)


def front(present):
    legend = ''.join([
        legend_box('def', '<b>Blue = definition.</b> Write this line word for word.', 'Definition'),
        legend_box('think', '<b>Yellow = think of it like</b>: an everyday picture.', 'Think of it like'),
        legend_box('adv', '<b>Green = advantages</b> and benefits.', '✓  Advantages'),
        legend_box('dis', '<b>Red = disadvantages</b>, problems and exam traps.', '✗  Disadvantages · traps'),
        legend_box('eg', '<b>Amber = example</b> you can quote in the answer.', 'Example'),
        legend_box('write', '<b>Slate = how to write it</b> for the marks asked.', '✎  Write it like this'),
    ])
    n3 = [t for t in present if t[4] == 'p3']
    return f'''
<section class="front u1" id="front-how">
  <h1 class="ft">How this book works</h1>
  <p class="lede">One topic = one complete SEE answer. Each topic lists exactly how it was asked in 2024, 2025 and 2026,
  and the answer is <b>coded for those marks</b>, so you know how much to write.</p>

  <div class="cols-2">
    <div>
      <h2>Marks coding</h2>
      <table class="asked"><thead><tr><th>Paper</th><th>Question asked</th><th>Marks</th></tr></thead><tbody>
        <tr><td class="yr">2026 · Q1(b)</td><td>The exact question from the paper</td><td class="m"><b>06</b></td></tr></tbody></table>
      <p style="font-size:9pt">Every heading carries its share of marks: <span class="mk">2M</span>. A white badge
      <span class="mk only">10M only</span> means "write this only for the bigger question".</p>
    </div>
    <div>
      <div class="mmap" style="margin-top:4pt">
        <div class="row"><span class="m">6M</span><div class="w">Definition, diagram, the main list.<small>The marks map at the top of each topic tells you exactly this.</small></div></div>
        <div class="row"><span class="m">10M</span><div class="w">Everything for 6M, plus the extra sections.</div></div>
      </div>
    </div>
  </div>

  <h2>Colour code</h2>
  <div class="hook sm" style="margin:4pt 0 8pt"><div class="hook-top"><span class="hook-tag">Hook</span>
    <span class="hook-what">Pink = memory hook. The first letters spell the list; pink letters in the text point back to it.</span></div>
    <div class="hook-sent"><b>I</b> <b>A</b>lways <b>P</b>lan <b>M</b>eticulously</div>
    <div class="hook-map"><span><i>I</i>Identification</span><span><i>A</i>Analysis</span><span><i>P</i>Planning</span><span><i>M</i>Monitoring</span></div></div>
  <div class="legend">{legend}</div>
  <p style="margin:5pt 0 0;font-size:9pt"><span class="kw">Yellow marker</span> = the keyword the examiner looks for.</p>

  <div class="cols-2" style="margin-top:4pt">
    <div>
      <h2>Exam plan</h2>
      <ol class="steps">
        <li>Questions come in pairs per unit (Q1/Q2 Unit 1 … Q9/Q10 Unit 5). Pick the question of each pair whose hooks you know best.</li>
        <li>Write the hook letters in the margin first. That is your list of points.</li>
        <li>Definition → diagram → one paragraph per hook letter → example. Match the marks map.</li>
      </ol>
    </div>
    <div>
      <h2>If you only have one day</h2>
      <p style="font-size:9.2pt">Do the <b>{len(n3)} topics asked in all three papers</b> first (red “Asked 3×” chips), then the “Asked 2×” ones.
      Read the memory map last thing at night and again in the morning.</p>
    </div>
  </div>
</section>

<section class="front u1 pagebreak" id="front-contents">
  <h1 class="ft">Contents</h1>
  <p class="lede" style="margin-bottom:2pt">Unit-wise. The pink line is the topic's main hook, then the marks it was asked for. Every row is a link.</p>
  <div class="toc">{contents(present)}</div>
</section>

{memory_map(present)}
'''


def memory_map(present):
    out = ['<section class="front u1 pagebreak" id="front-map"><h1 class="ft">Memory map</h1>'
           '<p class="lede" style="margin-bottom:2pt">Every hook in the book, unit-wise. Read it daily; it is also the answer key for the recall test.</p>']
    for un in (1, 2, 3, 4, 5):
        ts = unit_topics(un, present)
        if not ts:
            continue
        ucls, uname = build.UNITS[un]
        out.append(f'<div class="{ucls}"><div class="mm-head"><span class="un">Unit {un}</span>{uname}</div>')
        for t in ts:
            tid = t[0]
            for i, (what, sent, keys, _) in enumerate(hooks(tid)):
                label = (f'<a href="#{tid}">{int(tid[1:])}. {H.escape(t[3])}</a>'
                         f'<small>p. {{{{pg:{tid}}}}}</small>') if i == 0 else ''
                kh = ' · '.join(f'<i>{H.escape(l)}</i> {H.escape(k)}' for l, k in keys)
                out.append(f'<div class="mm {t[1]}"><div class="mt">{label}</div><div><div class="ms">{sent}'
                           f' <span style="font-family:InterWeb,sans-serif;font-size:7.6pt;font-weight:700;color:#be185d;'
                           f'letter-spacing:.04em">· {H.escape(what).upper()}</span></div>'
                           f'<div class="mkeys" style="display:block;font-size:8.3pt;color:#3a4152;line-height:1.4;margin-top:1pt">{kh}</div></div></div>')
        out.append('</div>')
    out.append('</section>')
    return '\n'.join(out)


def figures():
    """[(fig id, topic id, caption title)] for every figure whose caption has a Draw chip."""
    out = []
    for t in build.TOPICS:
        frag = build.read(t[0])
        k = 0
        for m in re.finditer(r'<figure class="fig"[^>]*>(.*?)</figure>', frag, flags=re.S):
            k += 1
            cap = re.search(r'<figcaption>(.*?)</figcaption>', m.group(1), flags=re.S)
            if not cap or 'class="draw"' not in cap.group(1):
                continue
            b = re.search(r'</span>\s*<b>(.*?)</b>', cap.group(1), flags=re.S)
            title = build.strip_tags(b.group(1)).rstrip('.') if b else build.strip_tags(cap.group(1))
            out.append((f'{t[0]}-fig{k}', t[0], title))
    return out


def number_figures(frag, tid):
    """Give each figure an id (tNN-figK) so the checklist can link to it."""
    k = 0

    def rep(m):
        nonlocal k
        k += 1
        return f'<figure class="fig" id="{tid}-fig{k}"'
    return re.sub(r'<figure class="fig"', rep, frag)



def back(present):
    pres = {t[0] for t in present}
    items = []
    for fid, tid, title in figures():
        if tid not in pres:
            continue
        items.append(f'<li class="{topic(tid)[1]}"><a href="#{fid}" style="color:inherit;text-decoration:none">'
                     f'<b>{H.escape(title)}</b></a><small>Topic {int(tid[1:])} · {H.escape(topic(tid)[3])} · p. {{{{pg:{fid}}}}}</small></li>')
    draw = (f'<section class="front u1 pagebreak" id="back-draw"><h1 class="ft">Diagrams checklist</h1>'
            f'<p class="lede">Draw each one from memory on rough paper, then tick it. A neat, labelled diagram is often worth '
            f'1–2 marks on its own. Click a name to jump to it.</p><ul class="check">{"".join(items)}</ul>'
            '<div class="write" data-title="✎  Drawing tips" style="margin-top:12pt"><p>Pencil and ruler for boxes. Label every box and arrow. '
            'Title under the figure ("Fig: Requirements engineering spiral"). Two minutes per diagram is enough.</p></div></section>')
    boxes = []
    for un in (1, 2, 3, 4, 5):
        for t in unit_topics(un, present):
            for what, sent, keys, _ in hooks(t[0]):
                if not keys:
                    continue
                blanks = ''.join(f'<div class="blank">{H.escape(l)}</div>' for l, _ in keys)
                boxes.append(f'<div class="{t[1]}"><div class="rq">{int(t[0][1:])} · {H.escape(t[3])} · {H.escape(what)}</div>'
                             f'<div class="rs">{sent}</div>{blanks}</div>')
    test = (f'<section class="front u1 pagebreak" id="back-test"><h1 class="ft">Recall test: fill in the blanks</h1>'
            f'<p class="lede">Write the term for each letter without looking. Check against the '
            f'<a href="#front-map" style="color:#be185d;font-weight:700;text-decoration:none">memory map on p. {{{{pg:front-map}}}}</a>. '
            f'Re-read only the topics you missed.</p><div class="rt">{"".join(boxes)}</div></section>')
    return draw + test
