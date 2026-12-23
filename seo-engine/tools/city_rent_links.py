#!/usr/bin/env python3
"""City guides: refresh the typical rent from data/zillow-rent-condo.json, and link the rent vs own and condo vs house pages (2026-12-15).
Safe to run again after new data: python3 seo-engine/tools/city_rent_links.py"""
import glob, html, json, os, re
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PUB = os.path.join(os.path.dirname(R), 'public'); J = json.load(open(R + '/data/zillow-rent-condo.json')); D = J['cities']
MON = __import__('datetime').date.fromisoformat(J['month']).strftime('%B %Y')
slug = {c.lower().replace(' ', '-'): c for c in D}; n = a = b = big = 0; miss = []
RL = ' <a href="/insights/rent-vs-buy-by-city-los-angeles-orange-county">Compare every city</a>'; CL = ' <a href="/insights/condo-vs-house-prices-los-angeles-orange-county">Condo and house prices in every city</a>'
for f in sorted(glob.glob(PUB + '/neighborhoods/*.html')):
    s = t = open(f, encoding='utf8').read(); c = slug.get(os.path.basename(f)[:-5]); v = c and D[c].get('rent')
    m = re.search(r'data-hub-rent="(\d+)"', s)
    if m and v:
        old, new = int(m[1]), round(v['now']); ch = (v['now'] / v['y1'] - 1) * 100 if v['y1'] else None
        s = s.replace(f'data-hub-rent="{old}"', f'data-hub-rent="{new}"').replace(f'<div class="hub-rent-n">${old:,}<small>', f'<div class="hub-rent-n">${new:,}<small>')
        s, k = re.subn(r'Typical asking rent, \w+ 2026 \(Zillow\)\.(?: That is [+-]?[\d.]+% from a year ago\.)? Over a year that is \$[\d,]+ in rent\.(?: <a href="/insights/rent-vs-buy[^>]*>[^<]*</a>)?',
                       f'Typical asking rent, {MON} (Zillow).' + (f' That is {ch:+.1f}% from a year ago.' if ch is not None else '') + f' Over a year that is ${new*12:,} in rent.' + RL, s); a += k
        big = max(big, abs(new / old - 1)); n += 1
        if f'${old:,}' in s and old != new: miss.append((c, old))
    elif m: miss.append((os.path.basename(f), 'no rent in file'))
    s, k = re.subn(r'(A (?:house|condo) costs about \$[\d,]+ more than a (?:condo|house) here\.)(?: <a href="/insights/condo-vs[^>]*>[^<]*</a>)?', r'\1' + CL, s); b += k
    if s != t: open(f, 'w', encoding='utf8').write(s)
print(n, 'rents,', a, 'rent links,', b, 'condo links, biggest change', f'{big:.1%}', miss)
# the "73rd of 104 for typical rent" line, ranked again on the numbers now on the pages
P = {f: open(f, encoding='utf8').read() for f in glob.glob(PUB + '/neighborhoods/*.html')}; rent = {f: int(m[1]) for f, s in P.items() if (m := re.search(r'data-hub-rent="(\d+)"', s))}
o = lambda k: f"{k}{'th' if 10 <= k % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(k % 10, 'th')}"; LI = re.compile(r'<b>\d+(?:st|nd|rd|th) of \d+</b> for typical rent \(\$[\d,]+ a month\)'); q = 0
for f, s in P.items():
    if f not in rent: continue
    t, k = LI.subn(f'<b>{o(1 + sum(v > rent[f] for v in rent.values()))} of {len(rent)}</b> for typical rent (${rent[f]:,} a month)', s); q += k
    if t != s: open(f, 'w', encoding='utf8').write(t)
print(len(rent), 'cities with rent,', q, 'ranks written')
