#!/usr/bin/env python3
"""Property tax rate by city, and age/size/pools of houses by city, LA County (2026-12-15).
Data: data/la-county-houses.json (LA County Assessor public parcel map, 2026 roll, plus the Auditor's 2026-27 tax rate areas; make it with la_county_pull.py) and data/zillow-20-years.json.
rate = the rate most houses and condos in that city have. It leaves out flat charges (sewer, trash, flood). val = middle tax value of houses. base = the year the county last reset the value, not always the year the owner bought."""
import json, os, csv, statistics as st
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PUB = os.path.join(os.path.dirname(R), 'public')
C0 = json.load(open(R + '/data/la-county-houses.json'))['cities']; Z = json.load(open(R + '/data/zillow-20-years.json'))['cities']
nm = lambda c: {'LA CANADA FLINTRIDGE': 'La Canada Flintridge'}.get(c, c.title())
Zk = {k.lower().replace('ñ', 'n').replace('-', ' '): k for k in Z}
C = {}
for c, s in C0.items():
    n = nm(c); k = Zk.get(n.lower()) or Zk.get(n.lower().replace('la canada flintridge', 'la canada flintridge')); C[n] = dict(s, price=Z[k]['now'] if k and 'Los Angeles' in Z[k]['county'] else None)
m = lambda v: f'${v:,.0f}'; h = lambda v: m(round(v / 100) * 100); th = lambda v: m(round(v / 1000) * 1000); pc = lambda r: f'{r:.2f}%'
def link(c):
    s = c.lower().replace(' ', '-'); return f'<a href="/neighborhoods/{s}">{c}</a>' if os.path.exists(f'{PUB}/neighborhoods/{s}.html') else c
def T(rows): return '<table class="w6">\n' + '\n'.join('<tr>' + ''.join(f'<{"th" if n == 0 else "td"}>{c}</{"th" if n == 0 else "td"}>' for c in x) + '</tr>' for n, x in enumerate(rows)) + '\n</table>'
a = lambda u, t: f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
def save(s): json.dump(s, open(R + f"/drafts/{s['slug']}.json", 'w'), ensure_ascii=False, indent=1)
def sheet(slug, head, rows):
    with open(f'{PUB}/downloads/{slug}.csv', 'w', newline='') as f: w = csv.writer(f, lineterminator='\n'); w.writerow(head); w.writerows(rows)
    return f'/downloads/{slug}.csv'
def ds(name, desc, slug, when, src): return [{'@context': 'https://schema.org', '@type': 'Dataset', 'name': name, 'description': desc, 'url': f'https://jessetek.net/insights/{slug}', 'temporalCoverage': when, 'spatialCoverage': 'Los Angeles County, California', 'isBasedOn': src, 'isAccessibleForFree': True,
    'creator': {'@type': 'Person', '@id': 'https://jessetek.net/about#jesse', 'name': 'Jesse Onate'}, 'distribution': [{'@type': 'DataDownload', 'encodingFormat': 'text/csv', 'contentUrl': f'https://jessetek.net/downloads/{slug}.csv'}]}]
FARM = ['Downey', 'Whittier', 'Pico Rivera', 'Norwalk', 'Bellflower', 'Lakewood', 'La Mirada', 'Cerritos', 'Montebello', 'Long Beach']
TRA = 'https://auditor.lacounty.gov/tax-rate-area-lookup/'; AS = 'https://portal.assessor.lacounty.gov/'; ZR = 'https://www.zillow.com/research/data/'
PUBL = 'https://public.gis.lacounty.gov/public/rest/services/LACounty_Cache/LACounty_Parcel/MapServer/0'
d = C['Downey']; N = len(C); tot = sum(s['houses'] for s in C.values())
SMALL = [c for c, s in C.items() if s['houses'] < 300]

# 1. Property tax rate by city
SLUG = 'property-tax-rate-by-city-los-angeles-county'
tax = lambda s: s['price'] * s['rate'] / 100; own = lambda s: s['val'] * s['rate'] / 100
lo = sorted((s['rate'], c) for c, s in C.items() if c not in SMALL); hi = lo[::-1]; mid = st.median(s['rate'] for s in C.values())
CSV = sheet(SLUG, ['city', 'rate_most_homes_pay_pct', 'share_of_homes_at_that_rate_pct', 'lowest_rate_in_city_pct', 'highest_rate_in_city_pct', 'typical_home_value_oct_2026', 'tax_on_typical_home_per_year', 'middle_tax_value_of_houses', 'middle_year_tax_value_was_last_reset'],
 [[c, s['rate'], s['rate_share'], s['rate_lo'], s['rate_hi'], round(s['price']) if s['price'] else '', round(tax(s)) if s['price'] else '', round(s['val']) if s.get('val') else '', s['base']] for c, s in sorted(C.items())])
