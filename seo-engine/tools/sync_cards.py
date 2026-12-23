#!/usr/bin/env python3
"""Article cards on /insights must quote the same numbers as the article (2026-12-23).
A card whose number is not in its article gets the article's own description. Run after a data refresh.
  python3 seo-engine/tools/sync_cards.py          fix the cards
  python3 seo-engine/tools/sync_cards.py --check  only list them (exit 1 if any)"""
import html, os, re, sys
PUB = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'public')
IDX = PUB + '/insights/index.html'; s = open(IDX, encoding='utf8').read(); bad = []
plain = lambda x: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]*>', '', x))).strip()
NUM = r'\$[\d.,]*\d[KM]?|\d[\d.]*%|(?:January|February|March|April|May|June|July|August|September|October|November|December) \d{4} data'
def card(m):
    f = f'{PUB}/insights/{m[1]}.html'; ps = list(re.finditer(r'(<p[^>]*>)(.*?)(</p>)', m[0], re.S))
    if not ps or not os.path.exists(f): return m[0]
    a = open(f, encoding='utf8').read(); body = plain(a); d = html.unescape(re.search(r'name="description" content="([^"]*)"', a)[1])
    p = ps[-1]; c = plain(p[2]); miss = [x for x in re.findall(NUM, c) if x not in d and not re.search(re.escape(x) + r'(?![\d%])', body)]
    if not miss: return m[0]
    bad.append((m[1], miss)); return m[0][:p.start(2)] + html.escape(d, quote=False) + m[0][p.end(2):]
t = re.sub(r'<a[^>]*href="/insights/([a-z0-9-]+)"[^>]*>.*?</a>', card, s, flags=re.S)
# the RSS feed carries the same descriptions
FEED = PUB + '/insights/feed.xml'; fs = open(FEED, encoding='utf8').read()
def item(m):
    f = f'{PUB}/insights/{m[2]}.html'
    if not os.path.exists(f): return m[0]
    d = html.unescape(re.search(r'name="description" content="([^"]*)"', open(f, encoding='utf8').read())[1])
    if set(re.findall(NUM, html.unescape(m[4]))) == set(re.findall(NUM, d)): return m[0]
    bad.append((m[2], 'feed')); return m[1] + m[3] + html.escape(d, quote=False) + m[5]
ft = re.sub(r'(<link>https://[^<]*/insights/([a-z0-9-]+)</link>)((?:(?!</item>).)*?<description>)(.*?)(</description>)', item, fs, flags=re.S)
for b in bad: print(*b)
print(len(bad), 'cards out of date')
if '--check' in sys.argv: sys.exit(bool(bad))
if ft != fs: open(FEED, 'w', encoding='utf8').write(ft)
if t != s: open(IDX, 'w', encoding='utf8').write(t)
