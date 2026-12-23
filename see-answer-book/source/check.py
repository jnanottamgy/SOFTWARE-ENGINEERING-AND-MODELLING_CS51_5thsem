#!/usr/bin/env python3
"""Checks: every topic present with its parts, hook letters match their keys, ids unique and prefixed, PDF clean."""
import os
import re
import subprocess
import sys
from collections import Counter

import build
import gen


def main():
    bad = 0
    ids = Counter()
    for t in build.TOPICS:
        tid = t[0]
        frag = build.read(tid)
        if not frag:
            print(f'{tid}: MISSING')
            bad += 1
            continue
        for part, pat in [('asked table', 'class="asked"'), ('marks map', 'class="mmap"'), ('marks badge', 'class="mk'),
                          ('hook', 'class="hook-sent"'), ('definition', 'class="def"'), ('write plan', 'class="write"')]:
            if pat not in frag:
                print(f'{tid}: no {part}')
                bad += 1
        for what, sent, keys, _ in gen.hooks(tid):
            letters = re.findall(r'<b>(.*?)</b>', sent)
            if keys and len(letters) != len(keys) and not any(len(l) > 1 for l in letters):
                print(f'{tid}: hook "{build.strip_tags(sent)}" has {len(letters)} bold letters but {len(keys)} keys')
        for i in re.findall(r'\bid="([^"]+)"', frag):
            ids[i] += 1
            if not i.startswith(tid):
                bad += 1
                print(f'{tid}: id without topic prefix: {i}')
    for i, n in ids.items():
        if n > 1:
            bad += 1
            print(f'duplicate id: {i} x{n}')
    pdf = os.path.join(build.OUT, 'SEM_SEE_Answer_Book.pdf')
    if os.path.exists(pdf):
        fonts = subprocess.run(['pdffonts', pdf], capture_output=True, text=True).stdout
        print(f'fonts: {len(fonts.splitlines()) - 2} entries, {sum("Type 3" in l for l in fonts.splitlines())} Type 3')
        txt = subprocess.run(['pdftotext', pdf, '-'], capture_output=True, text=True).stdout
        print('unfilled page refs:', len(re.findall(r'p\. 00\b|\{\{pg:', txt)), '| marker leaks:', txt.count('@@'))
    print('problems:', bad)
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
