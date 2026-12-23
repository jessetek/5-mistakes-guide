#!/usr/bin/env python3
"""Finds pages that still quote last month's Redfin numbers after the city stats move to a new month.

    python3 seo-engine/tools/stale_stats.py seo-engine/data/redfin-city-stats-2026-10.json

Pass the PREVIOUS month's file. Prints page: old number | sentence. Read every line: Zillow values can match by
chance, and a table that names its month is still true. Fix undated claims, "my market guide says" claims, and
anything that ranks cities (slowest, fastest, most room to negotiate), because the ranking can flip.
Why: the 2026-12-23 run updated the stat blocks but left articles saying Montebello was slowest when it was Pico Rivera.
"""
import glob, html, json, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
os.chdir(ROOT)
OLD = json.load(open(sys.argv[1]))
NEW = json.load(open('seo-engine/data/redfin-city-stats.json'))
old, new = OLD['cities'], NEW['cities']


def short(x):
    return '$' + f'{x / 1e6:.2f}'.rstrip('0').rstrip('.') + 'M' if x >= 999500 else f'${round(x / 1000)}K'


def forms(p):
    return {short(p), f'${p:,}', f'${round(p, -3):,}', f'${p / 1e6:.2f} million'}


fresh = set().union(*[forms(v['median_sale_price']) for v in new.values()])
total = 0
for f in sorted(glob.glob('public/**/*.html', recursive=True)):
    t = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', open(f, encoding='utf-8').read(), flags=re.S)
    t = html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'</(p|li|tr|h\d|div|summary)>', '\n', t)))
    seen = set()
    for line in re.split(r'\n|(?<=[a-z)]\.) ', t):
        line = re.sub(r'\s+', ' ', line).strip()
        hits = [OLD['period']] if OLD['period'] in line else []
        for c in new:
            if c not in old or not (c.replace('-', ' ') in line.lower() or c in f):
                continue
            hits += [v for v in forms(old[c]['median_sale_price']) - fresh if re.search(re.escape(v) + r'(?![\d,])', line)]
            d = old[c]['median_days_on_market']
            if d != new[c]['median_days_on_market'] and re.search(rf'(?<!to )\b{d}[ -]days?\b', line):
                hits.append(f'{d} days')
        if hits and line not in seen:
            seen.add(line)
            total += 1
            print(f'{f}: {", ".join(sorted(set(hits)))} | {line[:170]}')
print(f'{total} lines to read')
