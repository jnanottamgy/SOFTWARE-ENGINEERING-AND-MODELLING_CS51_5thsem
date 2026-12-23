# SEE Answer Book: writer's brief

A 5th-semester MSRIT student (course CS51, Software Engineering & Modelling, textbooks Sommerville *Software
Engineering* 10th ed and Pressman) has a list of **questions repeated in the SEE (final exam) papers 2024, 2025,
2026**. We are writing one **model answer per topic**, unit-wise, that gets full marks: colour-coded, with
**memory hooks** (an abbreviation sentence whose first letters spell the list), easy diagrams, and every answer
**coded for the marks** it was asked for. The student is a beginner and is short of time: answers must be accurate,
complete for the marks, and easy to remember.

Working folder: `/home/user/SOFTWARE-ENGINEERING-AND-MODELLING_CS51_5thsem/see-answer-book/source`

## Material you can reuse (read what you need; copy and adapt freely)

* `/home/user/SOFTWARE-ENGINEERING-AND-MODELLING_CS51_5thsem/cie2-memory-book/source/fragments/t01.html … t11.html`
  — finished topics in exactly this style (t01 architectural patterns, t02 design patterns, t03 reuse, t04 TDD,
  t05 legacy, t06 refactoring, t07 risk, t08 pricing, t09 people, t10 teamwork, t11 quality). **t07.html is the
  model to copy for structure.** You may copy diagrams (SVG) from these, but rename every `id` to your topic prefix.
* `/home/user/SOFTWARE-ENGINEERING-AND-MODELLING_CS51_5thsem/cie1-study-guide/source/fragments/` — the CIE-1 guide:
  `ch1.html` (intro, attributes, ethics), `ch2.html` (process models: waterfall, incremental, activities),
  `ch3.html` (agile, XP, pair programming, Scrum), `ch4.html` (requirements: FR/NFR + metrics, RE spiral, elicitation,
  validation, SRS/IEEE), `ch5.html` (design concepts, Pressman's design model), `ch6.html` (architectural design,
  decisions, 4+1 views), and `qa1.html qa2.html qa3.html` (model answers for Units 1–3 with diagrams and memory
  tricks). These use a slightly different CSS; take the **content and SVG diagrams**, re-mark them up in this book's
  classes. Where a memory trick already exists there, reuse it (the student has seen it).
* Your own knowledge of Sommerville 10th ed (and Pressman for the design-model topic). Be accurate; don't invent
  statistics, quotes or extra "official" lists. If a question asks for something the textbook doesn't define as a
  fixed list (e.g. "components of a risk management plan"), build the answer from the textbook's content and say so
  plainly in one short line.

## What you produce

One HTML fragment per topic: `fragments/sNN.html`. Read `styles.css` for the classes. **Do not edit `styles.css`,
`build.py`, `gen.py` or anyone else's fragment** (others work in parallel). Use a `style=""` attribute for one-offs.

Preview and check (renders a PDF and two-page PNG sheets you look at with the Read tool):

```sh
cd /home/user/SOFTWARE-ENGINEERING-AND-MODELLING_CS51_5thsem/see-answer-book/source
python3 build.py --only s04 80      # -> preview/s04.pdf and preview/s04/sheet-01.png ...
```

Look at every sheet. Fix overlaps, labels outside boxes, and pages left mostly empty because a block jumped to the
next page. The last page of a topic may be part-empty. **Work fast**: the student needs this today. Aim for
**2–3 pages per topic** (a topic asked for 10 marks may take 3–4).

## Page structure (same order as cie2 t07.html, plus the marks parts)

