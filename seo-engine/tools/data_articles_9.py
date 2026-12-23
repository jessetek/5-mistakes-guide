#!/usr/bin/env python3
"""Home values since 2006 for every LA and Orange County city Zillow covers (2026-12-15). Data: seo-engine/data/zillow-20-years.json, worked out from Zillow's
city csv: pk = top month 2004 to June 2009, lo = lowest month after it and before 2014, back = first month at or above pk again. Also writes the public csv."""
import json, os, csv, datetime as dt, statistics as st
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PUB = os.path.join(os.path.dirname(R), 'public')
Z = json.load(open(R + '/data/zillow-20-years.json'))['cities']
SLUG = 'home-values-since-2006-los-angeles-orange-county'; CSV = f'/downloads/{SLUG}.csv'
MO = lambda d: dt.date.fromisoformat(d).strftime('%b %Y'); ML = lambda d: dt.date.fromisoformat(d).strftime('%B %Y')
k = lambda v: f'${v/1e6:.2f}M' if v >= 999500 else f'${round(v/1000):,}K'
pc = lambda a, b: round((a / b - 1) * 100)
def link(c):
    s = c.lower().replace(' ', '-')
    return f'<a href="/neighborhoods/{s}">{c}</a>' if os.path.exists(f'{PUB}/neighborhoods/{s}.html') else c
def T(rows): return '<table>\n' + '\n'.join('<tr>' + ''.join(f'<{"th" if n == 0 else "td"}>{c}</{"th" if n == 0 else "td"}>' for c in x) + '</tr>' for n, x in enumerate(rows)) + '\n</table>'
full = {c: v for c, v in Z.items() if v['y10'] and v['pk']}; N = len(full)
fell = lambda v: -pc(v['lo'][1], v['pk'][1])
D = full['Downey']; yrs = lambda v: round((dt.date.fromisoformat(v['back']) - dt.date.fromisoformat(v['pk'][0])).days / 365.25, 1)
assert all(v['back'] for v in full.values()); assert .3 < yrs(D) % 1 < .7   # the copy says 'and a half years'
miss = sorted(c for c in Z if c not in full)
mfell = round(st.median(fell(v) for v in full.values())); m10 = round(st.median(pc(v['now'], v['y10']) for v in full.values()))
b1718 = sum(v['back'][:4] in ('2017', '2018') for v in full.values()); late = sorted(c for c, v in full.items() if v['back'] >= '2020')
down1 = sum(v['now'] < v['y1'] for v in full.values())
worst = sorted(full, key=lambda c: -fell(full[c])); best10 = sorted(full, key=lambda c: -full[c]['now'] / full[c]['y10'])
near = ['Downey', 'Norwalk', 'Pico Rivera', 'Bellflower', 'Montebello', 'Whittier', 'La Mirada', 'La Habra', 'Lakewood', 'Long Beach', 'Cerritos']
near.sort(key=lambda c: -fell(full[c]))
big = lambda co: T([['City', '2016', 'Now', '10 years', 'Fell', 'Back in']] + [[link(c), k(v['y10']), k(v['now']), f"+{pc(v['now'], v['y10'])}%", f"{fell(v)}%", v['back'][:4]] for c, v in sorted(full.items()) if v['county'] == co]).replace('<table>', '<table class="w6">')
la = sum(v['county'].startswith('Los') for v in full.values()); oc = N - la
os.makedirs(PUB + '/downloads', exist_ok=True)
with open(PUB + CSV, 'w', newline='') as f:
    w = csv.writer(f, lineterminator='\n'); w.writerow(['city', 'county', 'top_before_crash_month', 'top_before_crash', 'lowest_month', 'lowest', 'drop_pct', 'back_to_old_top_month', 'oct_2016', 'oct_2021', 'oct_2025', 'oct_2026', 'change_10_years_pct'])
    for c, v in sorted(full.items()): w.writerow([c, v['county'], v['pk'][0][:7], round(v['pk'][1]), v['lo'][0][:7], round(v['lo'][1]), -fell(v), v['back'][:7], *(round(v[y]) for y in ('y10', 'y5', 'y1', 'now')), pc(v['now'], v['y10'])])
