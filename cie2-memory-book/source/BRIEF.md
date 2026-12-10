# CIE-2 Memory Book: writer's brief

We are turning a student's 11-page "SE&M CIE-2 Exam-Style Answers" PDF into a colour-coded **memory book** for a
5th-semester student (MSRIT, course CS51, Sommerville *Software Engineering* 10th ed). The student is a beginner
and wants to **learn every answer with ease**, with colour coding and **abbreviation sentences (mnemonics)**.

Source PDF (read it with the Read tool and the `pages` parameter):
`/root/.claude/uploads/db22c00d-e9f6-5b54-9f7d-d9fa28a5c550/33f1a752-SEM_CIE2_Exam_Answers.pdf`
Page map: 1–3 architectural patterns · 3–4 design patterns · 4–5 reuse · 5–6 TDD · 6–7 legacy · 7–8 risk ·
8 pricing · 8–9 people · 9–10 quality · 10 teamwork · 11 refactoring.

Working folder: `/home/user/SOFTWARE-ENGINEERING-AND-MODELLING_CS51_5thsem/cie2-memory-book/source`

## What you produce

One HTML fragment per topic: `fragments/tNN.html` (NN = 01..11). **The finished example is `fragments/t07.html`
(Risk management). Read it first and copy its structure, class names and tone exactly.** Read `styles.css` for the
available classes. **Do not edit `styles.css`, `build.py` or anyone else's fragment** (other writers work in
parallel). If you truly need a one-off style, use a `style=""` attribute.

Preview and check your work (renders a PDF and two-page PNG sheets you can look at with the Read tool):

```sh
cd /home/user/SOFTWARE-ENGINEERING-AND-MODELLING_CS51_5thsem/cie2-memory-book/source
python3 build.py --only t04 80      # -> preview/t04.pdf and preview/t04/sheet-01.png, sheet-02.png ...
```

Look at every sheet. Fix overlaps, text running out of SVG boxes, tables splitting badly, and pages that are mostly
empty because a big block jumped to the next page (reorder or tighten blocks; t07 puts the diagram early for this
reason). The last page of a topic may be part-empty; that is fine.

## Fixed page structure (same order as t07)

1. `<section class="topic uN" id="tNN">` where uN is the unit class given below. Everything goes inside it.
2. `<header class="th">` with `th-num`, chips (`Unit N`, priority chip with class p3/p2/p1/out, `Sommerville Ch X`,
   `⏱ NN min`), `<h1>` title, and `th-q` "Asked as:" with the exam question(s) from the source PDF.
3. **Main hook** (`.hook`, tag "Main hook") — the main abbreviation sentence for the topic. Exact text is given below.
4. `.def` — the definition, close to the source PDF wording, with the key words in `<b>`.
5. `.think` — one short everyday analogy an Indian engineering student relates to (college, hostel, cricket,
   WhatsApp, YouTube, food delivery...). Keep it to 2–3 lines.
6. The body: `h2` sections (with a `.cnt` chip like "draw this" when useful), `h3`/`h4`, secondary hooks
   (`.hook.sm`, tag "Hook"), tables, `ol.steps`, `figure.fig` diagrams, `.pc` (`.adv` + `.dis` side by side),
   `.eg` examples.
7. `.write` with `data-title="✎  Write it like this · 5 marks"`: a `.plan` row of chips with marks (`<em>1</em>`)
   adding up to 5, then one line "If it is 10 marks: ...".
8. `.trap` — the one mistake students make on this topic.
9. `.recall` — 4–5 short questions, answers in `.ans`.

## Colour code (the student learns this legend; use it consistently)

| Colour | Class | Use it for |
|---|---|---|
| Blue | `.def` | the definition to write word for word |
| Pink | `.hook`, `.hook.sm`, `.ml` | abbreviation sentences; `.ml` colours a hook letter inside text (`<span class="ml">D</span>uplicate code`) |
| Green | `.adv`, `td.g` | advantages, benefits |
| Red | `.dis`, `.trap`, `td.r` | disadvantages, problems, exam traps |
| Amber | `.eg`, `td.a` | examples to quote |
| Yellow box | `.think` | everyday analogy |
| Yellow highlighter | `<span class="kw">` | 1–3 keywords per paragraph that the examiner looks for. Don't overuse. |
| Slate | `.write` | how to write the answer |
| Unit colour | headings, `ol.steps`, `th`, `td.rh`, diagrams | structure |

