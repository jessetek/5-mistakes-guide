#!/usr/bin/env python3
"""Two data pages (2026-12-15): home values by ZIP code for LA and Orange County, and the Downey housing market.
Data: seo-engine/data/zillow-zips.json (Zillow ZIP file, all homes; house = single family) and redfin-city-stats.json.
Update every month or two: refresh both data files, change MONTH, run this, then engine.py build on each."""
import json, os, csv, datetime as dt, statistics as st
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PUB = os.path.join(os.path.dirname(R), 'public')
J = json.load(open(R + '/data/zillow-zips.json')); Z = {z: v for z, v in J['zips'].items() if v['now'] and v['y1']}; RF = json.load(open(R + '/data/redfin-city-stats.json'))
MONTH = 'November 2026'; assert J['month'] == '2026-11-30'
k = lambda v: f'${v/1e6:.2f}M' if v >= 999500 else f'${round(v/1000):,}K'; m = lambda v: f'${v:,.0f}'; th = lambda v: m(round(v / 1000) * 1000)
p1 = lambda v: (v['now'] / v['y1'] - 1) * 100; sg = lambda x, d=1: ('+' if round(x, d) > 0 else '-' if round(x, d) < 0 else '') + f'{abs(x):.{d}f}%'
p10 = lambda v: sg((v['now'] / v['y10'] - 1) * 100, 0) if v['y10'] else 'n/a'
def link(c):
    s = c.lower().replace(' ', '-')
    return f'<a href="/neighborhoods/{s}">{c}</a>' if os.path.exists(f'{PUB}/neighborhoods/{s}.html') else c
def T(rows): return '<table>\n' + '\n'.join('<tr>' + ''.join(f'<{"th" if n == 0 else "td"}>{c}</{"th" if n == 0 else "td"}>' for c in x) + '</tr>' for n, x in enumerate(rows)) + '\n</table>'
SRC = dict(label=f'Zillow Research: home value index by ZIP code, through {MONTH}', url='https://www.zillow.com/research/data/')
def save(s): json.dump(s, open(R + f"/drafts/{s['slug']}.json", 'w'), ensure_ascii=False, indent=1)

# 1. Every ZIP code
SLUG = 'home-values-by-zip-code-los-angeles-orange-county'; CSV = f'/downloads/{SLUG}.csv'
with open(PUB + CSV, 'w', newline='') as f:
    w = csv.writer(f, lineterminator='\n'); w.writerow(['zip', 'city', 'county', 'oct_2016', 'oct_2021', 'oct_2025', 'oct_2026', 'single_family_oct_2026'])
    for z, v in sorted(Z.items()): w.writerow([z, v['city'], v['county'], v['y10'] or '', v['y5'] or '', v['y1'], v['now'], v.get('house') or ''])