body = f"""
<p>In Downey, the typical home went from {k(D['pk'][1])} in {ML(D['pk'][0])} down to {k(D['lo'][1])} in {ML(D['lo'][0])}. That's a {fell(D)}% drop. It took until {ML(D['back'])} to get back to the old high, about {int(yrs(D))} and a half years after the top. Today it's {k(D['now'])}.</p>
<p>I pulled the same numbers for {N} cities and towns, {la} in LA County and {oc} in Orange County. They come from Zillow's monthly home value file, which goes back to 2000. "Typical" means the middle of the market, houses and condos together.</p>
<h2>How far did prices fall in the last crash?</h2>
<p>The middle city on this list fell {mfell}%. The high desert got hit hardest: {worst[0]} lost {fell(full[worst[0]])}%, and {worst[1]} and {worst[2]} both lost about {fell(full[worst[2]])}%. {worst[-1]} had the smallest drop, {fell(full[worst[-1]])}%. Here's how it went around Downey:</p>
{T([['City', 'Top before the crash', 'Lowest', 'Fell', 'Old high back']] + [[link(c), k(full[c]['pk'][1]) + ', ' + MO(full[c]['pk'][0]), k(full[c]['lo'][1]) + ', ' + MO(full[c]['lo'][0]), f"{fell(full[c])}%", MO(full[c]['back'])] for c in near])}
<h2>How long did it take to come back?</h2>
<p>For most of the list, about 11 years. {b1718} of the {N} cities got back to their old high in 2017 or 2018. {len(late)} of them had to wait until 2020 or 2021, and Downey is one of those: {', '.join(late[:-1])} and {late[-1]}.</p>
<p>If you bought near the top and kept the house, the value came back. If you had to sell in 2011 or 2012, it hadn't yet. That's why I care more about how long you plan to stay than about picking the perfect month.</p>
<h2>What did homes do in the last 10 years?</h2>
<p>The middle city is up {m10}% since November 2016. {best10[0]} grew the most. {best10[-1]} grew the least, {pc(full[best10[-1]]['now'], full[best10[-1]]['y10'])}%. Over the past year things are much calmer, and {down1} of the {N} are a little lower than last November.</p>
<p>These are typical values, before any remodel or extra room. Your own home can be well above or below the line for your city. And none of this tells you what prices do next.</p>
<h2>Every LA County city</h2>
<p>"Fell" is the drop from the top before the crash to the lowest month. "Back in" is the year the typical home was worth that much again. The spreadsheet has the exact month.</p>
{big('Los Angeles County')}
<h2>Every Orange County city</h2>
{big('Orange County')}
<h2>Can I use this data?</h2>
<p>Yes. <a href="{CSV}" download>Download the whole table as a spreadsheet</a>. It has the exact dollars plus November 2021 and November 2025. If you write about it, please credit Zillow for the values and link to this page for the table. {', '.join(miss[:-1])} and {miss[-1]} aren't here because their numbers don't go back far enough.</p>
"""
dz = dict(label='Zillow Research: home value index by city, through November 2026', url='https://www.zillow.com/research/data/')
desc = f"How far home prices fell after 2006 in {N} LA and Orange County cities, when each one came back, and what homes are worth now."
spec = dict(slug=SLUG, published='2026-12-15', title='Home Prices Since 2006: LA and Orange County, City by City', h1='What every city lost in the crash, <i>and when it came back.</i>',
 description=desc, category='Market', keyword='home prices history los angeles orange county by city', city='downey',
 lede='How far prices fell, how long it took to recover, and what homes are worth today, in one table.',
 tldr=[f"Downey fell {fell(D)}%, from {k(D['pk'][1])} to {k(D['lo'][1])}, and took until {ML(D['back'])} to come back.", f"The middle city on the list fell {mfell}%, and most were back by 2018.", f"Since 2016 the middle city is up {m10}%."],
 body_html=body, faq=[
  dict(q='How much did home prices drop in Downey in the 2008 crash?', a=f"About {fell(D)}%. The typical Downey home went from {k(D['pk'][1])} in {ML(D['pk'][0])} to {k(D['lo'][1])} in {ML(D['lo'][0])}, using Zillow's home value index."),
  dict(q='When did Los Angeles area home prices recover from the crash?', a=f"Most cities got back to their old high in 2017 or 2018. That was true for {b1718} of the {N} LA and Orange County cities in this table. Downey, Palmdale and Lancaster took until 2020."),
  dict(q='Which cities around LA held up best in the crash?', a=f"{worst[-1]}, {worst[-2]} and {worst[-3]} had the smallest drops, between {fell(full[worst[-1]])}% and {fell(full[worst[-3]])}%."),
  dict(q='How much has my home gone up in 10 years?', a=f"In the middle city here, about {m10}% since November 2016. In Downey it's {pc(D['now'], D['y10'])}%, from {k(D['y10'])} to {k(D['now'])}. Your own number depends on your house, so get it checked before you plan around it.")],
 cta=dict(h='What did your home do?', p='Send me the address. I will look at what sold near you and tell you what yours is worth today.', href='/valuation', label='Get a home value report'),
 sources=[dz],
 related=[dict(href='/insights/home-prices-by-city-southeast-la-orange-county', title='Home prices by city, with 3 and 4 bedrooms'), dict(href='/neighborhoods/downey', title='Downey home values and guide')],
 schema_extra=[{'@context': 'https://schema.org', '@type': 'Dataset', 'name': 'Typical home values since 2006 for LA and Orange County cities', 'description': desc + ' Values are Zillow Home Value Index, all homes, middle tier.', 'url': f'https://jessetek.net/insights/{SLUG}', 'temporalCoverage': '2004-01/2026-11', 'spatialCoverage': 'Los Angeles County and Orange County, California', 'isBasedOn': 'https://www.zillow.com/research/data/', 'isAccessibleForFree': True, 'creator': {'@type': 'Person', '@id': 'https://jessetek.net/about#jesse', 'name': 'Jesse Onate'}, 'distribution': [{'@type': 'DataDownload', 'encodingFormat': 'text/csv', 'contentUrl': 'https://jessetek.net' + CSV}]}])
json.dump(spec, open(R + f'/drafts/{SLUG}.json', 'w'), ensure_ascii=False, indent=1); print(N, la, oc, 'fell', mfell, 'm10', m10, 'late', late, 'yrs', yrs(D), 'best', best10[0], 'down', down1)
