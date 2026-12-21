#!/usr/bin/env python3
"""Site QC fixes from the 2026-12-20 crawl (Jessetek/runs/site-qc-2026-12-20.md). Safe to run again.

1. Schema name: "Jesse Onate" (no ñ) inside every JSON-LD block, so Google's business data matches the
   citations rule. Visible titles and the logo keep the ñ.
2. Footer legal line: Privacy, Terms, Accessibility and "Working with Jesse" (/jesse-vs-typical-realtor),
   which had no links pointing at them (orphans Google never found).
3. /guide-pdf is the printable copy of /guide: noindex, canonical to /guide.
4. /videos: uploadDate was a 2024-01-01 placeholder. The real date is the timestamp inside each file's
   storage id (first 8 hex chars of a 24-char object id are Unix seconds).
5. Dead C.A.R. purchase agreement PDF link (now redirects to car.org/Notauthorized) points to C.A.R.'s
   standard forms page instead.
"""
import datetime as dt, glob, os, re
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); P = R + '/public/'
files = glob.glob(P + '**/*.html', recursive=True) + [R + '/seo-engine/templates/post.html']
LEGAL = ('<p class="f-legal"><a href="/privacy">Privacy</a> <a href="/terms">Terms</a> '
         '<a href="/accessibility">Accessibility</a> <a href="/jesse-vs-typical-realtor">Working with Jesse</a></p>')
LEGAL_CSS = ('<style id="fLegal">.footer-bot{flex-wrap:wrap}.f-legal{flex:0 0 100%;order:2;margin:10px 0 0;font-size:13px}.f-legal a{color:inherit;opacity:.75;margin-right:16px;text-decoration:none;white-space:nowrap}.f-legal a:hover{opacity:1;text-decoration:underline}</style>')
CAR_OLD = 'https://www.car.org/-/media/CAR/Documents/Transaction-Center/PDF/Standard-Forms/RPA_12-2022.pdf'
CAR_NEW = 'https://www.car.org/transactions/standardforms'
def ld_fix(m): return m[0].replace('Jesse Oñate', 'Jesse Onate')
def oid_date(m):
    ts = int(m[2][:8], 16); return m[1] + dt.datetime.fromtimestamp(ts, dt.timezone.utc).strftime('%Y-%m-%d')
stats = dict.fromkeys(['ld', 'legal', 'video', 'car', 'guidepdf'], 0)
for f in files:
    s = open(f).read(); o = s
    s = re.sub(r'<script type="application/ld\+json">.*?</script>', ld_fix, s, flags=re.S)
    if s != o: stats['ld'] += 1
    if '<div class="footer-bot">' in s and 'class="f-legal"' not in s:
        s = s.replace('<div class="footer-bot">', '<div class="footer-bot">\n    ' + LEGAL, 1)
        s = s.replace('</head>', LEGAL_CSS + '\n</head>', 1); stats['legal'] += 1
    if f.endswith('/videos.html'):
        # each VideoObject lists uploadDate right before contentUrl, which holds .../media/<24 hex id>
        s, n = re.subn(r'("uploadDate":\s*")[^"]*(",\s*"contentUrl":\s*"[^"]*/media/)([0-9a-f]{24})',
                       lambda m: m[1] + dt.datetime.fromtimestamp(int(m[3][:8], 16), dt.timezone.utc).strftime('%Y-%m-%d') + m[2] + m[3], s)
        stats['video'] += n
    if CAR_OLD in s:
        s = s.replace(f'{CAR_OLD}" rel="nofollow noopener" target="_blank">C.A.R. Residential Purchase Agreement (RPA)',
                      f'{CAR_NEW}" rel="nofollow noopener" target="_blank">C.A.R. standard forms, including the Residential Purchase Agreement (RPA)'); stats['car'] += 1
    if f.endswith('/guide-pdf.html'):
        s = s.replace('<meta name="robots" content="index,follow,max-image-preview:large">', '<meta name="robots" content="noindex,follow">')
        s = s.replace('<link rel="canonical" href="https://jessetek.net/guide-pdf">', '<link rel="canonical" href="https://jessetek.net/guide">'); stats['guidepdf'] += s != o
    if s != o: open(f, 'w').write(s)
# the article engine's publisher name
e = R + '/seo-engine/tools/engine.py'; s = open(e).read()
open(e, 'w').write(s.replace("'name': 'Jesse Oñate Real Estate'", "'name': 'Jesse Onate Real Estate'"))
print(stats)