la = {z: v for z, v in Z.items() if v['county'].startswith('Los')}; oc = {z: v for z, v in Z.items() if z not in la}; N = len(Z)
hi = sorted(Z, key=lambda z: -Z[z]['now']); lo = hi[::-1]; up = sum(p1(v) > 0 for v in Z.values()); med = st.median(v['now'] for v in Z.values())
FARM = [z for z, v in sorted(Z.items()) if v['city'] in ('Downey', 'Whittier', 'Norwalk', 'Pico Rivera', 'Bellflower', 'Cerritos', 'La Mirada', 'Lakewood', 'Montebello', 'La Habra', 'Long Beach')]
FARM.sort(key=lambda z: (Z[z]['city'] != 'Downey', Z[z]['city'], z))
tab = lambda zs: T([['ZIP', 'City', 'Typical home', '1 year', '10 years']] + [[z, link(Z[z]['city']), k(Z[z]['now']), sg(p1(Z[z])), p10(Z[z])] for z in zs]).replace('<table>', '<table class="w6">')
D0, D1, D2 = Z['90240'], Z['90241'], Z['90242']
body = f"""
<p>The typical home in the middle ZIP code of LA and Orange County is worth {th(med)}. But one city can hold very different prices. In Downey, 90241 is at {k(D1['now'])} and 90242 is at {k(D2['now'])}. That's a gap of about {th(D1['now'] - D2['now'])} inside one city.</p>
<p>Here are all {N} ZIP codes I could get numbers for, {len(la)} in LA County and {len(oc)} in Orange County. They're from Zillow's file for {MONTH}. "Typical" means the middle of the market, houses and condos together.</p>
<h2>What are homes worth around Downey, by ZIP code?</h2>
<p>These are the cities I work in most.</p>
{tab(FARM)}
<h2>Which ZIP codes cost the most and the least?</h2>
<p>The top one is {hi[0]} in {Z[hi[0]]['city']}, at {k(Z[hi[0]]['now'])}. {hi[1]} in {Z[hi[1]]['city']} is next, at {k(Z[hi[1]]['now'])}. The lowest is {lo[0]} near {Z[lo[0]]['city']}, at {k(Z[lo[0]]['now'])}. The lowest ones are all in the high desert, a long drive from most jobs.</p>
<h2>Are prices going up or down?</h2>
<p>Up a little, in most places. {up} of the {N} ZIP codes are higher than a year ago. The middle one moved {sg(st.median(p1(v) for v in Z.values()))}. That's calm compared with 2021.</p>
<h2>Why is my home worth more or less than my ZIP code?</h2>
<p>The number mixes condos with houses, so a ZIP with a lot of condos looks cheaper than its houses are. Size, lot, street, and work you've done all move it too. Use the table to compare areas. For one home, I look at what sold within a few blocks in the last few months.</p>
<h2>Every LA County ZIP code</h2>
{tab(sorted(la))}
<h2>Every Orange County ZIP code</h2>
{tab(sorted(oc))}
<h2>Can I use this table?</h2>
<p>Yes. <a href="{CSV}" download>Download it as a spreadsheet</a>. It also has November 2021 and the value for single family homes only. Please credit Zillow for the values and link here for the table.</p>
"""
desc = f'Typical home values for {N} ZIP codes in LA and Orange County, with the 1 year and 10 year change. Downey, Whittier, Long Beach and the rest.'
save(dict(slug=SLUG, published='2026-12-15', title='Home Values by ZIP Code: LA and Orange County, 2026', h1='What homes are worth <i>in your ZIP code.</i>', description=desc, category='Market', keyword='home values by zip code',
 lede=f'{N} ZIP codes, side by side, with how much each one changed in a year and in ten.', city='downey',
 tldr=[f"Downey: 90240 is {k(D0['now'])}, 90241 is {k(D1['now'])}, and 90242 is {k(D2['now'])}.", f'The middle ZIP code across both counties is {k(med)}.', f'{up} of {N} ZIP codes are up from a year ago, most by a little.'],
 body_html=body, faq=[
  dict(q='What is the typical home value in 90241?', a=f"About {th(D1['now'])} in {MONTH}, houses and condos together. Houses alone are about {th(D1['house'])}. That is {sg(p1(D1))} from a year ago."),
  dict(q='What is the typical home value in 90240 and 90242?', a=f"In 90240, the north side of Downey, it is about {th(D0['now'])}. In 90242, the south side, it is about {th(D2['now'])}."),
  dict(q='What is the most expensive ZIP code in LA or Orange County?', a=f"{hi[0]} in {Z[hi[0]]['city']}, where the typical home is about {k(Z[hi[0]]['now'])}. In LA County it is {next(z for z in hi if z in la)} in {Z[next(z for z in hi if z in la)]['city']}."),
  dict(q='Which ZIP codes in LA County have the cheapest homes?', a=f"The high desert. {lo[0]}, {lo[1]} and {lo[2]}, around Palmdale and Lancaster, are the lowest on the list, at about {th(Z[lo[0]]['now'])} to {th(Z[lo[2]]['now'])}.")],
 cta=dict(h='Want the number for your house?', p='Send me the address. I compare it with homes that sold near you and send you a price range within 24 hours.', href='/valuation', label='Get a home value report'), sources=[SRC],
 schema_extra=[{'@context': 'https://schema.org', '@type': 'Dataset', 'name': 'Typical home values by ZIP code, LA and Orange County, November 2026', 'description': desc + ' Values are Zillow Home Value Index.', 'url': f'https://jessetek.net/insights/{SLUG}', 'temporalCoverage': '2016-11/2026-11', 'spatialCoverage': 'Los Angeles County and Orange County, California', 'isBasedOn': SRC['url'], 'isAccessibleForFree': True, 'creator': {'@type': 'Person', '@id': 'https://jessetek.net/about#jesse', 'name': 'Jesse Onate'}, 'distribution': [{'@type': 'DataDownload', 'encodingFormat': 'text/csv', 'contentUrl': 'https://jessetek.net' + CSV}]}]))

