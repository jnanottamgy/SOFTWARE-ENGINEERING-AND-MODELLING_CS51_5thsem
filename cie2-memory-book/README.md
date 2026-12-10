# SE&M (CS51) — CIE-2 Memory Book

The CIE-2 exam answers (11 topics) rebuilt for memorising: colour-coded answers, an abbreviation sentence for every
list, redrawn diagrams, 5-mark answer plans, exam traps, a fill-in recall test and fold-over flashcards.

| File | Contents |
|---|---|
| `SEM_CIE2_Memory_Book.pdf` | The whole book: how to use it, contents, memory map (every hook on two pages), 11 topics, diagrams checklist, recall test, flashcards |

CIE-2 portion: Unit 3 from architectural patterns, Unit 4, Unit 5 (project management and planning).
Software quality is included briefly but marked as outside the CIE-2 portion.

## Colour code

| Colour | Meaning |
|---|---|
| Blue | Definition, write it word for word |
| Pink | Memory hook (abbreviation sentence); pink letters in the text point back to it |
| Green | Advantages and benefits |
| Red | Disadvantages, problems, exam traps |
| Amber | Example to quote |
| Yellow box | Think of it like (everyday analogy) |
| Slate | How to write the answer for 5 or 10 marks |

## Rebuilding

`source/` holds one HTML fragment per topic (`fragments/t01.html` … `t11.html`), the stylesheet, and the build
scripts (Chromium via Playwright, pypdf, poppler-utils). `gen.py` generates the cover, front matter, memory map,
recall test and flashcards; the hook sentences live there and `check.py` verifies the topics use the same ones.

```sh
cd source
python3 build.py --only t04   # preview one topic as PNG sheets in preview/t04/
python3 build.py              # build out/SEM_CIE2_Memory_Book.pdf
python3 check.py              # hooks match, ids unique, fonts embedded
```
