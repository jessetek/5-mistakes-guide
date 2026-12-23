#!/usr/bin/env python3
"""Will I owe tax when I sell? (2026-12-15). IRS Topic 701 and Publication 523, FTB capital gains page, IRS Topic 409, all read that day. The $250,000/$500,000 limits were still in force (two bills to raise them were in committee).
Gains by city: seo-engine/data/zillow-buy-years.json. Update when Congress changes the limit, or with each new Zillow month."""
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); Z = json.load(open(R + '/data/zillow-buy-years.json'))['cities']
def T(rows): return '<table>\n' + '\n'.join('<tr>' + ''.join(f'<{"th" if n == 0 else "td"}>{c}</{"th" if n == 0 else "td"}>' for c in x) + '</tr>' for n, x in enumerate(rows)) + '\n</table>'
a = lambda u, t: f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
T701 = 'https://www.irs.gov/taxtopics/tc701'; P523 = 'https://www.irs.gov/publications/p523'; FTB = 'https://www.ftb.ca.gov/file/personal/income-types/capital-gains-and-losses.html'; FTB2 = 'https://www.ftb.ca.gov/file/personal/income-types/income-from-the-sale-of-your-home.html'; T409 = 'https://www.irs.gov/taxtopics/tc409'; HR = 'https://www.congress.gov/bill/119th-congress/house-bill/1340'; ZH = 'https://www.zillow.com/research/data/'
F = 'Downey,Whittier,Norwalk,Pico Rivera,Long Beach,Lakewood,Bellflower,Cerritos,La Mirada,Montebello,La Habra,Anaheim,Santa Ana,Garden Grove,Fullerton,Huntington Beach'.split(',')
g = lambda c, y: Z[c]['now'] - Z[c][y]; k = lambda n: f'${n / 1e6:.2f}M' if n >= 999500 else f'${round(n / 1000)}K'
cell = lambda n: f'<strong>{k(n)}</strong>' if n > 250000 else k(n)
rows = [['City', 'Bought 2000', 'Bought 2012', 'Bought 2016', 'Bought 2020']] + [[c] + [cell(g(c, y)) for y in ('2000-06', '2012-06', '2016-06', '2020-06')] for c in F]
D = Z['Downey']; sell = D['now']; fee = round(sell * .057, -2); gain = sell - D['2012-06']; fix = 40000; net = gain - fee - fix; over = net - 250000
ov20 = [c for c in F if g(c, '2020-06') > 250000]; allLA = [c for c in Z if Z[c]['2020-06']]; n20 = sum(Z[c]['now'] - Z[c]['2020-06'] > 250000 for c in allLA); n12 = sum(1 for c in Z if Z[c]['2012-06'] and Z[c]['now'] - Z[c]['2012-06'] > 500000)
print(len(allLA), n20, n12, ov20, k(gain), fee, net, over)
body = f"""
<p>Maybe not. Capital gains tax on a house only hits the profit, and if it's the home you live in, the first $250,000 of profit is tax free. For a married couple it's $500,000. You have to have owned it and lived there for two of the last five years.</p>
<p>That used to cover almost everybody. Here, it doesn't anymore. The typical <a href="/neighborhoods/downey">Downey</a> home has gone up about {k(g('Downey', '2020-06'))} since the middle of 2020. So a single owner who bought six years ago can already be at the limit.</p>
<h2>How much has your home gone up since you bought it?</h2>
<p>This is the change in the typical home value in each city, from the month of June that year to November 2026. The numbers in bold are over $250,000.</p>
{T(rows)}
<p>It comes from {a(ZH, 'Zillow’s city data')}. Your house isn't the typical house, so use this to see which side of the line you're close to, not to do your taxes. Out of {len(allLA)} places I track in LA and Orange County, {n20} went up by more than $250,000 just since 2020. And in {n12} of them, the typical home is up more than $500,000 since 2012.</p>
<h2>What counts as profit?</h2>
<p>It's not the price you sell for, and it's not the check you get at closing. It's the sale price, minus what you paid, minus what it cost to sell, minus the bigger improvements you made. Your mortgage has nothing to do with it. People mix that up all the time.</p>
<p>Here’s how it works on a real number. Say you bought a typical Downey house in June 2012 for about {k(D['2012-06'])} and sold it now for {k(sell)}:</p>
{T([['', 'Amount'], ['Sale price', f'${sell:,}'], ['What you paid in 2012', f"${D['2012-06']:,}"], ['Cost to sell, about 5.7%', f'${fee:,.0f}'], ['New roof and kitchen, as an example', f'${fix:,}'], ['Profit for taxes', f'${net:,.0f}']])}
<p>A married couple who lived there owes nothing on that. A single owner would have about ${over:,.0f} over the limit, and that's the only part that gets taxed.</p>
<h2>What would the tax be?</h2>
<p>For most people the federal rate on that extra part is 15%. It can be 0% or 20%, depending on your income. The {a(T409, 'IRS has the income lines')}. California is different. It {a(FTB, 'doesn’t have a lower rate')} for this, so the state taxes it like your paycheck.</p>
<p>If you make a lot, there can be one more federal tax of 3.8%. This is where you want a tax person, before you list, not in April.</p>
<h2>How do you lower it?</h2>
<ul>
<li><strong>Find your receipts.</strong> A new roof, a kitchen, windows, an addition, a new AC. Those add to what the house cost you. Paint and small repairs don't.</li>
<li><strong>Count the selling costs.</strong> <a href="/insights/cost-to-sell-a-house-in-downey">Commission, escrow and title</a>, and <a href="/insights/transfer-tax-by-city-los-angeles-orange-county">transfer tax</a> all come off the profit.</li>
<li><strong>Check your dates.</strong> If you moved out, you have three years to sell before you lose the two out of five.</li>
<li><strong>Ask about a partial break.</strong> If you have to sell early for a job, your health, or some other surprises, the IRS may still give you part of it.</li>
</ul>
<h2>What if your spouse passed away?</h2>
<p>You can still use the full $500,000 if you sell within two years and haven't remarried. Also, California is a community property state, so the house may get a new starting value on the day they passed. That can wipe out most of the gain. The same thing can happen with <a href="/insights/inherited-house-sale-la-county">a house you inherit</a>. Get it appraised as of that date.</p>
<h2>Is the $250,000 limit going to change?</h2>
<p>It hasn't moved since 1997. There's {a(HR, 'a bill in Congress')} to double it to $500,000 and $1 million, and another one to drop the limit completely. As of December 2026, neither one has passed. I wouldn't plan a sale around it, and I wouldn't ignore it either if you're way over and not in a hurry.</p>
<h2>One thing to do this week</h2>
<p>Look up what you paid, and write down the big things you've done to the house since. Then take today's value and subtract. If you're under the limit, you can stop thinking about it. If you're over, call a tax person first and me second. I can tell you <a href="/valuation">what it would sell for</a> and <a href="/seller-net">what you’d walk away with</a>, but I can't give you tax advice.</p>
"""
json.dump(dict(slug='capital-gains-tax-selling-a-house-los-angeles-orange-county', published='2026-12-15', title='Capital Gains Tax on a House in LA and Orange County', h1='Will you owe tax <i>when you sell?</i>',
 description='The first $250,000 of profit is tax free, $500,000 if you are married. See how much homes in Downey and 15 other cities gained since 2000, 2012 and 2020.', category='Selling', keyword='capital gains tax on a house',
 lede='The limit hasn’t moved since 1997. Your house has.', city='downey',
 tldr=['The first $250,000 of profit on your own home is tax free. For a married couple it is $500,000.', f"The typical Downey home is up about {k(g('Downey', '2020-06'))} since mid 2020, and {k(g('Downey', '2012-06'))} since 2012.", 'Only the part over the limit is taxed. California taxes it like regular income.'],
 body_html=body, faq=[
  dict(q='Do I pay capital gains tax if I sell my house in Downey?', a='Only on the profit over $250,000, or over $500,000 if you are married and file together. You need to have owned and lived in it for two of the last five years.'),
  dict(q='Do I have to buy another house to avoid the tax?', a='No. That was an old rule and it ended in 1997. You can rent, buy, or move out of state and still use the break.'),
  dict(q='Does paying off my mortgage change the tax?', a='No. The tax is on the profit, not on the cash you get. What you owe the bank does not count either way.'),
  dict(q='How often can I use the $250,000 break?', a='Once every two years, as long as each home was the one you lived in for two of the five years before the sale.')],
 cta=dict(h='Want to know which side of the line you’re on?', p='Send me the address and the year you bought. I will tell you what it would sell for and what it would cost to sell.', href='/valuation', label='Get my number'),
 sources=[dict(label='IRS Topic 701: sale of your home', url=T701), dict(label='IRS Publication 523: selling your home', url=P523), dict(label='IRS Topic 409: capital gains rates', url=T409), dict(label='California FTB: sale of your home', url=FTB2), dict(label='California FTB: capital gains', url=FTB), dict(label='Congress.gov: More Homes on the Market Act', url=HR), dict(label='Zillow Home Value Index by city', url=ZH)]),
 open(R + '/drafts/capital-gains-tax-selling-a-house-los-angeles-orange-county.json', 'w'), ensure_ascii=False, indent=1)