```html
<section class="topic u1" id="s01">
<header class="th">
  <div class="th-num">1</div>
  <div class="th-main">
    <div class="th-chips"><span>Unit 1</span><span class="rep3">Asked 3×</span><span class="mkc">2024 · 8M</span><span class="mkc">2025 · 10M</span><span class="mkc">2026 · 8M</span></div>
    <h1>Principles of agile methods</h1>
    <div class="th-q"><b>Write for:</b> one line saying which question the full answer below answers.</div>
  </div>
</header>

<table class="asked"><thead><tr><th>Paper</th><th>Question asked</th><th>Marks</th></tr></thead><tbody>
  <tr><td class="yr">2024 · Q2(c)</td><td>State the principles ...</td><td class="m"><b>08</b></td></tr>
  ...
</tbody></table>

<div class="hook"> ... main hook ... </div>

<div class="mmap">
  <div class="row"><span class="m">6M</span><div class="w">what to write for 6 marks<small>2026 Q2(b)</small></div></div>
  <div class="row"><span class="m">8M</span><div class="w">...</div></div>
  <div class="row"><span class="m">10M</span><div class="w">...</div></div>
</div>

<div class="def">...</div>
<div class="think">...</div>   (one short everyday analogy, optional if space is tight)

<h2>Section title <span class="mk">2M</span></h2>  ... body: hooks (.hook.sm), tables, ol.steps, figure.fig, .pc (.adv + .dis), .eg ...
<h2>Only for the 10-mark version <span class="mk only">10M only</span></h2>

<div class="write" data-title="✎  Write it like this · 8 marks"> .plan chips with marks adding up to the marks </div>
<div class="trap">...</div>
<div class="recall"> 3–4 quick questions + .ans </div>
</section>
```

