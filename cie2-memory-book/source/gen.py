"""Generated pages for the CIE-2 Memory Book: cover, front matter, memory map, recall test, flashcards, checklist.

Page numbers are written as {{pg:id}} and filled in by build.py after pass 1.
"""
import html as H
import re

import build

FRONT_OUTLINE = [('front-how', 'How to use this book'), ('front-contents', 'Contents'),
                 ('front-map', 'Memory map: every hook on two pages')]
BACK_OUTLINE = [('back-draw', 'Diagrams checklist'), ('back-test', 'Recall test: fill in the blanks'),
                ('back-cards', 'Fold-over flashcards')]


def B(sentence):
    """'*M*y *L*ittle' -> '<b>M</b>y <b>L</b>ittle' (asterisks mark the hook letters)."""
    return re.sub(r'\*([^*]+)\*', r'<b>\1</b>', H.escape(sentence, quote=False))


# topic -> [(what it lists, sentence with *letters*, keys list or a plain explanation string)]
HOOKS = {
    't01': [('The 5 patterns', '*M*y *L*ittle *R*obot *C*an *P*aint',
             ['MVC', 'Layered', 'Repository', 'Client–server', 'Pipe and filter']),
            ('How each pattern is described', '*N*ice *D*ogs *E*at *W*hen *A*llowed *D*aily',
             ['Name', 'Description', 'Example', 'When used', 'Advantages', 'Disadvantages']),
            ('MVC roles', '*M*odel = *M*emory, *V*iew = *V*isuals, *C*ontroller = *C*licks',
             'model holds the data · view shows it · controller takes user input'),
            ('Layers, top to bottom', '*U*sers *U*sually *C*all *S*upport',
             ['User interface', 'UI management + authentication', 'Core business logic', 'System support (OS, DB)']),
            ('Film-library servers', '*C*ool *V*ideos, *P*retty *W*ebsites',
             ['Catalogue server', 'Video server', 'Picture server', 'Web server'])],
    't02': [('4 essential elements', '*N*ever *P*ut *S*alt in *C*offee',
             ['Name', 'Problem description', 'Solution description', 'Consequences']),
            ('Observer', '*S*ubject *S*houts, *O*bservers *U*pdate',
             'the Subject calls notify() · each Observer calls update()'),
            ('Other patterns', '*O*nly *F*ools *I*gnore *D*etails', ['Observer', 'Façade', 'Iterator', 'Decorator'])],
    't03': [('Levels of reuse', '*A*lways *O*rder *C*hocolate *S*undaes',
             ['Abstraction', 'Object', 'Component', 'System']),
            ('Costs of reuse', '*S*mart *B*uyers *A*lways *I*nvestigate',
             ['Searching', 'Buying', 'Adapting', 'Integrating'])],
    't04': [('The 5 steps', '*I* *W*ill *R*un *I*t *P*erfectly',
             ['Identify', 'Write a test', 'Run (it fails)', 'Implement', 'Pass all, move on']),
            ('The cycle', '*R*ed, *G*reen, *R*efactor', 'failing test · make it pass · clean the code'),
            ('Benefits', '*C*ode *R*uns *S*o *S*moothly',
             ['Code coverage', 'Regression testing', 'Simplified debugging', 'System documentation'])],
    't05': [('6 elements', '*H*ungry *S*tudents *A*te *A*ll *B*utter *B*iscuits',
             ['Hardware', 'Support software', 'Application software', 'Application data', 'Business processes',
              'Business policies and rules']),
            ('Why replacing is risky', '*S*uper *P*izza *R*eally *L*ate',
             ['Specification missing', 'Processes tied', 'Rules hidden', 'Late / over budget']),
            ("Why changing is expensive", "*S*illy *L*ions *D*on't *S*wim *D*aily",
             ['Style inconsistent', 'old Languages', 'poor Documentation', 'Structure degraded', 'Data duplicated']),
            ('4 strategies', 'Keep the *gold*, repair the *rusty gold*, scrap the *junk*, swap the *shiny junk*',
             'high value + high quality → keep maintaining · high value + low quality → reengineer · '
             'low value + low quality → scrap · low value + high quality → replace with COTS')],
    't06': [('Bad smells', '*D*irty *L*aundry *S*mells *D*amn *S*trong',
             ['Duplicate code', 'Long methods', 'Switch statements', 'Data clumping', 'Speculative generality']),
            ('The definition', 'Change the *inside*, not the *outside*',
             'improve the structure · keep the behaviour the same')],
    't07': [('The 4 stages', '*I* *A*lways *P*lan *M*eticulously',
             ['Identification', 'Analysis', 'Planning', 'Monitoring']),
            ('Risk types', '*P*lease *P*ass the *B*iryani', ['Project', 'Product', 'Business']),
            ('Sources of risk', '*T*iny *P*uppies *O*ften *R*un *E*very *T*ime',
             ['Technology', 'People', 'Organisational', 'Requirements', 'Estimation', 'Tools']),
            ('Effects, worst first', '*C*ats *S*it *T*hen *I*gnore',
             ['Catastrophic', 'Serious', 'Tolerable', 'Insignificant']),
            ('Planning strategies', 'Every risk needs an *AMC* (Annual Maintenance Contract)', ['Avoidance', 'Minimisation', 'Contingency'])],
    't08': [('5 pricing factors', '*C*ool *C*ats *F*ind *M*ice *R*apidly',
             ['Contractual terms', 'Cost estimate uncertainty', 'Financial health', 'Market opportunity',
              'Requirements volatility']),
            ('Pricing strategies', '*U*-*I*-*Win* (You, I Win!)', ['Under-pricing', 'Increased pricing', 'Pricing to win'])],
    't09': [('3 types of people', '*T*asks, *S*elfies, *T*alks',
             ['Task-oriented', 'Self-oriented', 'Interaction-oriented']),
            ("Maslow, bottom to top", '*P*lease *S*ave *S*ome *E*xtra *S*weets',
             ['Physiological', 'Safety', 'Social', 'Esteem', 'Self-realisation']),
            ('Managing people (bonus)', '*C*ricket *R*equires *I*ntense *H*ardwork',
             ['Consistency', 'Respect', 'Inclusion', 'Honesty'])],
    't10': [('3 factors in team effectiveness', '*POC*: *P*roof *O*f *C*oncept',
             ['People', 'Organisation', 'Communication']),
            ('Cohesive group benefits', '*Q*uick *L*earners *K*eep *R*ising',
             ['Quality standards', 'Learn from each other', 'Knowledge shared', 'Refactoring']),
            ("Communication depends on", "*S*ome *S*tudents *C*an't *E*at *C*hillies",
             ['Size', 'Structure', 'Composition', 'Environment', 'Channels'])],
    't11': [('Quality management', '*A*ll *P*layers *C*ount', ['Assurance', 'Planning', 'Control'])],
}

