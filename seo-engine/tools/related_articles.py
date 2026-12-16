#!/usr/bin/env python3
"""Keep reading: five links to other articles at the end of every insights article (2026-12-15).
Why: before this, no article linked out of a set spot, so new pages had one or two links pointing at them and Google skipped them.
Picks by shared words (title, description, headings), then makes sure every article gets at least MIN links in. Runs by itself after `engine.py build` and `wire`.
Safe to run again: python3 seo-engine/tools/related_articles.py"""
import collections, glob, html, math, os, re
PUB = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'public'); N, MIN = 5, 3
STOP = set('a an and are as at be before by can do does for from get how i if in is it los angeles orange county la ca california jesse onate oñate of on or our socal southern southeast the this to what when where which who why will with you your my me vs 2026 2027 city cities home homes house houses guide questions people ask one thing week'.split())
OLD = re.compile(r'rate-watch|spring-buying|may-2026|summer|fall-20')   # dated pages get links only if nothing else fits
def run(quiet=False):
    D = {}
    for f in sorted(glob.glob(PUB + '/insights/*.html')):
        k = os.path.basename(f)[:-5]; s = open(f, encoding='utf8').read()
        if k == 'index' or 'class="post-cta"' not in s or 'noindex' in s[:6000]: continue
        s0 = re.sub(r'<!-- next:start -->.*?<!-- next:end -->\n*', '', s, flags=re.S); t = html.unescape(re.search(r'<title>(.*?)</title>', s0)[1]).split(' | ')[0]
        desc = html.unescape(re.search(r'<meta name="description" content="([^"]*)"', s0)[1]); h2 = ' '.join(re.sub('<[^>]+>', '', x) for x in re.findall(r'<h2[^>]*>(.*?)</h2>', s0, re.S))
        w = lambda x: [y[:6] for y in re.findall(r'[a-zñ]{3,}', x.lower()) if y not in STOP]
        D[k] = dict(f=f, s=s, s0=s0, t=t, v=collections.Counter(w(t) * 3 + w(k.replace('-', ' ')) * 2 + w(desc) + w(h2)), out=set(re.findall(r'href="/insights/([a-z0-9-]+)"', re.sub(r'<(footer|nav)\b.*?</\1>', '', s0, flags=re.S))))
    df = collections.Counter(x for d in D.values() for x in d['v']); n = len(D)
    for d in D.values(): d['x'] = {a: c * math.log(n / df[a]) for a, c in d['v'].items()}; d['n'] = math.sqrt(sum(v * v for v in d['x'].values())) or 1
    sim = lambda a, b: sum(v * D[b]['x'].get(k, 0) for k, v in D[a]['x'].items()) / D[a]['n'] / D[b]['n'] * (.35 if OLD.search(b) else 1)
    R = {a: sorted((b for b in D if b != a), key=lambda b: (-sim(a, b), b)) for a in D}; pick = {a: R[a][:N] for a in D}; inn = lambda: collections.Counter(b for p in pick.values() for b in p)
    for b in sorted(x for x in D if not OLD.search(x)):                        # give thin pages a home on the closest articles, swapping out a page that already has plenty
        for a in sorted((a for a in D if a != b), key=lambda a: (-sim(a, b), a)):
            c = inn()
            if c[b] >= MIN: break
            if b in pick[a]: continue
            rich = [x for x in pick[a][1:] if c[x] > MIN + 1]
            if rich: pick[a] = [x for x in pick[a] if x != max(rich, key=lambda x: (c[x], x))] + [b]
    ch = 0
    for a, d in D.items():
        li = ''.join(f'<li><a href="/insights/{b}">{html.escape(D[b]["t"], quote=False)}</a></li>' for b in pick[a])
        t = d['s0'].replace('  <div class="post-cta"', f'<!-- next:start -->\n  <nav class="post-next" aria-label="Keep reading"><b>Keep reading</b><ul>{li}</ul></nav>\n<!-- next:end -->\n  <div class="post-cta"', 1)
        if t != d['s']: open(d['f'], 'w', encoding='utf8').write(t); ch += 1
    c = inn()
    if not quiet: print(n, 'articles,', ch, 'changed; fewest links in', min(c[k] for k in D), 'most', max(c.values()))
    return pick
if __name__ == '__main__':
    for a, p in run().items(): print(a, '->', ', '.join(p)) if os.environ.get('SHOW') else None