Whenever a list matches a hook, start each item with its `.ml` letter so the student sees the hook in the list.
In diagrams, colour the hook letters pink (`<tspan fill="#db2777" font-weight="800">`) the same way t07 does.

## Hook markup

```html
<div class="hook">
  <div class="hook-top"><span class="hook-tag">Main hook</span><span class="hook-what">what it lists</span></div>
  <div class="hook-sent"><b>D</b>irty <b>L</b>aundry <b>S</b>mells <b>D</b>amn <b>S</b>trong</div>
  <div class="hook-map"><span><i>D</i>Duplicate code</span><span><i>L</i>Long methods</span>...</div>
</div>
```
Use the hook sentences **exactly as written below** (a separate summary page lists them all and must match).

## Diagrams

* Inline SVG only (no images, no external files). Redraw the source PDF's diagrams cleanly; keep the same boxes,
  labels and arrows as the Sommerville figure so the student can reproduce it in the exam.
* `viewBox` about 660–680 wide, `width="660"` (or smaller for small figures). Font sizes 10–13. Make sure every label
  fits inside its box (check the preview at 80 dpi, zoom with `pdftoppm -r 150 -f P -l P` if unsure).
* **Every `id` inside an SVG must start with your topic id** (`t04-ah`, `t04-g1`): all fragments share one HTML page.
* Colours: use the unit palette for boxes and arrows (u3 violet `#7c3aed`/`#5b21b6`/`#f3eeff`/`#d8c8fb`;
  u4 teal `#0f766e`/`#134e4a`/`#e6f6f3`/`#a5ddd4`; u5 indigo `#4338ca`/`#312e81`/`#eef0ff`/`#a5b4fc`;
  u0 slate `#64748b`/`#334155`/`#f1f5f9`/`#cbd5e1`), plus green/red/amber only where they carry the meaning above.
  Set colours with SVG attributes (`fill=`, `stroke=`), not CSS.
* Don't use `paint-order`, `stroke` on text, filters or `<foreignObject>` (they break the PDF fonts).
* `figcaption`: `<span class="draw">Draw</span><b>Name of figure.</b> one helpful line` for diagrams the student
  should reproduce; omit the Draw chip for purely explanatory pictures.

## Writing rules

* Simple English, short sentences, British spelling (organisation, minimise). Explain any jargon the first time.
* **Keep everything that is in the source PDF** for your topics (every point, example, table row, advantage and
  disadvantage), then add value: hooks, analogies, examples, a comparison table, exam traps, recall questions.
* Additions must be correct per Sommerville 10th ed. Don't invent facts, statistics or quotes. If you add something
  not in the source PDF, keep it standard textbook content.
* No emoji. Symbols ✓ ✗ ⚠ ✎ → ★ ⏱ are fine.
* Target length: 2–4 A4 pages per topic (architectural patterns may take 5–6). Dense but airy, like t07.

## Your topics: header values and fixed hooks

**t01 Architectural patterns** · `u3` · Unit 3 · `p3` ★★★ Must do · Sommerville Ch 6 · ⏱ 35 min
* Main hook (the 5 patterns): **"My Little Robot Can Paint"** → MVC, Layered, Repository, Client–server, Pipe and filter.
* Hook (how every pattern is described): **"Nice Dogs Eat When Allowed Daily"** → Name, Description, Example, When used, Advantages, Disadvantages.
* MVC hook: **"Model = Memory, View = Visuals, Controller = Clicks"** (model holds the data, view shows it, controller takes user input).
* Layered hook (4 layers, top to bottom): **"Users Usually Call Support"** → User interface; UI management + authentication/authorisation; Core business logic / application functionality + system utilities; System support (OS, database etc.).
* Client–server hook (film library servers): **"Cool Videos, Pretty Websites"** → Catalogue server, Video server, Picture server, Web server.
* One diagram per pattern (5), each pattern with description, example, when used, `.pc` advantages/disadvantages.
* End with a one-table comparison of all five (idea · use when · + · − · example) and a "which pattern?" quick-pick list
  (e.g. same data shown many ways → MVC; IDE tools sharing data → Repository; batch/invoice processing → Pipe and filter...).

