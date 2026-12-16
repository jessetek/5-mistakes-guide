#!/usr/bin/env python3
"""Puts the broker's name next to Jesse's license number on every page (2026-12-15).
Why: California rule 10 CCR 2773 says an agent's website must show the responsible broker's name as currently licensed.
Jesse is with Realty of America, the name ROA California Inc. is licensed to use (DRE 02248657, checked on the DRE site).
If he changes brokerage, edit NAME and NUM and run it again:  python3 seo-engine/tools/broker_line.py"""
import glob, os, re
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'); NAME, NUM = 'Realty of America', '02248657'
n, miss = 0, []
for f in glob.glob(R + '/public/**/*.html', recursive=True) + [R + '/seo-engine/templates/post.html']:
    s = open(f, encoding='utf8', newline='').read(); t = re.sub(r' ?<span class="f-dre f-bro">.*?</span>', '', s)
    vis = re.sub(r'<!--.*?-->|<(script|style)\b.*?</\1>', lambda m: ' ' * len(m[0]), t, flags=re.S)
    k = '<span class="f-dre">DRE #02133131</span>'
    if k in vis: i = vis.rindex(k) + len(k); t = t[:i] + f' <span class="f-dre f-bro">{NAME}, DRE #{NUM}</span>' + t[i:]
    elif re.search(r'(class="(?:legal|foot|footer)">[^<]*?DRE #02133131)(?: · Realty[^·<]*)?( ·)', t):   # listing pages and the guide
        t = re.sub(r'(class="(?:legal|foot|footer)">[^<]*?DRE #02133131)(?: · [^·<]*DRE #\d+)?( ·)', rf'\1 · {NAME}, DRE #{NUM}\2', t)
    else: miss.append((os.path.relpath(f, R + '/public'), [vis[max(0, m.start() - 70):m.end() + 40].replace('\n', ' ') for m in re.finditer('02133131', vis)][-1:]))
    if t != s: open(f, 'w', encoding='utf8', newline='').write(t); n += 1
print(n, 'pages changed. Pages with no standard footer, check by hand:'); [print(' ', *m) for m in miss]
