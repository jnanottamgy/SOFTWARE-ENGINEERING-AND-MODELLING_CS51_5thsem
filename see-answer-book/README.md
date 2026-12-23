# SE&M (CS51 / 23CS51) — SEE Answer Book

Model answers for every topic repeated in the SEE papers of 2024, 2025 and 2026 (25 topics), unit-wise.

| File | Contents |
|---|---|
| `SEM_SEE_Answer_Book.pdf` | How the book works, contents, memory map (every hook), 25 answers, diagrams checklist, recall test |

Each answer starts with the exact questions asked and their marks, then a **marks map** (what to write for 6, 7, 8 or
10 marks); every section heading carries its share of marks. Lists are turned into memory sentences, and diagrams
are drawn to be easy to reproduce. Colour code: blue definition, pink memory hook, green advantages, red
disadvantages and traps, amber example, yellow analogy, slate how to write it.

## Rebuilding

```sh
cd source
python3 build.py --only s08   # preview one topic
python3 build.py              # out/SEM_SEE_Answer_Book.pdf
python3 check.py              # every topic has its parts, hooks match, ids unique, fonts embedded
```
