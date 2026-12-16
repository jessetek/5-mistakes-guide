#!/usr/bin/env python3
"""Rent vs buy by city, and condo vs house by city (2026-12-15). Data: data/zillow-rent-condo.json (make it with zillow_rent_condo.py) and zillow-20-years.json.
Loan: same as the income page. 20% down, 7.23% for 30 years (Freddie Mac, Dec 10 2026), 1.2% property tax, $150 a month insurance. HOA dues are not in the files, so the copy says so."""
import json, os, csv, statistics as st
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PUB = os.path.join(os.path.dirname(R), 'public')
J = json.load(open(R + '/data/zillow-rent-condo.json')); D = J['cities']; H = json.load(open(R + '/data/zillow-20-years.json'))['cities']; assert J['month'] == '2026-10-31'
MONTH = 'October 2026'; RATE = 7.23; r = RATE / 1200; F = r / (1 - (1 + r) ** -360)
m = lambda v: f'${v:,.0f}'; k = lambda v: f'${v/1e6:.2f}M' if v >= 999500 else f'${round(v/1000):,}K'; th = lambda v: m(round(v / 1000) * 1000); h = lambda v: m(round(v / 100) * 100)
sg = lambda x, d=1: ('+' if round(x, d) > 0 else '-' if round(x, d) < 0 else '') + f'{abs(x):.{d}f}%'; ch = lambda v, y: (v['now'] / v[y] - 1) * 100 if v[y] else None
own = lambda p: p * .8 * F + p * .012 / 12 + 150
def link(c):
    s = c.lower().replace(' ', '-'); return f'<a href="/neighborhoods/{s}">{c}</a>' if os.path.exists(f'{PUB}/neighborhoods/{s}.html') else c
def T(rows): return '<table class="w6">\n' + '\n'.join('<tr>' + ''.join(f'<{"th" if n == 0 else "td"}>{c}</{"th" if n == 0 else "td"}>' for c in x) + '</tr>' for n, x in enumerate(rows)) + '\n</table>'
def save(s): json.dump(s, open(R + f"/drafts/{s['slug']}.json", 'w'), ensure_ascii=False, indent=1)
def sheet(slug, head, rows):
    with open(f'{PUB}/downloads/{slug}.csv', 'w', newline='') as f: w = csv.writer(f, lineterminator='\n'); w.writerow(head); w.writerows(rows)
    return f'/downloads/{slug}.csv'
def ds(name, desc, slug, when, src): return [{'@context': 'https://schema.org', '@type': 'Dataset', 'name': name, 'description': desc, 'url': f'https://jessetek.net/insights/{slug}', 'temporalCoverage': when, 'spatialCoverage': 'Los Angeles County and Orange County, California', 'isBasedOn': src, 'isAccessibleForFree': True,
    'creator': {'@type': 'Person', '@id': 'https://jessetek.net/about#jesse', 'name': 'Jesse Onate'}, 'distribution': [{'@type': 'DataDownload', 'encodingFormat': 'text/csv', 'contentUrl': f'https://jessetek.net/downloads/{slug}.csv'}]}]
ZR = 'https://www.zillow.com/research/data/'; FM = dict(label='Freddie Mac Primary Mortgage Market Survey, December 10, 2026', url='https://www.freddiemac.com/pmms')
FARM = ['Downey', 'Whittier', 'Pico Rivera', 'Norwalk', 'Bellflower', 'Lakewood', 'La Mirada', 'Cerritos', 'Montebello', 'La Habra', 'Long Beach']