**t02 Design patterns** · `u3` · Unit 3 · `p2` ★★ High · Sommerville Ch 7 · ⏱ 20 min
* Main hook (four essential elements): **"Never Put Salt in Coffee"** → Name, Problem description, Solution description, Consequences.
* Observer hook: **"Subject Shouts, Observers Update"** → the Subject calls `notify()`, each Observer calls `update()`. Analogy: a YouTube channel and its subscribers.
* Hook (other patterns): **"Only Fools Ignore Details"** → Observer, Façade, Iterator, Decorator, each with the problem it solves (table).
* Diagrams: Observer "multiple displays" (Subject with A:40 B:25 C:15 D:20 feeding a pie-chart observer and a bar-chart observer) and the Observer UML class model (Subject: Attach(), Detach(), Notify(); Observer: Update(); ConcreteSubject: GetState(), subjectState; ConcreteObserver: Update(), observerState).
* Mention Gang of Four (Gamma, Helm, Johnson, Vlissides), 23 patterns.

**t03 Software reuse** · `u3` · Unit 3 · `p1` ★ Quick win · Sommerville Ch 7 · ⏱ 10 min
* Main hook (levels, smallest idea to biggest system): **"Always Order Chocolate Sundaes"** → Abstraction, Object, Component, System.
* Hook (costs of reuse): **"Smart Buyers Always Investigate"** → Searching (and assessing), Buying, Adapting (and configuring), Integrating.
* Diagram: the reuse levels figure (Software reuse in the centre, the four levels around it, with what is reused at each).
* Keep the source's level table (what is reused, example).

**t04 Test-driven development (TDD)** · `u4` · Unit 4 · `p3` ★★★ Must do · Sommerville Ch 8 · ⏱ 20 min
* Main hook (5 steps): **"I Will Run It Perfectly"** → Identify a small new functionality; Write an automated test; Run the test with all other tests (it fails at first); Implement the functionality and re-run; Pass all tests, then move on to the next piece.
* Hook (cycle): **"Red, Green, Refactor"** → write a failing test (red), make it pass (green), clean the code (refactor). Like a traffic light.
* Hook (benefits): **"Code Runs So Smoothly"** → Code coverage, Regression testing, Simplified debugging, System documentation.
* Diagrams: the Sommerville TDD process (Identify new functionality → Write test → Run test → decision; fail → Implement functionality and refactor → back to Run test; pass → back to Identify) and a small red→green→refactor cycle.
* Example: `calculateGrade(92)` should return `'A'` (show the tiny test and the function in 3–4 lines of code).

**t05 Legacy systems** · `u4` · Unit 4 · `p3` ★★★ Must do · Sommerville Ch 9 · ⏱ 25 min
* Main hook (6 elements): **"Hungry Students Ate All Butter Biscuits"** → (system) Hardware, Support software, Application software, Application data, Business processes, Business policies and rules.
* Hook (why replacing is risky): **"Super Pizza Really Late"** → Specification missing/outdated, Processes tied to the system, Rules hidden in the code, Late or over budget.
* Hook (why changing is expensive): **"Silly Lions Don't Swim Daily"** → Style inconsistent, old Languages few people know, poor Documentation, Structure degraded by years of changes, Data duplicated across files.
* Hook (4 strategies on the value × quality grid): **"Keep the gold, repair the rusty gold, scrap the junk, swap the shiny junk"** → high value + high quality = continue maintaining; high value + low quality = reengineer (or replace); low value + low quality = scrap; low value + high quality = replace with COTS, scrap, or keep maintaining cheaply.
* Diagrams: elements of a legacy system (same 6 boxes and labelled arrows as the source: Uses, Runs-on, Embeds knowledge of, Constrains), and the 2×2 business value vs system quality grid.

