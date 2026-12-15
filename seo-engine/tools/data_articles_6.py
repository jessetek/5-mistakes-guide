#!/usr/bin/env python3
"""2027 loan limits in LA and Orange County (2026-12-15). Limits: FHFA (Nov 24, 2026) and FHA (Dec 2026), read in HousingWire, NAR and a county list.
3% down stops at the basic limit: Fannie Mae Eligibility Matrix, note on high-balance loans. City prices: seo-engine/data/redfin-city-stats.json.
Every January: change the six numbers, the city table redoes itself."""
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); C = json.load(open(R + '/data/redfin-city-stats.json'))['cities']
B26, B27, H26, H27 = 832750, 855400, 1249125, 1283100
h = lambda v: f'${round(v / 100) * 100:,.0f}'; m = lambda v: f'${v:,.0f}'
def T(rows): return '<table>\n' + '\n'.join('<tr>' + ''.join(f'<{"th" if n == 0 else "td"}>{c}</{"th" if n == 0 else "td"}>' for c in r) + '</tr>' for n, r in enumerate(rows)) + '\n</table>'
top = lambda lim, d: int(lim / (1 - d) // 100 * 100)
CT = [('Pico Rivera','pico-rivera'),('Norwalk','norwalk'),('Bellflower','bellflower'),('Montebello','montebello'),('Downey','downey'),('Lakewood','lakewood'),('Long Beach','long-beach'),('Whittier','whittier'),('La Mirada','la-mirada'),('Cerritos','cerritos'),('Anaheim','anaheim'),('Fullerton','fullerton')]
rows = [['City', 'Median price', '3% down in 2026?', '3% down in 2027?']]
for n, s in sorted(CT, key=lambda c: C[c[1]]['median_sale_price']):
    p = C[s]['median_sale_price']; rows.append([f'<a href="/neighborhoods/{s}">{n}</a>', m(p), 'Yes' if p * .97 <= B26 else 'No', 'Yes' if p * .97 <= B27 else 'No'])
new = [r[0] for r in rows[1:] if r[2] != r[3]]; assert len(new) == 1 and 'Downey' in new[0], new
D = C['downey']['median_sale_price']; a26, a27 = top(B26, .03), top(B27, .03); f26, f27 = top(H26, .035), top(H27, .035); c5 = top(H27, .05); j20 = top(H27, .2)
body = f'''
<p>In 2027, the biggest regular home loan you can get in Los Angeles County or Orange County is {m(H27)}, up from {m(H26)}. That's for a single home, and it's the same top number for an FHA loan. The basic limit, the one that matters for 3% down, goes to {m(B27)}.</p>
<p>The limit is on the loan, not on the price of the house. Your down payment sits on top of it. So with 5% down, you could buy up to about {m(c5)} before you need a jumbo loan.</p>
<h2>What are the 2027 loan limits in LA and Orange County?</h2>
{T([['Kind of loan, single home', '2026', '2027'], ['Basic limit (conforming)', m(B26), m(B27)], ['Top limit here (high balance)', m(H26), m(H27)], ['FHA limit here', m(H26), m(H27)]])}
<p>Both counties get the highest limit in the mainland United States because homes cost more here. For two to four units the 2027 limits are higher: $1,642,875 for two, $1,985,850 for three and $2,468,025 for four.</p>
<h2>How much house can I buy with each loan?</h2>
{T([['Loan and down payment', '2026 top price', '2027 top price'], ['Conventional, 3% down', m(a26), m(a27)], ['FHA, 3.5% down', m(f26), m(f27)], ['Conventional, 5% down', m(top(H26, .05)), m(c5)], ['Conventional, 20% down', m(top(H26, .2)), m(j20)]])}
<p>These are the most the rules allow, not what you can afford. Your income decides that part. Here's <a href="/insights/income-needed-to-buy-a-house-los-angeles-orange-county">how much income each city takes</a>.</p>
<h2>Can I buy in Downey with 3% down in 2027?</h2>
<p>At the median price, yes, and this is new. Fannie Mae's 3% down loans stop at the basic limit. In 2026 that meant a top price of about {m(a26)}. The median Downey home sells for {m(D)}, so it didn't fit. In 2027 the top price goes to about {m(a27)}, and now it does.</p>
{T(rows)}
<p>Prices are Redfin medians for the three months ending October 2026. "No" doesn't mean you can't buy there. It means the middle home needs a little more down, either 3.5% with FHA or 5% with a conventional loan. Here is <a href="/insights/fha-vs-conventional-los-angeles-orange-county">how those two compare</a>. Plenty of homes sell for less than the median too.</p>
<p>Lakewood, Long Beach, Whittier and La Mirada are close calls. My <a href="/insights/income-needed-to-buy-a-house-los-angeles-orange-county">income page</a> uses Zillow home values, which run lower there, and on those numbers 3% down would fit. Check the price of the actual home.</p>
<p>The 3% loans have their own rules. One is for first time buyers, meaning no one needs to have owned in the last three years. Another has an income limit. A lender can tell you which one fits in a few minutes.</p>
<h2>When do the 2027 limits start?</h2>
<p>January 1, 2027. For FHA it depends on the day your loan gets its case number, so a file opened in December can land under the old limit. Many lenders start using the new conventional limits early. If your loan is close to the line, ask your lender which year's number they're using before you write an offer.</p>
<h2>Is a jumbo loan bad?</h2>
<p>No. It just isn't backed by the same rules, so each bank sets its own. Expect to show more savings, stronger credit and often more money down. Sometimes the rate is even better than a regular loan. It's worth asking for both quotes if your loan is near {m(H27)}.</p>
<h2>Do VA loans have a limit?</h2>
<p>Not if you have your full VA benefit. Then the limit is what the lender approves, even with nothing down. If part of your benefit is tied up in another VA loan, the county limit comes back into the math, so ask your lender to check.</p>
<h2>What should I do now?</h2>
<p>If you were told this year that your price didn't work with 3% down, ask again in January. Then run the payment in my <a href="/calculator">mortgage calculator</a>, check <a href="/insights/down-payment-assistance-california">which down payment programs are open</a>, and add <a href="/insights/la-county-closing-costs-2026">closing costs</a>. I'm a realtor, not a lender, so get the final word from yours.</p>'''
d = dict(slug='2027-loan-limits-los-angeles-orange-county', title='2027 Loan Limits in Los Angeles and Orange County', h1='2027 <i>loan limits</i> in LA and Orange County',
 description=f'The 2027 limit is {m(H27)} for FHA and conventional loans in LA and Orange County. See the top price with 3%, 3.5%, 5% and 20% down, city by city.',
 category='Buying', keyword='2027 loan limits los angeles', lede=f'The top limit goes to {m(H27)} on January 1. Here is what that means for your price and your down payment.',
 tldr=[f'The 2027 loan limit in LA and Orange County is {m(H27)} for a single home, up from {m(H26)}.', f'FHA has the same limit. With 3.5% down, that is a price up to about {m(f27)}.', f'The basic limit is {m(B27)}. Loans with 3% down stop there, so the top price is about {m(a27)}.', f'The median Downey home, {m(D)}, fits 3% down in 2027. It did not in 2026.', 'The new limits start January 1, 2027.'],
 body_html=body, faq=[
 dict(q='What is the FHA loan limit in Los Angeles County for 2027?', a=f'{m(H27)} for a single home, up from {m(H26)} in 2026. Orange County is the same. Two units is $1,642,875, three is $1,985,850 and four is $2,468,025.'),
 dict(q='What is the conforming loan limit in Orange County for 2027?', a=f'The basic limit is {m(B27)} and the top limit for Orange County is {m(H27)}. Loans between those two are called high balance loans.'),
 dict(q='What is the difference between the basic limit and the top limit?', a='Both are regular loans backed by the same rules. Above the basic limit, 3% down is not allowed, so plan on at least 5% down, and the rate can be a little different.'),
 dict(q='Does the limit include my down payment?', a='No. It is only the amount you borrow. The price of the home can be higher, because your down payment goes on top.'),
 dict(q='Do I need a jumbo loan in LA?', a=f'Only if you borrow more than {m(H27)} in 2027. With 20% down, that is a home over about {m(j20)}.')],
 cta=dict(h='Not sure which loan fits your price?', p='Send me the city and your down payment. I will show you what you can look at, and who to ask for the loan.', href='/zoom', label='Book my 15-min call'),
 sources=[dict(label='HousingWire: 2027 conforming loan limit, from FHFA', url='https://www.housingwire.com/articles/fhfa-raises-2027-conforming-loan-limit-855400/'), dict(label='National Association of Realtors: FHA 2027 loan limits', url='https://www.nar.realtor/news/washington-report/fha-announces-2027-loan-limits'), dict(label='California loan limits by county, 2027', url='https://twteam.com/california-loan-limits-2027/'), dict(label='Fannie Mae: who can use 3% down', url='https://singlefamily.fanniemae.com/learning-center/originating-and-underwriting/faqs-97-ltv-options'), dict(label='VA: loan limits and full entitlement', url='https://www.va.gov/housing-assistance/home-loans/loan-limits/'), dict(label='Redfin: Downey housing market, three months ending October 2026', url=C['downey']['url'])])
d['body_html'] = d['body_html'].replace("One is for first time buyers, meaning no one needs to have owned in the last three years.", "One is for first time buyers, which means at least one of you has not owned a home in the last three years.")
json.dump(d, open(f'{R}/drafts/{d["slug"]}.json', 'w'), ensure_ascii=False, indent=1); print(d['slug'], len(d['title']), len(d['description'])); print(rows, a26, a27, f26, f27, c5, j20)
