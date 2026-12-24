#!/usr/bin/env python3
"""Move the 4 money guides whose examples use the Freddie Mac rate to the newest week.
Usage: python3 seo-engine/tools/rate_articles.py <rate now on the pages> "<its week, e.g. December 10, 2026>"
It works out every number at the old and the new rate and swaps one for the other in the live drafts, so hand edits stay.
A number it expects but cannot find stops the run before anything is saved. Then: engine.py build + touch on each slug it prints."""
import csv, io, json, re, subprocess, sys, datetime as D
from pathlib import Path
E = Path(__file__).resolve().parents[1]; P = json.load(open(E/'data/redfin-city-stats.json'))['cities']['downey']['median_sale_price']
raw = subprocess.run(['curl', '-sfL', 'https://www.freddiemac.com/pmms/docs/PMMS_history.csv'], capture_output=True, text=True).stdout
H = [(D.datetime.strptime(r[0], '%m/%d/%Y').date(), float(r[1]), float(r[3])) for r in csv.reader(io.StringIO(raw)) if r and re.match(r'\d+/\d+/\d{4}$', r[0]) and r[1].strip() and r[3].strip()]
if len(H) < 100: sys.exit('Freddie Mac file did not load, nothing changed')
long = lambda d: f'{d:%B} {d.day}, {d.year}'
row = {long(d): (d, a, b) for d, a, b in H}; old = row.get(sys.argv[2]); new = H[-1]
if not old or old[1] != float(sys.argv[1]): sys.exit(f'{sys.argv[1]}% is not the Freddie Mac rate for {sys.argv[2]}')
if old == new: sys.exit('already on the newest week')
ago = lambda d: min(H, key=lambda h: abs((d - D.timedelta(days=364) - h[0]).days))
m = lambda v: f'${v:,.0f}'; h = lambda v: f'${round(v/100)*100:,}'; t = lambda v: f'${round(v/10)*10:,}'
pm = lambda L, R, n=360: L*(R/1200)/(1-(1+R/1200)**-n)
def fha(w):
    R = w[1]; LF = P*.965; tot = pm(LF*1.0175, R) + LF*.0075/12; a, b = pm(P*.97, R), pm(P*.95, R)
    return [f'{R}% for every loan', f'<td>{t(pm(LF*1.0175, R))}</td><td>{t(a)}</td><td>{t(b)}</td>', f'under about {h(tot-a)} a month', f'the line is about {h(tot-b)}']
def credit(w):
    c = pm(14250, w[1]); return [f'5% down and a {w[1]}% rate', f'About {t(c)} a month', f'about {14250/c/12:.0f} years for the lower price']
def closing(w):
    R = w[1]; p0 = P//1000*1000
    def c(p):
        L = p*.8; e = 250+2*p/1000; i = L*R/100/365*15; b = e+i+1800; return 1200+500+.001*L+300+500+b+p*.002, 2500+800+.002*L+600+900+b+p*.006, i
    rng = lambda p: f'{h(c(p)[0])} to {h(c(p)[1])}'
    return [f'uses {R}%', f'the week of {long(w[0])}', f'about 15 days</td><td>{h(c(p0)[2])}', f'<strong>{rng(p0)}</strong>', *[f'<td>{m(p)}</td><td>{rng(p)}</td>' for p in (600000, 750000, p0, 1000000, 1200000)],
            f'each day is about {m(p0*.8*R/36500)}', f'come to about {rng(800000)}', f'mortgage rates, week of {long(w[0])}']
def refi(w):
    d, R, R15 = w; y = ago(d); pay0 = pm(560000, 7.85); bal = pay0*(1-(1+.0785/12)**-330)/(.0785/12); k = lambda x: (pm(bal, x, 330), pay0-pm(bal, x, 330)); n, s = k(R); be = round(9000/s); short = f'{d:%b} {d.day}, {d.year}'
    a, b = pm(600000, R), pm(600000, 6.5)
    return [f'{R:.2f}% on {short}', f'to {R:.2f}% saves about {m(s)} a month', f'takes about {be} months to repay', f'fixed average was {R:.2f}% on {long(d)}', f'<td>{R:.2f}% (today)</td><td>About {m(n)}</td><td>About {m(s)}</td><td>About {be} months</td>',
            f'At {R:.2f}% the savings', f'was {y[1]:.2f}% a year earlier ({long(y[0])}) and is {R:.2f}% today', f'about {m(a)} a month at {R:.2f}%', f'roughly {m(round(a)-round(b))}', f'mortgage rate on {long(d)}?', f'fixed rate at {R:.2f}% and the 15-year fixed at {R15:.2f}% on {long(d)}']
out = {}
for slug, f in (('fha-vs-conventional-los-angeles-orange-county', fha), ('seller-credit-closing-costs-los-angeles-orange-county', credit), ('la-county-closing-costs-2026', closing), ('socal-refinance-guide-2026', refi)):
    s = json.dumps(json.load(open(E/f'drafts/{slug}.json')), ensure_ascii=False); miss = []; keys = []
    for i, (a, b) in enumerate(zip(f(old), f(new))):
        if a not in s: miss.append(a)
        s = s.replace(a, f'\x00{i}\x00'); keys.append(b)   # two passes, so a new number is never mistaken for an old one
    for i, b in enumerate(keys): s = s.replace(f'\x00{i}\x00', b)
    if miss: print('NOT FOUND in', slug, miss)
    left = re.findall(r'.{30}\b' + re.escape(sys.argv[1]) + r'%.{30}', s)
    if left: print('STILL OLD in', slug, left)
    out[slug] = (s, miss)
if any(x for _, x in out.values()): sys.exit('nothing saved')
for slug, (s, _) in out.items(): json.dump(json.loads(s), open(E/f'drafts/{slug}.json', 'w'), ensure_ascii=False, indent=1); print('moved', slug)
print(f'rate {new[1]:.2f}% for {long(new[0])}. Read the sentences around the numbers in socal-refinance-guide: "more than three years" and "bounced between" are words, not math.')