# 1. Rent or buy
SLUG = 'rent-vs-buy-by-city-los-angeles-orange-county'
X = {c: dict(rent=v['rent']['now'], y1=ch(v['rent'], 'y1'), y5=ch(v['rent'], 'y5'), home=H[c]['now'], own=own(H[c]['now']), ratio=H[c]['now'] / v['rent']['now'] / 12, county=v['county']) for c, v in D.items() if 'rent' in v and c in H}
N = len(X); s = sorted(X, key=lambda c: X[c]['ratio']); dn = X['Downey']; med = st.median(x['ratio'] for x in X.values()); gap = lambda c: X[c]['own'] - X[c]['rent']
assert all(gap(c) > 0 for c in X); near = sorted(X, key=gap)
CSV = sheet(SLUG, ['city', 'county', 'typical_rent_oct_2026', 'typical_home_value_oct_2026', 'monthly_cost_to_own_20pct_down', 'price_to_rent_ratio', 'rent_change_1yr_pct', 'rent_change_5yr_pct'], [[c, x['county'], round(x['rent']), round(x['home']), round(x['own']), round(x['ratio'], 1), '' if x['y1'] is None else round(x['y1'], 1), '' if x['y5'] is None else round(x['y5'], 1)] for c, x in sorted(X.items())])
tab = lambda cs: T([['City', 'Rent', 'Own', 'Owning costs more by', 'Price to rent']] + [[link(c), h(X[c]['rent']), h(X[c]['own']), h(gap(c)), f"{X[c]['ratio']:.0f}"] for c in cs])
loan = dn['home'] * .8; bal = loan
for _ in range(12): bal -= loan * F - bal * r
y1p = loan - bal
for _ in range(108): bal -= loan * F - bal * r
p10 = loan - bal
rise = st.median(x['y5'] for x in X.values() if x['y5'] is not None); flat = [c for c in FARM if c in X]
assert X['Lakewood']['ratio'] == min(X[c]['ratio'] for c in flat)
body = f"""
<p>Renting costs less per month in every one of the {N} cities I checked. In Downey, the typical rent is about {h(dn['rent'])}. Owning the typical home, at {th(dn['home'])} with 20% down, runs about {h(dn['own'])}. That's {h(dn['own'] - dn['rent'])} more each month.</p>
<p>So if all you care about is this month's bill, rent. Buying can still win, but it needs time. The rest of this page shows how much time, and where the gap is smallest.</p>
<h2>How much more does owning cost in each city?</h2>
<p>These are the cities I work in most. The last column is the home price divided by a year of rent. A lower number is better for buyers.</p>
{tab(flat)}
<p>Keep one thing in mind. The rent number covers apartments, condos, and houses together. In a city with a lot of small apartments, rent looks low next to a full house. In Lakewood, where more of the rentals are houses, the two are closer.</p>
<h2>Where is buying closest to renting?</h2>
<p>These cities have the smallest monthly gap.</p>
{tab(near[:10])}
<p>Laguna Woods is a 55 and over community with high HOA dues that aren't in this number, so don't read it as the cheapest place to buy. Palmdale and Lancaster are the real answer. Owning there runs about {h(min(gap('Palmdale'), gap('Lancaster')))} to {h(max(gap('Palmdale'), gap('Lancaster')))} a month more than renting. The trade is a long drive if you work in the city.</p>
<h2>What does the price to rent number mean?</h2>
<p>It's how many years of rent it would take to add up to the price of the home. Many people use a rough rule: under 15 leans toward buying, over 20 leans toward renting. The middle city on my list is at {med:.0f}. Only {sum(x['ratio'] < 15 for x in X.values())} of {N} is under 15, and {sum(x['ratio'] > 20 for x in X.values())} are over 20.</p>
<p>That rule is simple on purpose. It doesn't know your loan rate, how long you'll stay, or what homes will do next.</p>
<h2>When does buying come out ahead?</h2>
<p>When you stay long enough. Three things work for you over time.</p>
<ul>
<li><strong>Part of the payment is yours.</strong> On a typical Downey home with 20% down, about {th(y1p)} of the loan is paid off in the first year, and about {th(p10)} after ten years.</li>
<li><strong>Your loan payment stays the same.</strong> On a fixed loan it doesn't move for 30 years. Taxes and insurance still go up. Rent in the middle city here went up {rise:.0f}% in five years.</li>
<li><strong>The home may go up in value.</strong> It can also go down. The typical Downey home was worth {th(H['Downey']['y10'])} ten years ago. But from {H['Downey']['pk'][0][:4]} to {H['Downey']['lo'][0][:4]}, prices here fell hard. I put <a href="/insights/home-values-since-2006-los-angeles-orange-county">that whole history on one page</a>.</li>
</ul>
<p>Buying and selling both cost money, so a short stay usually loses. If you may move in two or three years, I'd tell you to rent. If you plan to stay seven or more, run the numbers. My <a href="/rent-vs-buy">rent vs buy calculator</a> does it with your own rent and price.</p>
<h2>What if I can't put 20% down?</h2>
<p>Then the gap gets bigger. You borrow more, and you pay mortgage insurance on top. You also keep more cash. I compared <a href="/insights/fha-vs-conventional-los-angeles-orange-county">FHA and conventional loans</a> here, and listed the <a href="/insights/down-payment-assistance-california">down payment programs that are open</a>. To see the pay you'd need, check <a href="/insights/income-needed-to-buy-a-house-los-angeles-orange-county">income by city</a>.</p>
<h2>Every city, rent next to own</h2>
{tab(sorted(X))}
<h2>How I got these numbers</h2>
<p>Rent and home values come from Zillow's free files for {MONTH}. "Own" is a 30 year loan at {RATE}%, 20% down, plus 1.2% a year for property tax and $150 a month for insurance. It leaves out HOA dues, repairs, and tax breaks. <a href="{CSV}" download>Download the table</a> if you want to change any of it. Please credit Zillow for the values and link here.</p>
"""
desc = f'Rent next to the cost of owning in {N} LA and Orange County cities. In Downey, owning costs about {h(dn["own"] - dn["rent"])} more a month. See when buying still wins.'
save(dict(slug=SLUG, published='2026-12-15', title='Is It Cheaper to Rent or Buy in LA and Orange County?', h1='Is it cheaper <i>to rent or buy here?</i>', description=desc, category='Buying', keyword='rent vs buy los angeles',
 lede=f'Rent next to the monthly cost of owning, in {N} cities.', city='downey',
 tldr=[f'Renting costs less per month in all {N} cities.', f"In Downey, owning costs about {h(dn['own'] - dn['rent'])} more a month than the typical rent.", 'Buying needs time to win. If you may move in two or three years, rent.'],
 body_html=body, faq=[
  dict(q='Is it cheaper to rent or buy in Los Angeles?', a=f"Renting, by the month. In the city of LA the typical rent is about {h(X['Los Angeles']['rent'])}, and owning the typical home with 20% down costs about {h(X['Los Angeles']['own'])} at a {RATE}% rate."),
  dict(q='Is it better to rent or buy in Downey?', a=f"If you may move in a few years, rent. The typical rent is about {h(dn['rent'])} against {h(dn['own'])} to own. If you plan to stay seven years or more and have steady pay and savings, buying is worth running the numbers on."),
  dict(q='What is the average rent in Downey?', a=f"About {m(round(dn['rent'], -1))} a month in {MONTH}, for apartments, condos and houses together, according to Zillow. That is {sg(dn['y1'])} from a year ago."),
  dict(q='How long do you have to stay for buying to make sense?', a='It depends on prices, your loan and your rent. Buying and selling both cost money, so a stay of two or three years usually loses. A longer stay gives the loan time to shrink.')],
 cta=dict(h='Not sure which one fits you?', p='Tell me your rent, your savings and how long you plan to stay. If renting is the better move right now, I will say so.', href='/zoom', label='Book a 15 minute call'),
 sources=[dict(label=f'Zillow Research: rent index and home value index by city, through {MONTH}', url=ZR), FM], schema_extra=ds('Rent and cost to own by city, LA and Orange County, October 2026', desc + ' Rent is the Zillow Observed Rent Index; values are the Zillow Home Value Index.', SLUG, '2021-10/2026-10', ZR)))