UNIT_TOPICS = {3: ['t01', 't02', 't03'], 4: ['t04', 't05', 't06'], 5: ['t07', 't08', 't09', 't10', 't11']}


def topic(tid):
    return next(t for t in build.TOPICS if t[0] == tid)


def keys_html(keys):
    if isinstance(keys, str):
        return H.escape(keys)
    return ' · '.join(f'<i>{H.escape(k[0])}</i>{H.escape(k[1:])}' for k in keys)


def n_hooks():
    return sum(len(v) for v in HOOKS.values())


def n_diagrams(present):
    return sum(len(re.findall(r'<figure class="fig', build.read(t[0]))) for t in present)


# ------------------------------------------------------------------ cover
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
    tiles = [('D', 0, 0), ('L', 1, 0), ('S', 2, 0), ('D', 0, 1), ('S', 1, 1),
             ('I', 2, 1), ('A', 0, 2), ('P', 1, 2), ('M', 2, 2)]
    t = []
    for ch, cx, cy in tiles:
        x, y = 540 + cx * 66, 150 + cy * 66
        hot = (cx + cy) % 2 == 0
        fill = '#db2777' if hot else '#2a1a4d'
        stroke = '#f472b6' if hot else '#5b3f99'
        tx = '#ffffff' if hot else '#f9a8d4'
        op = '0.95' if hot else '0.9'
        t.append(f'<g transform="rotate({(-4 + cx * 3 + cy * 2)} {x + 26} {y + 26})" opacity="{op}">'
                 f'<rect x="{x}" y="{y}" width="52" height="52" rx="12" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'
                 f'<text x="{x + 26}" y="{y + 36}" font-family="Jakarta, sans-serif" font-weight="800" font-size="27" '
                 f'text-anchor="middle" fill="{tx}">{ch}</text></g>')
    tiles_svg = ''.join(t)
    units = [(3, '#c4b5fd', 'Design: patterns &amp; reuse'), (4, '#5eead4', 'Testing &amp; evolution'),
             (5, '#a5b4fc', 'Project management')]
    cards = ''
    for un, c, name in units:
        lis = ''.join(f'<li>{H.escape(build.title_of(tid) if build.read(tid) else topic(tid)[3])}</li>'
                      for tid in UNIT_TOPICS[un] if tid != 't11')
        cards += f'<div class="u" style="--c:{c}"><div class="n">Unit {un}</div><div class="h">{name}</div><ul>{lis}</ul></div>'
    nd = n_diagrams(present)
    return COVER_CSS + f'''
<div class="cover">
  <svg class="bg" viewBox="0 0 794 1123" width="794" height="1123" xmlns="http://www.w3.org/2000/svg">
    <defs>
      <radialGradient id="cv-g1" cx="0.86" cy="0.15" r="0.55"><stop offset="0" stop-color="#db2777" stop-opacity=".5"/><stop offset="1" stop-color="#db2777" stop-opacity="0"/></radialGradient>
      <radialGradient id="cv-g2" cx="0.05" cy="0.8" r="0.55"><stop offset="0" stop-color="#7c3aed" stop-opacity=".45"/><stop offset="1" stop-color="#7c3aed" stop-opacity="0"/></radialGradient>
      <pattern id="cv-dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.1" fill="#ffffff" fill-opacity=".07"/></pattern>
    </defs>
    <rect width="794" height="1123" fill="url(#cv-g1)"/><rect width="794" height="1123" fill="url(#cv-g2)"/><rect width="794" height="1123" fill="url(#cv-dots)"/>
    {tiles_svg}
    <text x="606" y="380" font-family="InterWeb, sans-serif" font-size="10" font-weight="700" letter-spacing="2" text-anchor="middle" fill="#f9a8d4" fill-opacity=".85">DIRTY LAUNDRY SMELLS DAMN STRONG</text>
  </svg>
  <div class="inner">
    <div class="eyebrow"><span class="pill">CIE-2 Memory Book</span><span>5th Semester · CS51</span></div>
    <div class="title">Learn it.<br>Hook it.<br><span class="pk">Write it.</span></div>
    <div class="code">SOFTWARE ENGINEERING &amp; MODELLING</div>
    <div class="lede">Your <b>CIE-2 answers</b>, rebuilt so they stick: every answer <b>colour-coded</b>, every list turned into a
      <b>memory sentence</b>, every diagram redrawn so you can <b>draw it from memory</b>.</div>
    <div class="feat"><span>{len(present)} topics</span><span>{n_hooks()} memory hooks</span><span>{nd} diagrams</span>
      <span>5-mark answer plans</span><span>Exam traps</span><span>Fill-in recall test</span><span>40 fold-over flashcards</span></div>
    <div class="legend">
      <span><i style="background:#0284c7"></i>Definition</span><span><i style="background:#ec4899"></i>Memory hook</span>
      <span><i style="background:#22c55e"></i>Advantages</span><span><i style="background:#ef4444"></i>Disadvantages · traps</span>
      <span><i style="background:#f59e0b"></i>Example</span><span><i style="background:#eab308"></i>Think of it like</span>
    </div>
    <div class="sample">
      <div class="st">How a hook works</div>
      <div class="ss"><b>I</b> <b>A</b>lways <b>P</b>lan <b>M</b>eticulously</div>
      <div class="sm"><span><i>I</i>dentification</span><span class="ar">→</span><span><i>A</i>nalysis</span><span class="ar">→</span><span><i>P</i>lanning</span><span class="ar">→</span><span><i>M</i>onitoring</span></div>
      <div class="sn">the 4 stages of risk management, in order</div>
    </div>
    <div class="units">{cards}</div>
    <div class="foot">
      <div>Built from your <b>CIE-2 exam answers</b>, your class slides and<br><b>Sommerville, Software Engineering (10th ed)</b>.</div>
      <div style="text-align:right">Companion to the<br><b>CIE-1 Study Guide</b></div>
    </div>
  </div>
</div>'''


