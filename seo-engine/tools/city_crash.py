#!/usr/bin/env python3
"""One question on every city guide: how far did home prices fall in the last crash, and when did they come back (2026-12-15).
Data: seo-engine/data/zillow-20-years.json. The 47 main guides get it through build_city_faq.py, which calls answer(); run this file for the
others (visible question plus the hidden FAQ data). Safe to run again."""
import json, re, statistics as st, datetime as dt, pathlib, html
PUB = pathlib.Path(__file__).resolve().parents[2] / 'public'
D = json.load(open(PUB.parent / 'seo-engine/data/zillow-20-years.json')); ALL = {**D['cities'], **D.get('more', {})}
BY = {c.lower().replace(' ', '-'): (c, v) for c, v in ALL.items() if v['y10'] and v['pk'] and v['back']}
m = lambda d: dt.date.fromisoformat(d).strftime('%B %Y'); k = lambda v: f'${v/1e6:.2f} million' if v >= 999500 else f'${round(v/1000)*1000:,}'
fell = lambda v: round((1 - v['lo'][1] / v['pk'][1]) * 100)
core = [v for v in D['cities'].values() if v['y10'] and v['pk']]; MID = round(st.median(fell(v) for v in core))
URL = '/insights/home-values-since-2006-los-angeles-orange-county'
def answer(slug):
    if slug not in BY: return None
    n, v = BY[slug]; x = fell(v); y = int(v['back'][:4])
    far = 'about the same as' if abs(x - MID) <= 2 else 'a bigger drop than' if x > MID else 'a smaller drop than'
    when = 'Most cities around here got there in 2017 or 2018, so it was one of the later ones.' if y >= 2019 else 'Most cities around here needed until 2017 or 2018, so it came back early.' if y <= 2016 else 'That is when most cities around here got there too.'
    return (f'How much did {n} home prices drop in the last crash?', f"The typical {n} home fell {x}%, from {k(v['pk'][1])} in {m(v['pk'][0])} to {k(v['lo'][1])} in {m(v['lo'][0])}. That was {far} the middle city in LA and Orange County ({MID}%). "
            f"Prices got back to the old high in {m(v['back'])}. {when} <a href=\"{URL}\">See every city side by side</a>.")
ZJ = json.load(open(PUB.parent / 'seo-engine/data/zillow-zips.json'))['zips']
def zips(slug):   # cities with two or more ZIP codes: what each one is worth
    z = sorted(((c, v) for c, v in ZJ.items() if v['now'] and v['city'].lower().replace(' ', '-') == slug), key=lambda t: -t[1]['now'])
    if len(z) < 2 or slug == 'los-angeles': return None
    n = z[0][1]['city']; r = lambda v: k(v['now']); part = [f'{c} ({r(v)})' for c, v in z]; gap = z[0][1]['now'] - z[-1][1]['now']
    txt = (f"{z[0][0]} is the highest at {r(z[0][1])}, and {z[1][0]} is at {r(z[1][1])}." if len(z) == 2 else f"From highest to lowest: {', '.join(part[:-1])} and {part[-1]}.")
    return (f'How do {n} home values compare by ZIP code?', f"{txt} That is the typical home in {dt.date.fromisoformat(json.load(open(PUB.parent / 'seo-engine/data/zillow-zips.json'))['month']).strftime('%B %Y')}, houses and condos together, and the gap from top to bottom is about {k(gap)}. <a href=\"/insights/home-values-by-zip-code-los-angeles-orange-county\">See every ZIP code</a>.")
def run():
    n = 0; none = []
    for f in sorted((PUB / 'neighborhoods').glob('*.html')):
        s = f.read_text(); a = answer(f.stem)
        if 'city-faq:start' in s: continue
        s0 = s; s = re.sub(r'\n      <details class="faq-item" data-crash>.*?</details>', '', s, flags=re.S); qs = [x for x in (zips(f.stem), a) if x]
        if not qs: none.append(f.stem); continue
        i = [x.end() for x in re.finditer(r'<details class="faq-item">\s*<summary>(?:How much is a 3-bedroom|Are home values|What is the typical home value)[^<]*</summary>.*?</details>', s, re.S)]
        if not i: none.append(f.stem + '?'); continue
        s = s[:max(i)] + ''.join(f'\n      <details class="faq-item" data-crash>\n        <summary>{q}</summary>\n        <p>{x}</p>\n      </details>' for q, x in qs) + s[max(i):]
        def ld(x):
            try: j = json.loads(x[2])
            except Exception: return x[0]
            for b in (j if isinstance(j, list) else j.get('@graph', [j])):
                if b.get('@type') == 'FAQPage':
                    b['mainEntity'] = [q for q in b['mainEntity'] if not re.search(r'in the last crash\?|compare by ZIP code\?', q['name'])] + [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': html.unescape(re.sub('<[^>]+>', '', x))}} for q, x in qs]
                    return x[1] + '\n' + json.dumps(j, indent=2, ensure_ascii=False) + '\n' + x[3]
            return x[0]
        s = re.sub(r'(<script type="application/ld\+json"[^>]*>)(.*?)(</script>)', ld, s, flags=re.S)
        if a and s.count('in the last crash?') != 2: none.append(f.stem + f'!{s.count("in the last crash?")}')
        if s != s0: f.write_text(s); n += 1
    print(n, 'city guides changed; skipped:', ', '.join(none))
if __name__ == '__main__': run()