* `th-num` = the topic number without the leading zero. Unit class (`u1`…`u5`) and number are given below.
* **Marks coding is the point of this book.** The `.asked` table copies the question wording and marks *exactly* as
  given below. The `.mmap` has one row per distinct marks value asked (6M, 7M, 8M, 10M...) saying exactly which
  sections to write. Every `h2` of the answer carries a `.mk` badge with its marks share; the badges of the full
  answer add up to the highest marks asked. Use `.mk.only` for a section needed only for one variant (e.g. "10M
  only", "2025 only"). The `.write` plan chips add up to the marks they name.
* When a topic combines several asked questions (e.g. "waterfall" + "why not for all systems" + "with a real-time
  example"), make sure **every part of every asked question is answered** somewhere, under a heading the student can
  find.

## Colour code (same as the CIE-2 memory book)

Blue `.def` definition · Pink `.hook`/`.hook.sm`/`.ml` memory hooks · Green `.adv`/`td.g` advantages · Red
`.dis`/`.trap`/`td.r` disadvantages and traps · Amber `.eg`/`td.a` examples · Yellow box `.think` analogy ·
Yellow highlighter `<span class="kw">` 1–3 keywords per paragraph · Slate `.write` how to write · Unit colour for
headings, steps, diagrams.

**Hooks:** every list the student must reproduce (principles, phases, checks, stages, sections, types...) gets an
abbreviation sentence. Markup exactly like t07 (`hook-sent` with `<b>` letters, `hook-map` with `<span><i>L</i>Term</span>`).
The sentence must be **catchy, short, and its bold letters must match the list in order**. Indian-student flavour is
welcome (food, cricket, college, hostel). Reuse existing tricks from the CIE-1/CIE-2 material when they exist. Start
list items with `<span class="ml">X</span>` so the hook letter shows in the text. **The memory map at the front of
the book is generated automatically from your `.hook` blocks**, so put each hook in a proper `.hook` block with a
clear `hook-what` (e.g. "the 5 agile principles").

## Diagrams

* Inline SVG only. `viewBox` about 660–680 wide, `width="660"` (smaller for small figures). Font sizes 10–13.
* Keep them **easy to draw in the exam**: boxes, arrows, labels; the same structure as the textbook figure.
* **Every `id` must start with your topic id** (`s08-ah`). Set colours with SVG attributes, not CSS. No
  `paint-order`, stroked text, filters, `<foreignObject>` or images. Colour hook letters pink
  (`<tspan fill="#db2777" font-weight="800">`).
* Unit palette: u1 `#4338ca #312e81 #eef0ff #a5b4fc` · u2 `#0f766e #134e4a #e6f6f3 #a5ddd4` · u3 `#7c3aed #5b21b6
  #f3eeff #d8c8fb` · u4 `#1d4ed8 #1e3a8a #eaf0ff #bfd0fb` · u5 `#9a3412 #7c2d12 #fdf1ea #f3c9b1`.
* `figcaption`: `<span class="draw">Draw</span><b>Figure name.</b> one helpful line`.

## Writing rules

Simple English, short sentences, British spelling. Accurate to Sommerville 10th ed (Pressman where noted). No emoji;
✓ ✗ ⚠ ✎ → ★ are fine. Do not invent numbers. Put the exact textbook term in bold the first time.

## The 25 topics (question wording and marks exactly from the student's sheet)

### Unit 1 · class `u1`
**s01 Principles of agile methods** · Asked 3× (`rep3`)
- 2024 · Q2(c) · 08 — State the principles of agile method. Write a note on pair programming by listing its advantages.
- 2025 · Q2(a) · 10 — Discuss agile methods and its principles along with examples. Highlight the importance of scrum method and its benefits.
- 2026 · Q1(a) · 08 — Describe the principles of agile methods. What kinds of system can be successfully developed by Agile methods?
- Cover: agile manifesto idea, the 5 principles (Sommerville), example per principle, pair programming + advantages, systems suited to agile, and a short Scrum-benefits part (full Scrum is s02; point to it).

**s02 Scrum process** · Asked 3× (`rep3`)
- 2024 · Q1(c) · 08 — Explain SCRUM. Draw block diagram of the SCRUM process. List all the key characteristics of this process.
- 2025 · Q2(a) · 10 — Highlight the importance of scrum method and its benefits (combined with agile methods).
- 2026 · Q2(c) · 08 — Explain SCRUM. Draw block diagram of the SCRUM process. List all the key characteristics of this process.
- Cover: Scrum terms (product backlog, sprint, Scrum master, product owner, daily scrum, velocity, potentially shippable increment), sprint cycle block diagram, the three phases (outline planning, sprint cycles, project closure) as in the class slides, key characteristics, benefits.

**s03 Waterfall model** · Asked 3× (`rep3`)
- 2024 · Q1(b) · 06 — Explain the working of a waterfall model with a neat diagram. Mention the advantages and disadvantages of this model.
- 2025 · Q1(b) · 10 — Demonstrate the waterfall model and incremental model with real time example.
- 2026 · Q1(b) · 06 — Explain the Waterfall model with a neat process diagram. Why is waterfall model not appropriate for development of all types of systems?
- Cover: 5 phases diagram, each phase, advantages, disadvantages, when it is appropriate / why not for all systems, a real-time example (and for 2025 a short waterfall vs incremental comparison, pointing to s05).

**s04 Software engineering: definition, importance and attributes** · Asked 3× (`rep3`)
- 2024 · Q1(a) · 06 — Define Software Engineering. Discuss the four important attributes and ethical responsibilities that all software professional should have.
- 2025 · Q1(a) · 10 — Define Software & Software Engineering. Why is it important. Explain the Software Process in Software Engineering.
- 2026 · Q1(c) · 06 — Define software engineering? Why is software engineering important? What are the essential attributes of a good software?
- Cover: definitions of software and SE, importance, 4 attributes of good software, the software process (4 fundamental activities with a diagram), a short pointer to the 4 ethical responsibilities (full in s06; include the four in one line here too).

**s05 Incremental development model** · Asked 2× (`rep2`)
- 2025 · Q1(b) · 10 — Demonstrate the waterfall model and incremental model with real time example.
- 2026 · Q2(b) · 06 — Describe the incremental development model with advantages and disadvantages.
- Cover: diagram (outline description → concurrent specification/development/validation → initial/intermediate/final versions), how it works, advantages, disadvantages (problems), a real-time example, waterfall vs incremental table.

**s06 Code of ethics and ethical responsibilities** · Asked 2× (`rep2`)
- 2024 · Q1(a) · 06 — Discuss the four important attributes and ethical responsibilities that all software professional should have.
- 2025 · Q2(b) · 06 — What are the eight principles of software engineering code of ethics and professional practice.
- Cover: the 4 professional responsibilities (confidentiality, competence, intellectual property rights, computer misuse), the 8 ACM/IEEE principles with one line each, a one-line pointer to the 4 attributes in s04.

### Unit 2 · class `u2`
**s07 Functional and non-functional requirements + metrics** · Asked 3× (`rep3`)
- 2024 · Q3(a) · 08 — Define requirement. Explain functional and non-functional requirements. Mention the metrics for specifying non-functional requirements.
- 2025 · Q3(b) · 08 — (same wording)
- 2026 · Q4(a) · 08 — (same wording)
- Cover: definition of requirement (user vs system requirements briefly), functional, non-functional with the classification diagram (product, organisational, external), examples, the metrics table (speed, size, ease of use, reliability, robustness, portability with measures).

**s08 Requirements engineering process (spiral)** · Asked 3× (`rep3`)
- 2024 · Q3(b) · 06 — Illustrate the requirements engineering process with a neat labelled spiral view diagram.
- 2025 · Q3(a) · 06 — Explain the Requirements engineering process with a neat labelled spiral diagram.
- 2026 · Q3(b) · 06 — Explain the requirement engineering process with a neat spiral diagram.
- Cover: the spiral diagram (requirements elicitation, requirements specification, requirements validation; feasibility study, user/system requirements, prototyping, reviews, document), explanation of each activity, why it is a spiral.

**s09 Requirements validation** · Asked 3× (`rep3`)
- 2024 · Q4(b) · 06 — What is requirements validation? What different types of checks are carried out on the requirements in the requirements document during validation.
- 2025 · Q4(c) · 06 — What is requirement validation? What different types of checks are carried out on the requirements document during validation.
- 2026 · Q4(c) · 06 — (same as 2025)
- Cover: definition, why it matters (cost of fixing requirements errors), the 5 checks (validity, consistency, completeness, realism, verifiability), validation techniques (reviews, prototyping, test-case generation), problems.

**s10 SRS document (IEEE structure)** · Asked 3× (`rep3`)
- 2024 · Q4(a) · 08 — What is software requirement specification? Describe the structure of the requirements document and how it is organized based on IEEE standard.
- 2025 · Q3(c) · 06 — Define Requirement specification. Explain the structure of the IEEE software requirements specification document.
- 2026 · Q2(a) · 06 — Define Software requirements document. How is the document structured based on the IEEE standard? (asked under Unit I in 2026)
- Cover: definition, users of the document, the IEEE structure (introduction with purpose/scope/definitions/references/overview, general description, specific requirements, appendices, index) and Sommerville's chapter structure as a table, a diagram of the structure.

**s11 Use case modelling and sequence diagrams (interaction modelling)** · Asked 2× (`rep2`)
- 2024 · Q4(c) · 06 — Illustrate the use of use case modelling and sequence diagrams for Interaction modelling.
- 2025 · Q4(b) · 06 — Illustrate the use of use case modelling and sequence diagrams for Interaction modelling.
- Cover (Sommerville Ch 5): what interaction modelling is, use case diagram (actors, use cases; e.g. Mentcare "transfer data" or a library/ATM example), tabular use-case description, sequence diagram (lifelines, activations, messages; e.g. view patient information or ATM withdraw), how the two work together.

**s12 Translating the requirements (analysis) model into the design model** · Asked 2× (`rep2`)
- 2025 · Q6(b) · 06 — Discuss the process of translating the analysis model in to a software design. (asked under Unit III in 2025)
- 2026 · Q3(c) · 06 — With a neat diagram explain the concept of translating the requirements model into the design model.
- Cover (Pressman): the diagram with requirements-model elements on the left (scenario-based, class-based, flow-oriented, behavioural) mapped to the design pyramid on the right (data/class design, architectural design, interface design, component-level design), what each design layer uses, why the translation matters (quality, traceability).

### Unit 3 · class `u3`
**s13 Architectural views (4+1)** · Asked 3× (`rep3`)
- 2024 · Q5(b) · 08 — What are the different architectural views, and why are they important in software architecture?
- 2025 · Q5(b) · 10 — Mention four fundamental architectural views. Describe the client-server pattern with client-server architecture for a film library.
- 2026 · Q5(b) · 06 — What are the four fundamental architectural views useful for designing and documenting a system's architecture?
- Cover: logical, process, development, physical views (+ use cases, the "+1"), diagram, why views matter, and the client-server pattern with the film-library diagram (copy from cie2 t01).

**s14 Architectural patterns** · Asked 2× (`rep2`)
- 2024 · Q5(a) & Q6(c) · 06 / 06 — What are Architectural Patterns? Explain the organization of MVC with a neat diagram (06). Describe the Layered Architecture pattern with an example (06).
- 2026 · Q6(a) · 08 — What are architectural patterns? Describe any two architectural patterns with its advantages and disadvantages using relevant examples.
- Cover: definition, MVC (diagram, description, example, when used, adv/disadv), Layered (diagram, example, adv/disadv). Mention repository, client–server, pipe-and-filter in a short table only. Reuse cie2 t01.

**s15 Software reuse levels** · Asked 2× (`rep2`)
- 2024 · Q6(a) · 06 — "Software reuse is possible at a number of different levels". Justify.
- 2026 · Q5(c) · 06 — Illustrate with a diagram how software reuse is possible and achieved at different levels in software engineering.
- Reuse cie2 t03.

**s16 Design patterns** · Asked 2× (`rep2`)
- 2025 · Q5(a) · 10 — What do you mean by design pattern? Explain the essential elements and types of design pattern.
- 2026 · Q6(c) · 06 — What are design patterns? Explain the impact of patterns on object-oriented software design with an example.
- Cover: definition, 4 essential elements, types (GoF: creational, structural, behavioural, with examples of each), impact on OO design (reuse of proven solutions, shared vocabulary, loose coupling/flexibility, maintainability...), Observer example with diagram. Reuse cie2 t02.

**s17 Object-oriented design using UML** · Asked 2× (`rep2`)
- 2024 · Q5(c) · 06 — How does the Unified Modeling Language (UML) support object-oriented design?
- 2026 · Q6(b) · 06 — Describe the most important activities in the Object Oriented system Design process using UML.
- Cover (Sommerville 7.1): the 5 activities (understand and define context and interactions; design the architecture; identify the principal objects; develop design models; specify interfaces) with the UML model used in each (system context / use case, architecture/package, class, sequence and state diagrams, interface), weather-station example, how UML supports OOD (static vs dynamic models, common notation).

### Unit 4 · class `u4`
**s18 Test-driven development** · Asked 3× (`rep3`)
- 2024 · Q7(a) · 06 — Define Test-driven development (TDD) and explain its role in the software development process?
- 2025 · Q8(c) · 06 — Describe the fundamental Test-driven development process and the benefits of test-driven development.
- 2026 · Q7(b) · 07 — Describe the concept of Test-Driven Development (TDD). Discuss its advantages and challenges in agile environments.
- Reuse cie2 t04; add role in the development process and challenges in agile.

**s19 Legacy systems** · Asked 3× (`rep3`)
- 2024 · Q8(c) · 06 — Why is it better to reengineer the legacy systems instead of replacing them with new software systems?
- 2025 · Q7(c) · 06 — Discuss the elements of the legacy systems and their relationships. Why is it risky and expensive to replace legacy systems with new systems?
- 2026 · Q8(b) · 07 — What are legacy systems? Explain the components of a legacy system and the challenges associated with maintaining them.
- Reuse cie2 t05; add a clear "why reengineer instead of replace" section (reduced risk, reduced cost, keeps business rules...) and the reengineering process if space allows.

**s20 Types of software maintenance** · Asked 2× (`rep2`)
- 2024 · Q8(b) · 08 — Briefly describe the three main types of software maintenance. Why is it sometimes difficult to distinguish between them?
- 2026 · Q8(c) · 06 — Explain the different types of software maintenance. How do they impact the cost and reliability of software evolution?
- Cover (Sommerville 9.3): fault repairs, environmental adaptation, functionality addition (and the corrective/adaptive/perfective names), why hard to distinguish, impact on cost (maintenance usually costs more than development; most effort is adding functionality; why changes get more expensive over time) and reliability (every change can add faults, structure degrades, regression testing). Don't quote exact percentages unless you are sure of the 10th-edition figure.

**s21 Acceptance testing** · Asked 2× (`rep2`)
- 2024 · Q8(a) · 06 — With a neat diagram, Explain the six stages in the acceptance testing process.
- 2025 · Q8(b) · 06 — List the different types of user testing. Explain the Acceptance testing with a neat labeled process diagram.
- Cover (Sommerville 8.4): user testing types (alpha, beta, acceptance), the 6-stage process diagram with outputs (test criteria, test plan, tests, test results, testing report), each stage explained, acceptance testing in agile.

**s22 Component and interface testing** · Asked 2× (`rep2`)
- 2024 · Q7(c) · 06 — Define Component Testing. List the general guidelines for interface testing.
- 2025 · Q8(a) · 08 — What are the three stages of development testing? List the common interface errors and explain how component or interface testing is used to detect interface errors?
- Cover (Sommerville 8.1): the three stages (unit, component, system testing), component testing definition with the interface diagram (components A, B, C and test cases), the 4 interface types, the 3 interface error classes, the 5 interface-testing guidelines.

### Unit 5 · class `u5`
**s23 Risk management** · Asked 3× (`rep3`)
- 2024 · Q9(a) & Q10(a) · 06 / 06 — List different types of risks (06). Illustrate the examples of common project, product, and business risks (06).
- 2025 · Q9(a) & Q10(c) · 08 / 06 — Key components of a risk management plan (08). Explain the risk management process with an activity diagram and elaborate on risk identification (06).
- 2026 · Q9(b) · 07 — Explain the steps involved in Risk Management for a software project. Illustrate with an example how risks can be identified, analyzed, and mitigated.
- Reuse cie2 t07 heavily (it is the model). Add: examples table of common risks with their type (staff turnover, management change, hardware unavailability, requirements change, specification delays, size underestimate, CASE tool underperformance, technology change, product competition), a "risk management plan: key components" section built from the process, and one worked example running a single risk through identify → analyse → plan → monitor.

**s24 Reviews and inspections** · Asked 3× (`rep3`)
- 2024 · Q10(c) · 06 — Explain the software review process and Write inspection checklist.
- 2025 · Q9(b) · 06 — Describe the purpose and benefits of conducting reviews and inspections in the software development process. How do these practices enhance software quality?
- 2026 · Q10(c) · 06 — Explain the purpose of software reviews and inspections. How do they contribute to maintaining software quality throughout the development process?
- Cover (Sommerville Ch 24): purpose, the review process diagram (pre-review activities: planning, individual preparation; review meeting; post-review activities: error correction, improvement actions, follow-up checks), program inspections, the inspection checklist table (data, control, input/output, interface, storage management, exception management faults with example checks), benefits, how they enhance quality across the lifecycle.

**s25 Software pricing and quality attributes** · Asked 2× (`rep2`)
- 2024 · Q10(b) · 08 — Discuss the factors affecting software pricing and list all software quality attributes.
- 2025 · Q10(a) · 06 — Describe the factors that affect software pricing. Define the "pricing to win" approach in software pricing.
- Reuse cie2 t08 and the attributes table from t11.

## When you finish

Report briefly: files and page counts, the hook sentences you used, and anything you were unsure about.