# 2. The Downey market
B = json.load(open(R + '/data/zillow-cities.json'))['cities']['Downey']; NEAR = sorted([c for c in ('downey', 'norwalk', 'bellflower', 'whittier', 'cerritos', 'pico-rivera', 'lakewood', 'montebello', 'la-mirada', 'long-beach') if c in RF['cities']], key=lambda c: -RF['cities'][c]['median_sale_price'])
M = J['downey_months']; ks = sorted(M); now, yr = M[ks[-1]], M[ks[-13]]; last = ks[-13:]; low = min(last[:], key=lambda d: M[d]); d = RF['cities']['downey']; PER = RF['period']
assert D0['now'] > D1['now'] > D2['now']; assert D1['house'] > D0['house']   # the copy says so
name = lambda s: dt.date(int(s[:4]), int(s[5:]), 1).strftime('%B %Y'); assert now == max(M.values())
body2 = f"""
<p>The typical home in Downey is worth about {th(now)}. That's up {sg((now / yr - 1) * 100).strip('+')} from a year ago, or about {th(now - yr)}. The median home that sold went for {m(d['median_sale_price'])} and took {d['median_days_on_market']} days to find a buyer, in the {PER}.</p>
<p>Those are two different numbers. The first is Zillow's estimate for a middle of the market home. The second is what real buyers paid, from Redfin. They're close right now, so you can trust the ballpark. Together they tell you most of what you need to know about the Downey housing market.</p>
<h2>What have Downey home prices done month by month?</h2>
<p>They dipped a little <a href="/insights/socal-spring-buying-season-may-2026">in the spring</a> and have climbed every month since July. {name(ks[-1])} is the highest month on record in Zillow's file, which goes back to 2000.</p>
{T([['Month', 'Typical home', 'Change from the month before']] + [[name(x), m(M[x]), ('+' if M[x] >= M[ks[ks.index(x) - 1]] else '-') + m(abs(M[x] - M[ks[ks.index(x) - 1]]))] for x in reversed(last)])}
<h2>Which part of Downey costs more?</h2>
<p>Downey has three ZIP codes, and the gap between them is real money.</p>
{T([['ZIP', 'Typical home', 'Houses only', '1 year', '10 years']] + [[z, k(Z[z]['now']), k(Z[z]['house']), sg(p1(Z[z])), p10(Z[z])] for z in ('90240', '90241', '90242')])}
<p>90240 is the north side, where lots tend to be bigger, which helps if you want <a href="/insights/adu-rules-downey-ca">room for an ADU</a>. 90241 is the middle, with downtown and Stonewood. If you only count houses, it's a hair above 90240. 90242 is the south side, by the 105. I go through the streets in <a href="/insights/best-neighborhoods-in-downey">my guide to Downey neighborhoods</a>.</p>
<h2>How does Downey compare with nearby cities?</h2>
<p>Downey costs more than Norwalk and Bellflower, and less than Cerritos. Here's what homes sold for and how long they took, in the same three months.</p>
{T([['City', 'Median sale', 'Days to find a buyer']] + [[link(RF['cities'][c]['redfin_name'].replace(', CA', '')), m(RF['cities'][c]['median_sale_price']), str(RF['cities'][c]['median_days_on_market'])] for c in NEAR])}
<p>A median mixes condos and houses, so a city with more condos looks cheaper. If you're choosing between two of these, I wrote side by side guides for <a href="/insights/downey-vs-norwalk-where-to-buy">Downey and Norwalk</a> and <a href="/insights/downey-vs-whittier-where-to-buy">Downey and Whittier</a>.</p>
<h2>What does a Downey home cost by size?</h2>
<p>Bedrooms move the price more than anything else here. The typical two bedroom is about {th(B['b2'])}. A three bedroom is {th(B['b3'])}, and a four bedroom is {th(B['b4'])}. Each one is up from a year ago, by about {th(B['b2'] - B['b2_yr'])}, {th(B['b3'] - B['b3_yr'])} and {th(B['b4'] - B['b4_yr'])}.</p>
<p>Want to know what you'd need to earn for one of these? I did the math in <a href="/insights/income-needed-to-buy-a-house-los-angeles-orange-county">the income you need to buy here</a>.</p>
<h2>Is it a good time to sell in Downey?</h2>
<p>Prices are the highest they've been, and {d['homes_sold_november']} homes sold in November. So buyers are out there. But {d['median_days_on_market']} days is the middle, and half of homes take longer. Homes that start too high are usually the ones that sit.</p>
<p>Waiting a year would have made you about {th(now - yr)} on paper. Against that, count a year of payments, taxes and repairs on a home you wanted to leave. Nobody can tell you what next year brings. If you need to move, the plan for your next home matters more than the month. Before you decide, look at <a href="/insights/cost-to-sell-a-house-in-downey">what it costs to sell in Downey</a> and <a href="/insights/selling-a-house-in-downey-timeline">how long each step takes</a>.</p>
<h2>Is it a good time to buy in Downey?</h2>
<p>You won't find many bargains, but you have more time than buyers had in 2021. You can often see a home twice, ask for repairs, and <a href="/insights/seller-credit-closing-costs-los-angeles-orange-county">ask the seller to help with closing costs</a>. What decides it is the monthly payment, so start with <a href="/insights/cost-of-owning-a-home-in-downey">what a Downey home costs a month</a>.</p>
<h2>Could prices drop?</h2>
<p>They have before. Downey fell 46% after 2007 and took until August 2020 to come all the way back. You can see that for <a href="/insights/home-values-since-2006-los-angeles-orange-county">every city in LA and Orange County</a>. I can't tell you when prices will fall next, and neither can anyone else. I can tell you people who could stay put got through it.</p>
"""
save(dict(slug='downey-housing-market', published='2026-12-15', title='Downey Housing Market: Home Prices by Month and ZIP Code', h1='The Downey housing market, <i>in plain numbers.</i>',
 description=f"The typical Downey home is worth about {th(now)}. See prices month by month, the three ZIP codes side by side, and how long homes take to sell.", category='Market', keyword='downey housing market', city='downey', related=None,
 lede=f'What homes are worth, what they sell for, and how fast they go. Sales and home values through {MONTH}.',
 tldr=[f"The typical Downey home is about {th(now)}, up {sg((now / yr - 1) * 100).strip('+')} in a year.", f"The median sale was {m(d['median_sale_price'])}, and it took {d['median_days_on_market']} days to find a buyer.", f"90240 is the highest ZIP at {k(D0['now'])}. 90242 is the lowest at {k(D2['now'])}."],
 body_html=body2, faq=[
  dict(q='What is the median home price in Downey, CA?', a=f"{m(d['median_sale_price'])} for homes that sold in the {PER}, from Redfin. Zillow puts the typical home at about {th(now)} in {MONTH}."),
  dict(q='Are home prices going up or down in Downey?', a=f"Up, slowly. The typical home gained about {th(now - yr)} in the year to {MONTH}, or {sg((now / yr - 1) * 100).strip('+')}."),
  dict(q='How long do homes take to sell in Downey?', a=f"About {d['median_days_on_market']} days to find a buyer, going by the middle sale. Then plan on 30 to 45 days of escrow if the buyer has a loan."),
  dict(q='Should I sell my house in Downey now or wait?', a=f"If you are ready to move, the numbers are on your side. Prices are at their highest on record and {d['homes_sold_november']} homes sold in November. If your next home is not figured out yet, do that first. Nobody can promise what prices do next year."),
  dict(q='Which Downey ZIP code has the cheapest homes?', a=f"90242, the south side. The typical home there is about {th(D2['now'])}, next to {th(D0['now'])} in 90240 and {th(D1['now'])} in 90241.")],
 cta=dict(h='What would yours sell for?', p='Send me the address. I will look at what sold near you and send you a price range within 24 hours.', href='/valuation', label='Get a home value report'),
 sources=[SRC, dict(label=f'Redfin: Downey housing market, {PER}', url=d['url'])]))
print(N, len(la), len(oc), 'med', round(med), 'up', up, '| top', hi[:3], 'low', lo[:3], '| downey', now, yr, name(low))
