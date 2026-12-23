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
# the map labels and the downloads are not html, and the 2026-12-23 pass missed them the first time
for x in json.load(open('public/data/service-area.json'))['features']:
    p = x['properties']
    if p['slug'] in new and p.get('value', '').startswith('Median') and p['value'] != 'Median ' + short(new[p['slug']]['median_sale_price']):
        total += 1
        print(f'public/data/service-area.json: {p["slug"]} shows {p["value"]}')
# the payment calculator's starting price sits in an attribute, so the text scan above cannot see it
for f in glob.glob('public/neighborhoods/*.html'):
    c = os.path.basename(f)[:-5]
    m = re.search(r'data-citypay[^>]*? data-median="(\d+)"', open(f, encoding='utf-8').read())
    if m and c in new and int(m[1]) != round(new[c]['median_sale_price'] / 1000) * 1000:
        total += 1
        print(f'{f}: calculator starts at {m[1]} (run servicemap/apply_redfin.py)')
for f in glob.glob('public/downloads/*.csv'):
    t = open(f, encoding='utf-8').read()
    hits = [c for c in new if c in old and old[c]['median_sale_price'] != new[c]['median_sale_price'] and re.search(rf'\b{old[c]["median_sale_price"]}\b', t)]
    if hits:
        total += 1
        print(f'{f}: old prices for {len(hits)} cities')
print(f'{total} lines to read')