**t06 Refactoring** · `u4` · Unit 4 · `p2` ★★ High · Sommerville Ch 9 · ⏱ 15 min
* Main hook (bad smells): **"Dirty Laundry Smells Damn Strong"** → Duplicate code, Long methods, Switch (case) statements, Data clumping, Speculative generality (each with its fix).
* Definition hook: **"Change the inside, not the outside"** (improve structure without changing what the program does).
* Analogy: refactoring = brushing your teeth every day (preventive); reengineering = a root canal after decay.
* Keep the refactoring vs reengineering table. Add a tiny before/after code example for duplicate code → one function.
* Optional diagram: code quality over time (with regular refactoring vs without; reengineering as a late big fix).

**t08 Software pricing** · `u5` · Unit 5 · `p2` ★★ High · Sommerville Ch 23 · ⏱ 15 min
* Main hook (5 factors): **"Cool Cats Find Mice Rapidly"** → Contractual terms, Cost estimate uncertainty, Financial health, Market opportunity, Requirements volatility.
* Hook (strategies): **"U-I-Win (You, I Win!)"** → Under-pricing, Increased pricing, Pricing to win.
* Key line: **price ≠ cost + profit**. Diagram: costs (effort/salaries + overheads, hardware and software, travel and training) → estimated cost → + profit → adjusted by the 5 factors → price quoted.
* Keep the hostel-app ₹ example.

**t09 Types of people and motivation** · `u5` · Unit 5 · `p1` ★ Quick win · Sommerville Ch 22 · ⏱ 15 min
* Main hook (3 types): **"Tasks, Selfies, Talks"** → Task-oriented (loves the work), Self-oriented (personal success), Interaction-oriented (loves working with people).
* Hook (Maslow, bottom to top): **"Please Save Some Extra Sweets"** → Physiological, Safety, Social, Esteem, Self-realisation. Managers focus on the top three.
* Bonus hook (mark it "Bonus · Sommerville Ch 22, not in your answer sheet"): **"Cricket Requires Intense Hardwork"** → Consistency, Respect, Inclusion, Honesty: the four critical factors in managing people.
* Diagram: Maslow pyramid with "managers focus here" bracket on the top three.

**t10 Teamwork** · `u5` · Unit 5 · `p1` ★ Quick win · Sommerville Ch 22 · ⏱ 15 min
* Main hook (3 factors affecting team effectiveness): **"POC: Proof Of Concept"** → People in the group, Organisation of the group, Communication (technical and managerial).
* Hook (benefits of a cohesive group): **"Quick Learners Keep Rising"** → Quality standards set by the group, Learn from each other, Knowledge is shared, Refactoring and continual improvement encouraged.
* Hook (what communication depends on): **"Some Students Can't Eat Chillies"** → group Size, group Structure, group Composition, physical work Environment, communication Channels.
* Diagram: the three factors around "Effective team". Optional small figure: links grow quickly with team size (n people have n(n−1)/2 pairs: 3→3, 5→10, 8→28), labelled as an illustration.
* Include informal vs hierarchical groups, team size 2–12, and selecting team members.

**t11 Software quality** · `u0` · Unit 5 · `out` Outside CIE-2 · Sommerville Ch 24 · ⏱ 10 min
* Put a `.note` near the top: in Unit 5 of the syllabus but not in the CIE-2 portion; read once, prioritise other topics.
* Main hook (quality management): **"All Players Count"** → quality Assurance, quality Planning, quality Control.
* Keep the 15 quality attributes table, "no system is best at everything", process vs product quality points.
* Diagram: process-based quality (Define process → Develop product → Assess product quality → Quality OK? no → Improve process → back to Develop; yes → Standardise process).
* Keep it to 2 pages.

## When you finish

Report back briefly: each file and its page count, every hook sentence you used (exactly), and anything you added
that isn't in the source PDF.