# ------------------------------------------------------------------ front matter
def legend_box(cls, text, title=None):
    t = f' data-title="{title}"' if title else ''
    return f'<div class="{cls}"{t}><p>{text}</p></div>'


def contents(present):
    rows = []
    for un in (3, 4, 5):
        ucls, uname = build.UNITS[un]
        rows.append(f'<div class="{ucls}"><div class="tu"><span class="un">Unit {un}</span>{uname}</div></div>')
        for tid in UNIT_TOPICS[un]:
            if not build.read(tid):
                continue
            _, cls, _, short, pcls, plabel = topic(tid)
            main = HOOKS[tid][0][1].replace('*', '')
            rows.append(f'<a href="#{tid}" class="{cls}"><div class="tr"><span class="n">{int(tid[1:])}</span>'
                        f'<span class="t">{H.escape(build.title_of(tid))}</span><span class="h">“{H.escape(main)}”</span>'
                        f'<span class="dots"></span><span class="pr {pcls}">{plabel}</span>'
                        f'<span class="pg">{{{{pg:{tid}}}}}</span></div></a>')
    extra = [('front-map', 'Memory map: every hook on two pages'), ('back-draw', 'Diagrams checklist'),
             ('back-test', 'Recall test: fill in the blanks'), ('back-cards', 'Fold-over flashcards')]
    rows.append('<div style="height:6pt"></div>')
    for hid, label in extra:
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
        legend_box('write', '<b>Slate = how to write it</b> for 5 or 10 marks.', '✎  Write it like this'),
    ])
    hook_demo = ('<div class="hook sm" style="margin:7pt 0 9pt"><div class="hook-top"><span class="hook-tag">Hook</span>'
                 '<span class="hook-what">Pink = memory hook. The first letters spell the list; pink letters in the text point back to it.</span></div>'
                 '<div class="hook-sent"><b>D</b>irty <b>L</b>aundry <b>S</b>mells <b>D</b>amn <b>S</b>trong</div>'
                 '<div class="hook-map"><span><i>D</i>Duplicate code</span><span><i>L</i>Long methods</span>'
                 '<span><i>S</i>Switch statements</span><span><i>D</i>Data clumping</span>'
                 '<span><i>S</i>Speculative generality</span></div></div>')
    marker = ('<p style="margin:5pt 0 0;font-size:9pt"><span class="kw">Yellow marker</span> = the keyword the examiner looks for. '
              'Unit colour (violet, teal, indigo) = headings, steps and diagrams.</p>')
    return f'''
<section class="front u5" id="front-how">
  <h1 class="ft">How to use this book</h1>
  <p class="lede">Each topic is one complete exam answer, colour-coded so your eyes know what each block is for.
  Learn the colours once and every page reads faster.</p>
  {hook_demo}
  <div class="legend">{legend}</div>
  {marker}

  <h2>Three passes per topic</h2>
  <ol class="steps">
    <li><b>Understand (10–20 min).</b> Read the blue definition, the yellow "think of it like" box and the diagram. Don't memorise yet.</li>
    <li><b>Hook it (5 min).</b> Say the pink sentence out loud, then expand every letter into its term. Draw the diagram once from memory.</li>
    <li><b>Test it (5 min).</b> Cover the page and answer the dashed "Cover the page" box. Next day, do the fill-in recall test at the back.</li>
  </ol>

  <div class="cols-2">
    <div>
      <h2>Study plan</h2>
      <table>
        <tbody>
          <tr><td class="rh">Day 1</td><td>The four <b>★★★ Must do</b> topics: Risk, TDD, Legacy, Architectural patterns.</td></tr>
          <tr><td class="rh">Day 2</td><td><b>★★</b> Design patterns, Refactoring, Pricing, then <b>★</b> Reuse, People, Teamwork.</td></tr>
          <tr><td class="rh">Night before</td><td>Memory map, recall test, and draw every diagram on the checklist once.</td></tr>
          <tr><td class="rh">Exam morning</td><td>Only the memory map (10 minutes). No new topics.</td></tr>
        </tbody>
      </table>
    </div>
    <div>
      <h2>Every answer, one shape</h2>
      <div class="hook sm" style="margin-top:2pt">
        <div class="hook-top"><span class="hook-tag">Answer hook</span><span class="hook-what">how to write any 5-marker</span></div>
        <div class="hook-sent"><b>D</b>on't <b>D</b>rop <b>P</b>oints, <b>E</b>ver</div>
        <div class="hook-map"><span><i>D</i>Define</span><span><i>D</i>Draw</span><span><i>P</i>Points (use the hook)</span><span><i>E</i>Example</span></div>
      </div>
      <p class="small">For 10 marks add advantages and disadvantages, or a comparison table. Each topic's slate box gives the exact marks split.</p>
    </div>
  </div>

</section>

<section class="front u5 pagebreak" id="front-contents">
  <h1 class="ft">Contents</h1>
  <p class="lede" style="margin-bottom:4pt">Topics are grouped by unit. The pink line is each topic's main hook. Every row is a link.</p>
  <div class="toc">{contents(present)}</div>
  <div class="note" style="margin-top:12pt" data-title="Portion"><p><b>CIE-2 covers</b> Unit 3 from architectural patterns, Unit 4, and Unit 5 (project
  management and planning). Software quality is in Unit 5 of the syllabus but outside the CIE-2 portion, so it is kept short and greyed out.
  Priorities follow the "last-minute priority" in your answer sheet (most repeated in past papers).</p></div>
  <div class="write" data-title="✎  Exam hall routine" style="margin-top:10pt">
    <ol style="margin:0 0 2pt">
      <li>Read the whole paper first (2 min). Pick the questions whose hooks you remember best.</li>
      <li>Before writing an answer, jot the hook letters in the margin (for example <b>I A P M</b>). That is your checklist of points.</li>
      <li>Write the definition, draw the diagram in pencil, then one short paragraph per hook letter. End with an example.</li>
      <li>Keep 5 minutes at the end to label diagrams and underline keywords.</li>
    </ol>
  </div>
</section>

{memory_map(present)}
'''