mb, lk, cp = C['Montebello'], C['Lakewood'], C['Compton']; D900 = 900000
body = f"""
<p>In Downey, {d['rate_share']}% of homes pay {d['rate']:.4f}%. On the typical Downey home, about {th(d['price'])}, that's {h(tax(d))} a year, or around {h(tax(d)/12)} a month.</p>
<p>The rate changes when you cross a city line. In Montebello most homes pay {pc(mb['rate'])}. In {hi[0][1]} it's {pc(hi[0][0])}. I matched the county's tax rates to {tot:,} houses in {N} cities so you can see yours before you shop.</p>
<h2>What is the property tax rate in each city I work in?</h2>
{T([['City', 'Rate most homes pay', 'Tax on a typical home', 'What a typical owner pays now']] + [[link(c), pc(C[c]['rate']), h(tax(C[c])), h(own(C[c]))] for c in FARM])}
<p>The last two columns are the part people miss. The third is what you'd pay if you bought at today's price. The fourth is what the typical owner already there pays. In Downey the gap is {m(round(tax(d),-2)-round(own(d),-2))} a year. So don't plan your payment off the seller's bill.</p>
<h2>What is the rate in every LA County city?</h2>
{T([['City', 'Rate most homes pay', 'Lowest to highest', 'Tax on a typical home']] + [[link(c), pc(s['rate']), f"{pc(s['rate_lo'])} to {pc(s['rate_hi'])}" if round(s['rate_lo'],2)!=round(s['rate_hi'],2) else 'One rate', h(tax(s)) if s['price'] else 'n/a'] for c, s in sorted(C.items())])}
<p>The middle city is at {pc(mid)}. The lowest are {lo[0][1]} at {pc(lo[0][0])}, {lo[1][1]} at {pc(lo[1][0])} and {lo[2][1]} at {pc(lo[2][0])}. The highest are {hi[0][1]} at {pc(hi[0][0])}, {hi[1][1]} at {pc(hi[1][0])} and {hi[2][1]} at {pc(hi[2][0])}. You can <a href="{CSV}">download the whole list</a>.</p>
<h2>Why is the rate different in each city?</h2>
<p>Everyone starts at 1%. That part is the same across California. On top of it go the bonds voters said yes to, for schools, community colleges and water, and some cities add a tax of their own. Your address decides which ones you pay for.</p>
{T([['What it pays for', 'Downey', 'Montebello', 'Compton'], ['Base rate', '1.000%', '1.000%', '1.000%'], ['School district bonds', '0.117%', '0.081%', '0.125%'], ['Community college bonds', '0.063%', '0.043%', '0.030%'], ['Water district', '0.009%', '0.009%', '0.009%'], ['The city itself', 'None', '0.198%', '0.439%']])}
<p>So in Downey almost all of the extra goes to schools. In Montebello and Compton the city adds its own tax, and that's most of the difference. Those are the rates for the largest tax area in each city.</p>
<p>That's why two homes in one city can have two rates. {'In Lakewood, ' + str(lk['rate_share']) + '% of homes pay ' + pc(lk['rate']) + ', and some pay as little as ' + pc(lk['rate_lo']) + '. The school district line runs through the city.'}</p>
<h2>Why does my neighbor pay so much less?</h2>
<p>Because of Prop 13. The county sets your tax value when you buy, then it can only go up 2% a year until the home changes hands. Half the houses in Downey last had their value reset in {d['base']} or earlier. About {d['b75']:.0f} in 100 are still on their 1975 value.</p>
<p>The middle tax value for a Downey house is about {h(d['val'])}. The typical home is worth {th(d['price'])}. Same street, same house, very different bill. If you're over 55 you may be able to <a href="/insights/property-tax-when-you-buy-sell-or-inherit-los-angeles-county">take your low tax with you when you move</a>.</p>
<h2>What isn't in these numbers?</h2>
<p>Flat charges. Things like sewer, trash, flood control and lighting show up on the same bill, but they're a set dollar amount, not a percent. They're different for each house. Some newer neighborhoods also have Mello-Roos, which can be a lot more.</p>
<p>When I help a buyer plan, I add a little on top of the rate until we see the real bill. Then we use the real one.</p>
<h2>How do you find the rate for one address?</h2>
<ol>
<li>Look up the address on the {a(AS, 'county Assessor site')}. Write down the tax rate area. It's a five digit number.</li>
<li>Put that number in the {a(TRA, 'county Auditor lookup')}. It lists every piece of the rate.</li>
<li>Multiply the rate by the price you'd pay, not the tax value on the page.</li>
</ol>
<p>On a $900,000 house in Downey that's {m(D900*d['rate']/100)} a year. The same price in Montebello is {m(D900*mb['rate']/100)}. That's {h(D900*(mb['rate']-d['rate'])/1200)} more a month for the same loan.</p>
<h2>Does a lower rate mean a better deal?</h2>
<p>Not by itself. The price matters a lot more. I'd rather you pay a slightly higher rate on a house you can afford than stretch for a city with a lower one. Run the full payment first. Get the loan part from my <a href="/calculator">payment calculator</a>, then add the tax from the table above. And here is <a href="/insights/income-needed-to-buy-a-house-los-angeles-orange-county">the income it takes in each city</a>.</p>
<p>Selling? Buyers look at this number too. It helps to have the real rate on your flyer, so nobody guesses. I cover the rest in <a href="/insights/cost-to-sell-a-house-in-downey">what it costs to sell</a>.</p>
"""
save(dict(slug=SLUG, published='2026-12-15', title='Property Tax Rate by City in LA County, 2026 to 2027', h1='What’s the property tax rate <i>in your city?</i>',
 description=f"Downey homes pay {pc(d['rate'])}, Whittier {pc(C['Whittier']['rate'])}, Montebello {pc(mb['rate'])}. See the 2026 to 2027 property tax rate in {N} LA County cities.", category='Buying', keyword='property tax rate by city los angeles county',
 lede='I matched the county’s tax rates to every house, city by city.', city='downey',
 tldr=[f"Most Downey homes pay {d['rate']:.4f}%. On a typical home that's about {h(tax(d))} a year.", f"The middle LA County city is at {pc(mid)}. {hi[0][1]} is the highest at {pc(hi[0][0])}.", 'Your bill uses the price you pay, not what the seller pays now.'], body_html=body, faq=[
 dict(q='What is the property tax rate in Downey, CA?', a=f"{d['rate']:.4f}% for {d['rate_share']}% of homes, for the 2026 to 2027 tax year. On a $900,000 house that is about {m(D900*d['rate']/100)} a year, plus a few flat charges."),
 dict(q='Which LA County city has the highest property tax rate?', a=f"{hi[0][1]}, where most homes pay {pc(hi[0][0])}. {hi[1][1]} is next at {pc(hi[1][0])}, then {hi[2][1]} at {pc(hi[2][0])}. The numbers are for the 2026 to 2027 tax year."),
 dict(q='What is the property tax rate in Whittier, CA?', a=f"Most homes pay {pc(C['Whittier']['rate'])}, but it runs from {pc(C['Whittier']['rate_lo'])} to {pc(C['Whittier']['rate_hi'])} depending on the address. Homes with a Whittier address outside the city line can have another rate."),
 dict(q='Is property tax in Los Angeles County 1% or 1.25%?', a=f"The base is 1%. Local bonds bring most cities to between {pc(sorted(s['rate'] for s in C.values())[N//10])} and {pc(sorted(s['rate'] for s in C.values())[-N//10])}. Flat charges come on top of that.")],
 cta=dict(h='Want the real tax on a house you like?', p='Send me the address. I’ll look up the rate and send you the full monthly payment.', href='/zoom', label='Send me the address'),
 schema_extra=ds('Property tax rate by city, Los Angeles County, 2026 to 2027', f'The property tax rate most homes pay in {N} Los Angeles County cities, the lowest and highest rate in each city, and the yearly tax on a typical home.', SLUG, '2026-07-01/2027-06-30', TRA),
 sources=[dict(label='LA County Auditor-Controller: tax rates by area, 2026 to 2027', url=TRA), dict(label='LA County Assessor: parcel map, 2026 roll', url=PUBL), dict(label='Zillow Home Value Index, November 2026', url=ZR)]))
