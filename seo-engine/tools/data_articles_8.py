#!/usr/bin/env python3
"""Seller credits in LA and Orange County (2026-12-15). LA metro 56.2%, Riverside 58.0%, US 44.7%: Redfin, three months ending August 2026, from deals its own
buyers' agents reported (Anaheim is not in the table). Caps: Fannie Mae Selling Guide B3-4.1-02 (read on the page), HUD answers page for FHA 6%, va.gov for VA.
Price math: median Downey home in seo-engine/data/redfin-city-stats.json. Update RATE and the Redfin share when new ones come out."""
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); C = json.load(open(R + '/data/redfin-city-stats.json'))['cities']
P = C['downey']['median_sale_price']; RATE = 7.23; r = RATE / 1200; m = lambda v: f'${v:,.0f}'; h = lambda v: f'${round(v / 100) * 100:,.0f}'; t = lambda v: f'${round(v / 10) * 10:,.0f}'
pm = lambda L: L * r / (1 - (1 + r) ** -360)
def T(rows): return '<table>\n' + '\n'.join('<tr>' + ''.join(f'<{"th" if n == 0 else "td"}>{c}</{"th" if n == 0 else "td"}>' for c in x) + '</tr>' for n, x in enumerate(rows)) + '\n</table>'
K = 15000; DN = .05; cutpm = pm(K * (1 - DN)); cutdn = K * DN; cap3 = P * .03; cap6 = P * .06; yrs = (K - cutdn) / cutpm / 12
RF = 'https://www.redfin.com/news/home-seller-concessions-august-2026/'
body = f'''
<p>Yes, you can ask the seller to pay some or all of your closing costs, and around here many say yes. In the Los Angeles metro, sellers gave the buyer something in <a href="{RF}" target="_blank" rel="noopener">56.2% of sales</a> this summer. The whole US was 44.7%. It's called a seller credit, and it goes in your offer like the price does.</p>
<p>That number comes from deals Redfin's own agents reported, so it isn't every sale. Still, asking is normal here.</p>
<h2>What can a seller credit pay for?</h2>
<ul><li><strong>Your closing costs.</strong> Lender fees, escrow, title and the rest of <a href="/insights/la-county-closing-costs-2026">the closing bill</a>.</li><li><strong>Costs you pay early.</strong> Things like the first year of home insurance and some property tax.</li><li><strong>A lower rate.</strong> The credit can buy points, or lower your payment for the first year or two.</li></ul>
<p>It can't be your down payment. That money has to come from you, from a gift, or from a program that allows it.</p>
<h2>How much can the seller give?</h2>
<p>Your loan sets the limit. You also can't get more than your real costs, so there's no cash left over at the end.</p>
{T([['Your loan', 'The most a seller can give', 'On a ' + h(P) + ' home'],
['Conventional, under 10% down', '3% of the price', h(cap3)],
['Conventional, 10% to just under 25% down', '6%', h(cap6)],
['FHA', '6%', h(cap6)],
['VA', 'Your normal closing costs, plus up to 4% for extras', 'Ask your lender']])}
<p>The price in that table is the median Downey home. Not sure which loan you'd use? Here's <a href="/insights/fha-vs-conventional-los-angeles-orange-county">FHA next to conventional</a>.</p>
<h2>Is a credit better than a lower price?</h2>
<p>It depends on what you're short on. Say the seller will move {m(K)}. Here's what each one does for you with 5% down and a {RATE}% rate:</p>
{T([['', f'{m(K)} off the price', f'{m(K)} credit'],
['Less cash to close', m(cutdn), m(K)],
['Lower payment', f'About {t(cutpm)} a month', 'None, unless you use it on the rate'],
['Costs the seller', 'About the same', 'About the same']])}
<p>If the down payment emptied your savings, take the credit. If you have the cash and plan to stay a long time, take the lower price. At these numbers it takes about {yrs:.0f} years for the lower price to catch up.</p>
<p>One more thing. If you and the seller raise the price to cover the credit, the home still has to appraise for that higher price. And you'd be paying interest on your own closing costs.</p>
<h2>When will a seller say yes?</h2>
<ul><li>The home has been for sale longer than others nearby. In Downey the middle home takes {C['downey']['median_days_on_market']} days.</li><li>The price already dropped once.</li><li>It's empty, or the seller has already bought the next place.</li><li>The inspection found something real. A credit is often easier for everyone than repairs.</li></ul>
<p>When a home has five offers, I'd leave it out or keep it small. A seller looks at what they walk away with, so a full price offer with a big credit is really a lower offer. They know that.</p>
<h2>I'm selling. Should I offer one?</h2>
<p>Sometimes. If buyers like the house but can't get the cash together, a credit can get you an offer without another price drop. Look at what you keep both ways first. My <a href="/seller-net">seller net sheet</a> shows it, and here's <a href="/insights/seller-pricing-strategy-socal">how I price a home</a> so you may not need one.</p>
<h2>What should I do next?</h2>
<p>Ask your lender two things: what your closing costs will be, and the most a seller can give you on your loan. Get your <a href="/pre-approval">pre-approval</a> done with those numbers. Then when we find the house, we'll know exactly what to ask for. You can also see <a href="/insights/down-payment-assistance-california">which down payment programs are open</a>, run a payment in the <a href="/calculator">mortgage calculator</a>, or start with my <a href="/neighborhoods/downey">Downey guide</a>. I'm a realtor, not a lender, so yours has the last word on the limits.</p>'''
d = dict(slug='seller-credit-closing-costs-los-angeles-orange-county', title='Can a Seller Pay Your Closing Costs in LA or OC?', h1='Can the seller <i>pay my closing costs</i>?',
 description='Yes, and in the LA metro 56.2% of sales had a seller credit or other help this summer. See the limit for your loan, and when a lower price is better.',
 category='Buying', keyword='seller pay closing costs', lede='Yes, and around here more than half of sellers give something. Here is how much you can ask for, and when to take a lower price instead.',
 tldr=['In the LA metro, sellers gave the buyer something in 56.2% of sales this summer, per Redfin.', f'With under 10% down on a conventional loan, the most is 3% of the price. That is {h(cap3)} on the median Downey home.', 'FHA allows up to 6%. VA lets the seller cover your normal closing costs, plus up to 4% for extras.', 'A credit can pay closing costs or lower your rate. It can never be your down payment.', 'Short on cash? Take the credit. Staying a long time? Take the lower price.'],
 body_html=body, faq=[
 dict(q='Can a seller pay all of my closing costs?', a='Yes, if your loan allows it and the seller agrees. The limit is 3% of the price on a conventional loan with under 10% down, and 6% with FHA. It can never be more than your real costs.'),
 dict(q='Can a seller credit be used for the down payment?', a='No. A seller credit can pay closing costs, costs you pay early and points. The down payment has to come from you, a gift or a program your loan allows.'),
 dict(q='Is it rude to ask the seller for closing costs?', a='No. It is a normal part of an offer. In the LA metro, sellers gave the buyer something in more than half of sales this summer. I would keep it small when a home has several offers.'),
 dict(q='Does a seller credit lower my loan?', a='No. The price and the loan stay the same. You just bring less cash to closing. If you want a smaller loan, ask for a lower price.'),
 dict(q='Can I ask for a credit after the inspection?', a='Yes. If the inspection finds something real, you can ask for a credit in place of repairs. The seller can say yes, no or offer less, and your loan limit still counts.')],
 cta=dict(h='Want to know what to ask for?', p='Send me the house and your loan type. I will tell you how long it has been for sale and what I would ask the seller for.', href='/zoom', label='Book my 15-min call'),
 sources=[dict(label='Redfin: seller concessions by metro, August 2026', url=RF), dict(label='Fannie Mae: the most a seller can contribute', url='https://selling-guide.fanniemae.com/sel/b3-4.1-02/interested-party-contributions-ipcs'), dict(label='HUD: what a seller can pay on an FHA loan', url='https://answers.hud.gov/FHA/s/article/What-costs-can-a-seller-or-other-interested-party-pay-on-behalf-of-the-Borrower'), dict(label='VA: closing costs and seller credits', url='https://www.va.gov/housing-assistance/home-loans/funding-fee-and-closing-costs/')])
json.dump(d, open(f'{R}/drafts/{d["slug"]}.json', 'w'), ensure_ascii=False, indent=1); print(d['slug'], len(d['title']), len(d['description']), round(cutpm, 2), cutdn, cap3, cap6, round(yrs, 2))