def memory_map(present):
    out = ['<section class="front u5 pagebreak" id="front-map"><h1 class="ft">Memory map</h1>'
           '<p class="lede" style="margin-bottom:2pt">Every hook in the book on two pages. Read it daily; it is also the answer key for the recall test.</p>']
    for un in (3, 4, 5):
        ucls, uname = build.UNITS[un]
        out.append(f'<div class="{ucls}"><div class="mm-head"><span class="un">Unit {un}</span>{uname}</div>')
        for tid in UNIT_TOPICS[un]:
            if not build.read(tid):
                continue
            cls = topic(tid)[1]
            for i, (what, sent, keys) in enumerate(HOOKS[tid]):
                label = (f'<a href="#{tid}">{int(tid[1:])}. {H.escape(build.title_of(tid))}</a>'
                         f'<small>p. {{{{pg:{tid}}}}}</small>') if i == 0 else ''
                out.append(f'<div class="mm {cls}"><div class="mt">{label}</div><div><div class="ms">{B(sent)}'
                           f' <span style="font-family:InterWeb,sans-serif;font-size:7.6pt;font-weight:700;color:#be185d;'
                           f'letter-spacing:.04em">· {H.escape(what).upper()}</span></div>'
                           f'<div class="mk">{keys_html(keys)}</div></div></div>')
        out.append('</div>')
    out.append('</section>')
    return '\n'.join(out)