print(SLUG, N, 'cities', hi[:5], lo[:5], round(mid, 4), [c for c, s in C.items() if not s['price']])

# 2. Age, size, lot, pools and ADUs of houses by city
SLUG2 = 'house-age-size-lot-size-pools-by-city-los-angeles-county'
B = {c: s for c, s in C.items() if s.get('sqft') and c not in SMALL}; NB = len(B); n0 = lambda v: f'{v:,.0f}'
# worked out from the numbers, so next fall's refresh can't leave a wrong sentence behind
_lot = [c for c in sorted(FARM, key=lambda c: -B[c]['lot'])[:2]]; _pool = [c for c in sorted(FARM, key=lambda c: -B[c]['pool'])[:2]]
bigger = f"{_lot[0]} has the biggest lots on this list, then {_lot[1]}. {_pool[0]} and {_pool[1]} have the most pools, about 1 in {round(200 / (B[_pool[0]]['pool'] + B[_pool[1]]['pool']))}."
top = lambda k, n=5, r=True: sorted(B, key=lambda c: B[c][k], reverse=r)[:n]; AD = sorted(B, key=lambda c: B[c]['adu'] / B[c]['houses'], reverse=True); li = lambda cs, f: ', '.join(f'{c} ({f(B[c])})' for c in cs)
CSV2 = sheet(SLUG2, ['city', 'houses', 'condos', 'middle_year_built', 'built_before_1960_pct', 'built_2000_or_later_pct', 'middle_house_sqft', 'middle_lot_sqft', 'houses_with_pool_pct', 'houses_with_adu_on_record'],
 [[c, s['houses'], s['condos'], s['year'], s['pre60'], s['new'], round(s['sqft']), round(s['lot']), s['pool'], s['adu']] for c, s in sorted(B.items())])
