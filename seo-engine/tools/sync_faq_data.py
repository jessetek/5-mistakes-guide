#!/usr/bin/env python3
"""Make each page's hidden FAQPage answers say the same thing as the answers on the page.
Run after editing any visible answer by hand:  python3 seo-engine/tools/sync_faq_data.py [--write]"""
import re, json, html, sys, pathlib
PUB = pathlib.Path(__file__).resolve().parents[2] / 'public'
cl = lambda t: re.sub(r'\s+([.,])', r'\1', re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t)))).strip()
nq = lambda t: re.sub(r'[^a-z0-9]', '', cl(t).lower())
def visible(s):
    b = re.sub(r'<!--.*?-->', '', re.sub(r'<(script|style|svg)\b.*?</\1>', '', s, flags=re.S), flags=re.S); d = {}
    for m in re.finditer(r'<(h3|summary|button)\b[^>]*>((?:(?!</\1>).)*?)</\1>(.*?)(?=<h[234]\b|<summary|<button|<div class="ca-more"|</section>|</details>|<footer)', b, re.S):
        if '?' in m[2]: d.setdefault(nq(re.sub(r'\?.*', '?', m[2], flags=re.S)), re.sub(r'\s*\+$', '', cl(m[3])))
    return d
n = 0
for f in sorted(PUB.rglob('*.html')):
    s = f.read_text()
    if '"FAQPage"' not in s: continue
    v = visible(s)
    def fix(m):
        global n
        try: j = json.loads(m[2])
        except Exception: return m[0]
        ch = []
        def walk(x):
            if isinstance(x, list): [walk(y) for y in x]
            elif isinstance(x, dict):
                if x.get('@type') == 'Question' and isinstance(x.get('acceptedAnswer'), dict):
                    a = v.get(nq(x['name'])); old = x['acceptedAnswer'].get('text', '')
                    if a and 40 < len(a) < 1200 and nq(a) != nq(old): ch.append((x['name'], old, a)); x['acceptedAnswer']['text'] = a
                else: [walk(y) for y in x.values()]
        walk(j)
        if not ch: return m[0]
        n += len(ch); [print(f.relative_to(PUB), '|', q) for q, _, _ in ch]
        return m[1] + '\n' + json.dumps(j, indent=2, ensure_ascii=False) + '\n' + m[3]
    t = re.sub(r'(<script type="application/ld\+json"[^>]*>)(.*?)(</script>)', fix, s, flags=re.S)
    if t != s and '--write' in sys.argv: f.write_text(t)
print(n, 'answers', 'updated' if '--write' in sys.argv else 'differ')
