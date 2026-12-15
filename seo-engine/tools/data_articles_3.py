#!/usr/bin/env python3
"""Selling an inherited house in LA County (2026-12-15). Read the court, assessor, BOE and IRS pages before changing a rule.
Never say how long a trust sale "usually" takes or quote lawyer fees: neither has a source here. Then engine.py build + wire + qc."""
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = json.load(open(R + '/data/redfin-city-stats.json'))['cities']
k = lambda v: f'${v/1e6:.2f}M' if v >= 999500 else f'${round(v/1000)}K'
def T(rows): return '<table>\n' + '\n'.join('<tr>' + ''.join(f'<{"th" if n == 0 else "td"}>{c}</{"th" if n == 0 else "td"}>' for c in r) + '</tr>' for n, r in enumerate(rows)) + '\n</table>'
cs = [('Norwalk','norwalk'),('Downey','downey'),('Whittier','whittier'),('Bellflower','bellflower'),('Long Beach','long-beach'),('Lakewood','lakewood'),('La Mirada','la-mirada'),('Cerritos','cerritos'),('Pico Rivera','pico-rivera'),('Montebello','montebello')]
cs = sorted([c for c in cs if c[1] in C], key=lambda x: C[x[1]]['median_sale_price'])
under = [n for n, s in cs if C[s]['median_sale_price'] <= 750000]
print([(n, C[s]['median_sale_price']) for n, s in cs])
rows = [['City', 'Median sale price', 'Typical home under $750,000?']] + [[f'<a href="/neighborhoods/{s}">{n}</a>', k(C[s]['median_sale_price']), 'Yes' if C[s]['median_sale_price'] <= 750000 else 'No'] for n, s in cs]
ul = (under[0] if len(under) == 1 else ', '.join(under[:-1]) + ' and ' + under[-1]) if under else ''
local = f'The typical home fits under that line in {ul}. In the other cities here it does not, so many families end up in full probate if there was no trust.' if under else 'In every city here the typical home costs more than that, so many families end up in full probate if there was no trust.'
body = f'''
<p>Yes, you can sell a house you inherited in LA County, but first someone needs the legal right to sign. If the house was in a living trust, the trustee can usually sell without going to court. If there was only a will, or nothing at all, it often goes through probate, and the California courts say that typically takes 9 to 18 months.</p>
<p>I'm sorry if you're reading this because you just lost someone. Nothing here has to happen this week. Here is the order I'd go in.</p>
<h2>Who has the right to sell the house?</h2>
<p>Look at the last recorded deed. The name on it tells you which path you're on.</p>
{T([['How the deed reads', 'Who can usually sell', 'Court needed?'],
['In a living trust', 'The trustee named in the trust', 'Usually no'],
['Two owners in joint tenancy', 'The owner who is still living', 'Usually no, after paperwork is recorded'],
['One name, and it passes to a husband or wife', 'The husband or wife, after a judge signs an order', 'Often a short version'],
['One name, home worth $750,000 or less, and it was their main home', 'The people who inherit, after a judge signs an order', 'Yes, a short version'],
['One name, anything else', 'The person the judge puts in charge', 'Yes, full probate']])}
<p>A title company or a probate lawyer can read the deed for you and tell you which line is yours. Do that before you pay for repairs or sign anything.</p>
<h2>Can you skip full probate in LA County?</h2>
<p>Sometimes. For someone who died on or after April 1, 2025, California lets the family ask a judge for one order on a main home worth $750,000 or less. You wait at least 40 days after the death, a court appraiser puts a value on the home, and there is a form and a hearing. It is still one step instead of a full case. The limit is on the full value of the home, not what's left after the loan. A rental or a second home doesn't count.</p>
{T(rows)}
<p>{local} The exact number comes from an appraisal, so don't rule it out because of a guess online.</p>
<h2>Will you pay tax when you sell?</h2>
<p>Often much less than people fear. The IRS generally treats your cost as what the home was worth on the day the owner died, not what they paid in 1978. So if it was worth $850,000 that day and you sell it for $870,000, the gain is about $20,000, before the costs of selling.</p>
<p>Two things follow from that. Get an appraisal dated to the day they passed, even if you plan to keep the home. And talk to a tax pro before you move in, rent it out or wait a few years, because those choices can change the math.</p>
<h2>What happens to the property tax?</h2>
<p>The low bill your parents had usually doesn't come with the house. Under Prop 19, a child keeps most of it only by moving in, making it their main home, and filing for the homeowner's exemption within one year. If nobody moves in, the county sets a new value as of the date of death.</p>
<p>You also have to tell the county. The LA County Assessor wants a change in ownership form within 150 days of the death, or with the estate's list of property if the case is in probate. I wrote more about this in <a href="/insights/property-tax-when-you-buy-sell-or-inherit-los-angeles-county">how property tax works when you inherit</a>.</p>
<h2>Should you fix it up or sell it as is?</h2>
<p>Most inherited homes have decades of living in them. That's normal, and you don't need a remodel. Sort it into three piles.</p>
<ul><li><strong>Do it.</strong> Empty it, clean it, cut the yard, fix leaks and anything unsafe. This is cheap and it changes every photo.</li><li><strong>Price it.</strong> Paint and floors. Get a real bid, then compare it with what the next sale down the street got.</li><li><strong>Skip it.</strong> Kitchens and baths. You carry the cost, the delay and the risk, and the buyer may tear it out anyway.</li></ul>
<p>Be careful with the postcards that offer cash this week. Some are fine, and speed has real value if the home is in rough shape. But get a price for the open market first, so you know what the speed is costing you.</p>
<h2>What if your brothers and sisters don't agree?</h2>
<p>This is the hard part, and it is rarely about the house. What helps is getting everyone the same facts on the same day: one appraisal, one list of repairs with prices, and one page showing what each person would get if you sell now, fix it first, or let one person buy the others out. I can put that page together and send it to everyone at once.</p>
<h2>What should you do first?</h2>
<ol><li><strong>Keep it insured.</strong> Call the insurance company and tell them the home is empty. Many policies cover less once nobody lives there.</li><li><strong>Keep the loan paid.</strong> If there is a mortgage, call the lender and ask what they need from the family.</li><li><strong>Find the papers.</strong> The trust or will, the deed, the last tax bill and the loan statement.</li><li><strong>Order the appraisal.</strong> Ask for the value on the date of death.</li><li><strong>Talk to a probate or trust lawyer.</strong> One meeting tells you which path you're on.</li><li><strong>Then call an agent.</strong> You want a price and a plan, not pressure.</li></ol>
<p>When you get to that last one, start with <a href="/valuation">what the home is worth today</a> and <a href="/seller-net">what the family would walk away with</a>. This page explains how it generally works. It isn't legal or tax advice, and your case may be different.</p>'''
d = dict(slug='inherited-house-sale-la-county', title='Selling an Inherited House in LA County: Where to Start', h1='How do you sell a house <i>you inherited</i>?',
 description='Who can sign, when you can skip full probate, how the taxes work and what to fix first when you sell an inherited house in LA County.',
 category='Selling', keyword='selling an inherited house in Los Angeles County', lede='First find out who can sign. Everything else, from repairs to price, comes after that.',
 tldr=['If the house was in a living trust, the trustee can usually sell it without going to court.', 'Full probate typically takes 9 to 18 months, according to the California courts.', 'A main home worth $750,000 or less can use a shorter court process if the owner died on or after April 1, 2025.', 'The IRS generally counts your cost as the home\'s value on the day the owner died, so the taxable gain is often small.', 'Tell the LA County Assessor within 150 days. The low property tax usually goes away unless a child moves in.'],
 body_html=body, faq=[
 dict(q='Can you sell an inherited house before probate is finished?', a='Often yes. Once a judge puts someone in charge of the estate, that person can usually sell the home while the case is still open. Some sales need the court to approve them first, so ask the estate\'s lawyer before you list.'),
 dict(q='Do all the heirs have to agree to sell?', a='It depends on how the home is held. A trustee or the person in charge of the estate can often make the call, but they have to treat everyone fairly. If the home is already in several names, everyone on the deed has to sign.'),
 dict(q='Do I pay capital gains tax on an inherited house?', a='Only on the gain since the owner died, in most cases. The IRS generally uses the home\'s value on the date of death as your cost. If you sell soon after for about that price, there may be little or no gain. Check with a tax pro.'),
 dict(q='How long does probate take in California?', a='The California courts say a full case typically takes 9 to 18 months, and some take longer. A home in a living trust usually skips probate.'),
 dict(q='Do I have to tell the county that the owner died?', a='Yes. LA County asks for a change in ownership form within 150 days of the death, or with the estate\'s list of property if the case is in probate. A home in a trust still has to be reported.')],
 cta=dict(h='Not sure where to start?', p='Tell me what you know about the house. I will tell you what it is worth as it sits and who to call first. No rush and no pressure.', href='/zoom', label='Book my 15-min call'),
 sources=[dict(label='California Courts: what to expect in formal probate', url='https://selfhelp.courts.ca.gov/probate/formal-probate'), dict(label='Orange County Superior Court: simplified probate procedures and dollar limits', url='https://www.occourts.org/self-help/self-help-probate/wills-trusts/simplified-probate-procedures'), dict(label='IRS: gifts and inheritances, cost of inherited property', url='https://www.irs.gov/faqs/interest-dividends-other-types-of-income/gifts-inheritances/gifts-inheritances'), dict(label='California State Board of Equalization: Proposition 19', url='https://www.boe.ca.gov/prop19/'), dict(label='LA County Assessor: death of a property owner', url='https://assessor.lacounty.gov/homeowners/death-of-an-owner'), dict(label='Redfin: Downey housing market, three months ending October 2026', url=C['downey']['url'])])
json.dump(d, open(f'{R}/drafts/{d["slug"]}.json', 'w'), ensure_ascii=False, indent=1); print(d['slug'], len(d['title']), len(d['description']))