# ------------------------------------------------------------------ back matter
CARDS = [
    # Unit 3
    ('t01', 'What is an architectural pattern?', 'A tried-and-tested description of good system organisation that has worked in many systems: a way of reusing design knowledge.'),
    ('t01', 'Name the 5 architectural patterns.', 'MVC, Layered, Repository, Client–server, Pipe and filter. (My Little Robot Can Paint)'),
    ('t01', 'What does each part of MVC do?', 'Model manages the data and its operations; View decides how the data is shown; Controller handles user input and passes it on.'),
    ('t01', 'Main disadvantage of the repository pattern?', 'The repository is a single point of failure; all communication goes through it, so it can be slow and is hard to distribute.'),
    ('t01', 'Two disadvantages of layered architecture?', 'Clean separation is hard in practice (layers get skipped); performance suffers because a request passes through many layers.'),
    ('t01', 'Give the pipe-and-filter example.', 'Invoice processing: read issued invoices → identify payments → issue receipts, or find payments due → issue payment reminders.'),
    ('t01', 'Client–server: one advantage, one disadvantage.', 'Servers can be spread across a network and new ones added easily; but each service is a single point of failure and performance depends on the network.'),
    ('t02', 'What is a design pattern?', 'A general, reusable solution to a common problem in object-oriented design. A description of a solution, not finished code.'),
    ('t02', 'Four essential elements of a design pattern?', 'Name, Problem description, Solution description, Consequences. (Never Put Salt in Coffee)'),
    ('t02', 'Observer: what happens when the data changes?', 'The Subject calls notify(); every Observer\'s update() runs and refreshes its display.'),
    ('t02', 'Which pattern? Simple interface to related objects · go through a collection · add features at run time.', 'Façade · Iterator · Decorator.'),
    ('t03', 'Four levels of reuse?', 'Abstraction, Object, Component, System. (Always Order Chocolate Sundaes)'),
    ('t03', 'Four costs of reuse?', 'Searching and assessing, buying, adapting and configuring, integrating. (Smart Buyers Always Investigate)'),
    # Unit 4
    ('t04', 'What is TDD?', 'Writing the test before the code. Code is developed in small increments and you don\'t move on until the current code passes its tests.'),
    ('t04', 'Why does a new test fail the first time it runs?', 'Because the functionality it tests has not been written yet.'),
    ('t04', 'Four benefits of TDD?', 'Code coverage, regression testing, simplified debugging, system documentation. (Code Runs So Smoothly)'),
    ('t04', 'What is regression testing?', 'Re-running the existing tests to check that new changes haven\'t broken code that worked before.'),
    ('t05', 'What is a legacy system?', 'An older system still essential to a business, often using old languages and technology; it includes hardware, software, processes and procedures.'),
    ('t05', 'Six elements of a legacy system?', 'System hardware, support software, application software, application data, business processes, business policies and rules.'),
    ('t05', 'Why is replacing a legacy system risky?', 'No complete specification; business processes are tied to it; business rules are hidden in the code; new development may be late or over budget.'),
    ('t05', 'High business value, low quality: what do you do?', 'Reengineer it (or replace it if a suitable system is available).'),
    ('t05', 'Low business value, low quality: what do you do?', 'Scrap it.'),
    ('t06', 'What is refactoring?', 'Improving the structure of a program without changing what it does: preventative maintenance done continuously.'),
    ('t06', 'Refactoring vs reengineering in one line each.', 'Refactoring: small, continuous, during development, prevents decay. Reengineering: after the system has decayed and maintenance is expensive, often with tools.'),
    ('t06', 'Five bad smells?', 'Duplicate code, long methods, switch statements, data clumping, speculative generality. (Dirty Laundry Smells Damn Strong)'),
    ('t06', 'Fix for speculative generality? For long methods?', 'Remove the "just in case" code. Split the long method into shorter ones.'),
    # Unit 5
    ('t07', 'Define risk and risk management.', 'A risk is something that might go wrong. Risk management identifies risks that may affect schedule or quality and plans to minimise their effects.'),
    ('t07', 'Project vs product vs business risk?', 'Project: schedule or resources. Product: quality or performance of the software. Business: the organisation developing or buying it.'),
    ('t07', 'Four stages of risk management?', 'Identification, analysis, planning, monitoring. (I Always Plan Meticulously)'),
    ('t07', 'Three risk-planning strategies?', 'Avoidance, minimisation, contingency plans. (AMC)'),
    ('t08', 'Is price = cost + profit?', 'No. Business, economic and political factors (the five pricing factors) also change the price.'),
    ('t08', 'Five factors that affect pricing?', 'Contractual terms, cost estimate uncertainty, financial health, market opportunity, requirements volatility. (Cool Cats Find Mice Rapidly)'),
    ('t08', 'What is "pricing to win"?', 'Price at what the customer will pay; if that is below cost, cut features from the first release and add them later.'),
    ('t09', 'Three types of professionals?', 'Task-oriented, self-oriented, interaction-oriented. (Tasks, Selfies, Talks)'),
    ('t09', 'Maslow\'s needs, bottom to top?', 'Physiological, safety, social, esteem, self-realisation. Managers focus on the top three.'),
    ('t09', 'How does a manager meet social, esteem and self-realisation needs?', 'Social: time and places to meet co-workers. Esteem: public recognition. Self-realisation: responsibility, challenging work, training.'),
    ('t10', 'What is a cohesive group?', 'One whose members see the group as more important than any individual in it.'),
    ('t10', 'Three factors that affect team effectiveness?', 'The people in the group, the way the group is organised, technical and managerial communication. (POC)'),
    ('t10', 'Group communication depends on…?', 'Group size, group structure, group composition, physical work environment, communication channels.'),
    ('t10', 'Informal vs hierarchical group?', 'Informal: decisions by consensus, as in agile teams. Hierarchical: a leader at the top directs the work.'),
]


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
    # diagrams checklist
    items = []
    for fid, tid, title in figures():
        if tid not in pres:
            continue
        items.append(f'<li class="{topic(tid)[1]}"><a href="#{fid}" style="color:inherit;text-decoration:none">'
                     f'<b>{H.escape(title)}</b></a><small>Topic {int(tid[1:])} · {H.escape(build.title_of(tid))} · p. {{{{pg:{fid}}}}}</small></li>')
    draw = (f'<section class="front u5 pagebreak" id="back-draw"><h1 class="ft">Diagrams checklist</h1>'
            f'<p class="lede">Draw each one from memory on rough paper, then tick it. A neat diagram is often worth a full mark '
            f'on its own. Click a name to jump to it.</p><ul class="check">{"".join(items)}</ul>'
            '<div class="write" data-title="✎  Drawing tips" style="margin-top:12pt"><p>Use a pencil and a ruler for boxes. Label every box and every arrow. '
            'Give the figure a title underneath ("Fig: Risk management process"). Two minutes is enough for one diagram; don\'t over-decorate.</p></div></section>')

    # recall test
    boxes = []
    for un in (3, 4, 5):
        for tid in UNIT_TOPICS[un]:
            if tid not in pres:
                continue
            for what, sent, keys in HOOKS[tid]:
                if isinstance(keys, str):
                    continue
                letters = re.findall(r'\*([^*]+)\*', sent)
                if len(letters) != len(keys):
                    letters = [k[0] for k in keys]
                blanks = ''.join(f'<div class="blank">{H.escape(l[0] if len(l) > 1 and l.isupper() else l)}</div>' for l in letters)
                boxes.append(f'<div class="{topic(tid)[1]}"><div class="rq">{int(tid[1:])} · {H.escape(build.title_of(tid))} · {H.escape(what)}</div>'
                             f'<div class="rs">{B(sent)}</div>{blanks}</div>')
    test = (f'<section class="front u5 pagebreak" id="back-test"><h1 class="ft">Recall test: fill in the blanks</h1>'
            f'<p class="lede">Write the term for each letter without looking. Check against the '
            f'<a href="#front-map" style="color:#be185d;font-weight:700;text-decoration:none">memory map on p. {{{{pg:front-map}}}}</a>. '
            f'Circle what you missed and re-read only those topics. Do it again the next day.</p>'
            f'<div class="rt">{"".join(boxes)}</div></section>')

    # flashcards
    cards = []
    for i, (tid, q, a) in enumerate(CARDS, 1):
        if tid not in pres:
            continue
        cards.append(f'<div class="fc {topic(tid)[1]}"><div class="fq"><span class="no">{i}</span><span>{H.escape(q)}</span></div>'
                     f'<div class="fa">{H.escape(a)}</div></div>')
    fc = (f'<section class="front u5 pagebreak" id="back-cards"><h1 class="ft">Fold-over flashcards</h1>'
          f'<p class="lede">Fold the page along the dashed line (or cover the right half with your hand). Read the question, '
          f'say the answer out loud, then check. Colours match the units: violet Unit 3, teal Unit 4, indigo Unit 5.</p>'
          f'<div class="fold-head"><span>Question</span><span>Answer</span></div>{"".join(cards)}</section>')
    return draw + test + fc
