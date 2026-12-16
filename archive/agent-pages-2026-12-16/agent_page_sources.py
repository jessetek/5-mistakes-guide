#!/usr/bin/env python3
"""Agent pages: link the Redfin number to its Redfin page, show the month, date the FAQ data. Safe to run again."""
import json, re, glob
D = json.load(open('seo-engine/data/redfin-city-stats.json'))['cities']
for f in sorted(glob.glob('public/real-estate-agent-*.html')):
    slug = f.split('agent-')[1][:-5]; s = open(f).read()
    s = re.sub(r'(market snapshot: )Redfin median', lambda m: f'{m[1]}<a href="{D[slug]["url"]}" target="_blank" rel="noopener">Redfin</a> median', s)
    s, n = re.subn(r'(three months ending October 2026)(?: · 2026)? · (<a[^>]*>full)', r'\1 · Updated December 2026 · \2', s)
    if '"FAQPage"' in s and not re.search(r'"@type": ?"FAQPage",\s*"dateModified"', s):
        s = re.sub(r'("@type": ?"FAQPage",)', r'\1"dateModified":"2026-12-15",', s, count=1)
    open(f, 'w').write(s); print(slug, n, 'redfin.com/city' in s, 'dateModified' in s)
