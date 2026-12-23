#!/usr/bin/env python3
"""Move new Zillow numbers into the live city guides without losing anything added to those pages since they were built.
    python3 servicemap/refresh_guides.py <folder with the OLD zillow_zhvi.json and zillow_extra.json> [--write]
How: it builds every guide twice in scratch copies, once from the old numbers and once from the new. The difference between those two
is the number change, and it is merged word by word into the live page. Where the live page was edited in the same spot, the live words
stay and only the numbers move; anything it cannot settle is printed and left alone. Without --write it only reports."""
import glob, json, os, re, shutil, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); OLD = sys.argv[1]; WRITE = '--write' in sys.argv
TOK = re.compile(r'\s+|<[^>]*>|[^\s<]+')
enc = lambda s: ''.join(json.dumps(t) + '\n' for t in TOK.findall(s))
dec = lambda s: ''.join(json.loads(l) for l in s.splitlines())
NUM = re.compile(r'\d')
MONTHS = 'January February March April May June July August September October November December'.split()


def build(tmp, old):
    shutil.copytree(ROOT, tmp, ignore=shutil.ignore_patterns('.git', '*.mp4', 'node_modules', 'archive'))
    if old:
        for f in ('zillow_zhvi.json', 'zillow_extra.json'): shutil.copy(os.path.join(OLD, f), os.path.join(tmp, 'servicemap', f))
    subprocess.run([sys.executable, 'servicemap/build_guides.py'], cwd=tmp, check=True, capture_output=True)


def settle(live, base, new):
    """One conflict: lists of tokens. Returns merged tokens or None."""
    if not live: return live                                       # the live page removed this part on purpose
    if len(live) == len(new) and all(a == b or NUM.search(a) or a.strip('.,') in MONTHS for a, b in zip(live, new)): return new
    return None


with tempfile.TemporaryDirectory() as t:
    A, B = os.path.join(t, 'a'), os.path.join(t, 'b'); build(A, True); build(B, False); n = merged = 0; left = []; done = []
    for f in sorted(glob.glob(os.path.join(ROOT, 'public/neighborhoods/*.html'))):
        rel = os.path.relpath(f, ROOT); txt = [open(p, encoding='utf8').read() for p in (f, os.path.join(A, rel), os.path.join(B, rel))]
        if txt[1] == txt[2]: continue
        ps = []
        for i, s in enumerate(txt):
            p = os.path.join(t, f'm{i}'); open(p, 'w', encoding='utf8').write(enc(s)); ps.append(p)
        out = subprocess.run(['git', 'merge-file', '-p', '--diff3', *ps], capture_output=True, text=True).stdout
        res = []; it = iter(out.splitlines())
        for l in it:
            if not l.startswith('<<<<<<<'): res.append(l); continue
            parts = [[]]
            for l in it:
                if l.startswith('>>>>>>>'): break
                if l.startswith('|||||||') or l.startswith('======='): parts.append([]); continue
                parts[-1].append(l)
            lv, bs, nw = ([json.loads(x) for x in p] for p in parts); got = settle(lv, bs, nw); merged += got is not None
            if got is not None and lv != nw and lv: done.append((os.path.basename(f), ''.join(lv)[:300], ''.join(bs)[:300], ''.join(nw)[:300], ''.join(json.loads(x) for x in res[-14:])))
            if got is None: left.append((os.path.basename(f), ''.join(lv), ''.join(bs), ''.join(nw))); got = lv
            res += [json.dumps(x) for x in got]
        s = dec('\n'.join(res)); n += s != txt[0]
        if WRITE and s != txt[0]: open(f, 'w', encoding='utf8').write(s)
print(f'{n} guides changed, {merged} overlapping spots settled, {len(left)} left alone')
json.dump({'left': left, 'settled': done}, open(os.path.join(tempfile.gettempdir(), 'refresh_guides_left.json'), 'w'))


def rent_text():
    """The rent card, the rent question and the source line must name the same number and month (they sit far apart on the page)."""
    k = 0
    for f in glob.glob(os.path.join(ROOT, 'public/neighborhoods/*.html')):
        s = t = open(f, encoding='utf8').read()
        v = re.search(r'data-hub-rent="(\d+)"', s); m = re.search(r'Typical asking rent, (\w+ \d{4}) \(Zillow\)', s)
        if not (v and m): continue
        s = re.sub(r'(typical asking rent in [^<"]{2,40}? is about )\$[\d,]+( a month as of )\w+ \d{4}', lambda x: f'{x[1]}${int(v[1]):,}{x[2]}{m[1]}', s)
        s = re.sub(r'(Rent: Zillow Observed Rent Index, )\w+ \d{4}', lambda x: x[1] + m[1], s)
        if s != t: k += 1; open(f, 'w', encoding='utf8').write(s)
    print(k, 'guides had a second rent number that did not match the card')
if WRITE: rent_text()