# 2. Condo or house
SLUG = 'condo-vs-house-prices-los-angeles-orange-county'
Y = {c: v for c, v in D.items() if 'condo' in v and 'house' in v and v['condo']['y1'] and v['house']['y1']}; N = len(Y)
off = lambda c: 1 - Y[c]['condo']['now'] / Y[c]['house']['now']; med = st.median(off(c) for c in Y) * 100
cdn = sum(ch(v['condo'], 'y1') < 0 for v in Y.values()); hdn = sum(ch(v['house'], 'y1') < 0 for v in Y.values())
TEN = [c for c in Y if Y[c]['condo']['y10'] and Y[c]['house']['y10']]; hw = sum(ch(Y[c]['house'], 'y10') > ch(Y[c]['condo'], 'y10') for c in TEN); mc, mh = (st.median(ch(Y[c][t], 'y10') for c in TEN) for t in ('condo', 'house'))
CSV = sheet(SLUG, ['city', 'county', 'condo_oct_2026', 'house_oct_2026', 'condo_costs_less_pct', 'condo_change_1yr_pct', 'house_change_1yr_pct', 'condo_change_10yr_pct', 'house_change_10yr_pct'], [[c, v['county'], round(v['condo']['now']), round(v['house']['now']), round(off(c) * 100)] + ['' if ch(v[t], y) is None else round(ch(v[t], y), 1) for y in ('y1', 'y10') for t in ('condo', 'house')] for c, v in sorted(Y.items())])
tab = lambda cs: T([['City', 'Condo', 'House', 'Condo, 1 year', 'House, 1 year']] + [[link(c), k(Y[c]['condo']['now']), k(Y[c]['house']['now']), sg(ch(Y[c]['condo'], 'y1')), sg(ch(Y[c]['house'], 'y1'))] for c in cs])
d = Y['Downey']; dc, dh = d['condo']['now'], d['house']['now']; gapm = own(dh) - own(dc); lo = sorted((c for c in Y if c != 'Laguna Woods' and c != 'Seal Beach'), key=lambda c: Y[c]['condo']['now'])
assert ch(d['condo'], 'y10') < ch(d['house'], 'y10')
body = f"""
<p>A condo costs about {med:.0f}% less than a house in the typical city here. In Downey, that's {th(dc)} for a condo or townhome and {th(dh)} for a house. The gap is {th(dh - dc)}.</p>
<p>The bigger news is which way prices are going. Over the past year, condo values fell in {cdn} of {N} cities. House values fell in only {hdn}. I checked every city in LA and Orange County with enough sales to measure.</p>
<h2>How do condo and house prices compare in each city?</h2>
<p>These are the cities I work in most. Values are the middle of the market, not one home.</p>
{tab([c for c in FARM if c in Y])}
<h2>Where are the cheapest condos?</h2>
{tab(lo[:10])}
<p>I left out Seal Beach and Laguna Woods. They look cheap because large 55 and over communities, like Leisure World, pull the condo number down.</p>
<h2>Do condos go up in value as much as houses?</h2>
<p>Not here, not lately. I could compare ten years in {len(TEN)} cities. Houses went up more in {hw} of them. In the middle city, houses rose {mh:.0f}% and condos rose {mc:.0f}%. In Downey it was {ch(d['house'], 'y10'):.0f}% for houses and {ch(d['condo'], 'y10'):.0f}% for condos.</p>
<p>That's the past. It doesn't tell you the next ten years. But if you're buying a condo mainly to build money for a house later, know that houses have been pulling away.</p>
<h2>Is a condo really cheaper each month?</h2>
<p>Usually. But HOA dues take back part of the savings. In Downey, the loan, tax, and insurance on the typical condo run about {h(gapm)} a month less than on the typical house, with 20% down at {RATE}%. If the dues are $500 a month, you save about {h(gapm - 500)} instead.</p>
<p>So ask for three things before you fall in love with one:</p>
<ul>
<li><strong>The monthly dues, and what they cover.</strong> Some include water, trash, and insurance on the building. Some cover very little.</li>
<li><strong>The reserve study.</strong> It shows if the HOA has saved enough for the next roof. If not, owners can get a bill called a special assessment.</li>
<li><strong>Whether the building works with your loan.</strong> Lenders check the whole building, not only you. FHA has its own list of approved condos.</li>
</ul>
<p>In California the seller has to give you the HOA documents during escrow. Read the budget and the last year of meeting notes. Problems show up there first.</p>
<h2>When does a condo make sense?</h2>
<p>When it gets you into a city you couldn't buy a house in, and the dues still leave you room. When you don't want a yard or a roof to take care of. And right now, when you want to negotiate. Falling prices give buyers more room to ask for a lower price or <a href="/insights/seller-credit-closing-costs-los-angeles-orange-county">a seller credit</a>.</p>
<p>A house makes more sense if you need space, want to add on later, or plan to stay a long time. If you're stuck between a condo nearby and a house farther out, compare <a href="/insights/home-prices-by-city-southeast-la-orange-county">home prices by city</a> first.</p>
<h2>Every city, condo next to house</h2>
{tab(sorted(Y))}
<h2>Can I use this table?</h2>
<p>Yes. <a href="{CSV}" download>Download it as a spreadsheet</a>. It also has the ten year change. Values are Zillow's, for {MONTH}, and condo includes townhomes. Please credit Zillow and link here.</p>
"""
desc = f'Condo and house prices in {N} LA and Orange County cities. Condos fell in {cdn} of them this year and houses in {hdn}. See your city and what HOA dues do to the savings.'
save(dict(slug=SLUG, published='2026-12-15', title='Condo vs House Prices: Every LA and Orange County City', h1='Condo or house? <i>What each one costs.</i>', description=desc, category='Buying', keyword='condo vs house los angeles',
 lede=f'What a condo and a house cost in {N} cities, and which one held its value.', city='downey',
 tldr=[f'The typical condo costs about {med:.0f}% less than a house.', f'Condo values fell in {cdn} of {N} cities this past year. Houses fell in {hdn}.', f'In Downey: {k(dc)} for a condo, {k(dh)} for a house. HOA dues are extra.'],
 body_html=body, faq=[
  dict(q='How much does a condo cost in Downey?', a=f"About {th(dc)} in {MONTH}, counting townhomes. The typical house is about {th(dh)}."),
  dict(q='Are condo prices dropping in Los Angeles?', a=f"In most cities, yes. Condo values fell in {cdn} of the {N} LA and Orange County cities I checked from October 2025 to October 2026. In the city of LA the change was {sg(ch(Y['Los Angeles']['condo'], 'y1'))}."),
  dict(q='Is it better to buy a condo or a house?', a=f'A condo costs less to get into and has no yard to take care of. Houses here have gone up more over ten years, in {hw} of {len(TEN)} cities. Compare the full monthly cost with HOA dues added before you choose.'),
  dict(q='What is a special assessment on a condo?', a='A bill the HOA sends to owners when it needs money it has not saved, like for a new roof. Ask for the reserve study and the meeting notes before you buy to see if one may be coming.')],
 cta=dict(h='Stuck between the two?', p='Send me one condo and one house you like. I will put the full monthly cost side by side, HOA dues included.', href='/zoom', label='Book a 15 minute call'),
 sources=[dict(label=f'Zillow Research: condo and single family home value index by city, through {MONTH}', url=ZR), FM, dict(label='California Civil Code 4525: HOA documents a seller must give a buyer', url='https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=CIV&sectionNum=4525'), dict(label='HUD: FHA approved condominiums', url='https://entp.hud.gov/idapp/html/condlook.cfm')],
 schema_extra=ds('Condo and house values by city, LA and Orange County, October 2026', desc + ' Values are the Zillow Home Value Index.', SLUG, '2016-10/2026-10', ZR)))