w, ce, lb = B['Whittier'], B['Cerritos'], B['Long Beach']; old = top('year', 5, False); new = top('year'); lots = top('lot'); pools = top('pool'); tb = sum(s['houses'] for s in B.values())
body2 = f"""
<p>The typical Downey house was built in {d['year']}. It's about {n0(d['sqft'])} square feet on a {n0(d['lot'])} square foot lot, and about 1 in {round(100/d['pool'])} has a pool.</p>
<p>That comes from the county's own records. I went through {tb:,} houses in {NB} LA County cities and pulled the middle one for each. It's a quick way to see what your money buys before you spend a Saturday driving around.</p>
<h2>What is a typical house like in the cities I work in?</h2>
{T([['City', 'Built', 'House size', 'Lot size', 'Have a pool']] + [[link(c), B[c]['year'], f"{n0(B[c]['sqft'])} sq ft", f"{n0(B[c]['lot'])} sq ft", f"{B[c]['pool']:.0f}%"] for c in FARM])}
<p>Look at the last two columns together. {bigger} Cerritos has the biggest houses, about {n0(ce['sqft'])} square feet, because most of the city went up around {ce['year']}.</p>
<h2>What about every other city?</h2>
{T([['City', 'Built', 'House size', 'Lot size', 'Have a pool']] + [[link(c), s['year'], f"{n0(s['sqft'])} sq ft", f"{n0(s['lot'])} sq ft", f"{s['pool']:.0f}%"] for c, s in sorted(B.items()) if c not in FARM])}
<p>Every number is the middle house, so half are bigger and half are smaller. <a href="{CSV2}">Download the full list</a> if you want the counts too.</p>
<h2>Which cities have the oldest and newest homes?</h2>
<p>Oldest: {li(old, lambda s: s['year'])}. Newest: {li(new, lambda s: s['year'])}.</p>
<p>In Downey, {d['pre60']}% of the houses were built before 1960. In Long Beach it's {lb['pre60']}%. Only {d['new']}% of Downey houses are from 2000 or later, so if you want new, you're looking at a rebuilt lot or a different city.</p>
<h2>Which cities have the biggest lots?</h2>
<p>{li(lots, lambda s: n0(s['lot']) + ' sq ft')}. Those are hillside and horse property cities, so a lot of that land is slope. A flat {n0(d['lot'])} square feet in Downey can be easier to build on than a steep half acre.</p>
<h2>Where do the most houses have pools?</h2>
<p>{li(pools, lambda s: f"{s['pool']:.0f}%")}. If a pool is a must for you, start where they're common. You'll have more to pick from, and you won't pay extra for the only one on the block.</p>
<h2>What does an older house mean for you as a buyer?</h2>
<p>Most homes here are 60 to 80 years old, and plenty of them are in great shape. I'd just check these first:</p>
<ul>
<li><strong>Sewer line.</strong> Have a camera run through it. Old clay pipe and tree roots don't get along.</li>
<li><strong>Electrical panel.</strong> Ask how many amps it is and if your insurance will take that brand.</li>
<li><strong>Foundation and raised floor.</strong> Ask if the house is bolted.</li>
<li><strong>Permits.</strong> A lot of back rooms and garages were changed over the years. Compare the county's square feet to what you're standing in.</li>
</ul>
<p>The home inspection covers most of it. I walk through it with you after, and we decide what's worth asking for. Here's how to handle <a href="/insights/seller-credit-closing-costs-los-angeles-orange-county">a seller credit instead of repairs</a>.</p>
<h2>What if your house doesn't match the typical one?</h2>
<p>That's where online estimates go wrong. If your lot is 8,000 square feet on a street of 5,500, the computer may miss it. Same with a pool, or a garage that's now a legal ADU. The county shows {d['adu']} Downey houses with an extra unit on record, and <a href="/insights/adu-rules-downey-ca">the rules to add one</a> are easier than they used to be.</p>
<p>If you're thinking about selling, send me the address and tell me what's different about it. I'll price it by hand. <a href="/valuation">Start here</a>.</p>
"""
save(dict(slug=SLUG2, published='2026-12-15', title='House Age, Lot Size and Pools by City in LA County', h1='How big, how old, <i>and who has a pool?</i>',
 description=f"The typical Downey house was built in {d['year']}, with {n0(d['sqft'])} sq ft on a {n0(d['lot'])} sq ft lot. Compare {NB} LA County cities.", category='Buying', keyword='average lot size by city los angeles county',
 lede=f'I went through county records for {tb:,} houses so you can compare cities in a minute.', city='downey',
 tldr=[f"Downey: built {d['year']}, {n0(d['sqft'])} sq ft, {n0(d['lot'])} sq ft lot, {d['pool']:.0f}% have a pool.", f"Whittier: built {w['year']}, {n0(w['sqft'])} sq ft, {n0(w['lot'])} sq ft lot, {w['pool']:.0f}% have a pool.", f"Cerritos homes are newer, built around {ce['year']}, and bigger at {n0(ce['sqft'])} sq ft."], body_html=body2, faq=[
 dict(q='What is the average lot size in Downey, CA?', a=f"The middle house lot in Downey is about {n0(d['lot'])} square feet. That is from LA County Assessor records for {d['houses']:,} houses, read in December 2026."),
 dict(q='How old are most houses in Downey?', a=f"The middle one was built in {d['year']}, and {d['pre60']}% were built before 1960. Only {d['new']}% were built in 2000 or later."),
 dict(q='Which LA County cities have the most pools?', a=f"By share of houses: {li(pools, lambda s: str(round(s['pool'])) + '%')}. In Downey it is {d['pool']:.0f}%."),
 dict(q='What is the average lot size by city in Los Angeles County?', a=f"It depends a lot on the city. The middle lot is about {n0(lb['lot'])} square feet in Long Beach, {n0(B['Lakewood']['lot'])} in Lakewood, {n0(d['lot'])} in Downey and {n0(w['lot'])} in Whittier.")],
 cta=dict(h='Looking for a bigger lot or a pool?', p='Tell me what you need and what you want to spend. I’ll tell you which cities to look in first.', href='/zoom', label='Tell me what you want'),
 schema_extra=ds('Age, size, lot size and pools of houses by city, Los Angeles County', f'Middle year built, house size and lot size, share of houses with a pool, and ADUs on record for {NB} Los Angeles County cities.', SLUG2, '2026', PUBL),
 sources=[dict(label='LA County Assessor: parcel map, 2026 roll', url=PUBL)]))
print(SLUG2, NB, tb, li(old, lambda s: s['year']), '|', li(new, lambda s: s['year']), '|', li(lots, lambda s: n0(s['lot'])), '|', li(pools, lambda s: s['pool']), '|', li(AD[:5], lambda s: s['adu']))
