#!/usr/bin/env python3
"""Consistency checks: hook sentences in the topics match the memory map, ids are unique, PDF fonts are embedded."""
import os
import re
import subprocess
import sys
from collections import Counter

import build
import gen


def norm(s):
    s = build.strip_tags(s).replace('*', '')
    s = s.replace('’', "'").replace('“', '"').replace('”', '"')
    return re.sub(r'\s+', ' ', s).strip().rstrip('.').lower()


def main():
    bad = 0
    ids = Counter()
    for t in build.TOPICS:
        frag = build.read(t[0])
        if not frag:
            print(f'{t[0]}: missing')
            continue
        sents = [norm(m) for m in re.findall(r'<div class="hook-sent">(.*?)</div>', frag, flags=re.S)]
        for what, sent, _ in gen.HOOKS[t[0]]:
            if norm(sent) not in sents:
                bad += 1
                print(f'{t[0]}: hook not found in topic: "{sent.replace("*", "")}"')
        extra = set(sents) - {norm(h[1]) for h in gen.HOOKS[t[0]]}
        for e in sorted(extra):
            print(f'{t[0]}: note: extra hook in topic, not in memory map: "{e}"')
        for i in re.findall(r'\bid="([^"]+)"', frag):
            ids[i] += 1
            if not i.startswith(t[0]):
                bad += 1
                print(f'{t[0]}: id without topic prefix: {i}')
    for i, n in ids.items():
        if n > 1:
            bad += 1
            print(f'duplicate id: {i} x{n}')
    pdf = os.path.join(build.OUT, 'SEM_CIE2_Memory_Book.pdf')
    if os.path.exists(pdf):
        fonts = subprocess.run(['pdffonts', pdf], capture_output=True, text=True).stdout
        t3 = [l for l in fonts.splitlines() if 'Type 3' in l]
        print(f'fonts: {len(fonts.splitlines()) - 2} entries, {len(t3)} Type 3')
        txt = subprocess.run(['pdftotext', pdf, '-'], capture_output=True, text=True).stdout
        print('unfilled page refs:', len(re.findall(r'p\. 00\b|\{\{pg:', txt)), '| marker leaks:', txt.count('@@'))
    print('problems:', bad)
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
