#!/usr/bin/env python3
"""Two how-to articles (2026-12-15): selling and buying at the same time, and buyer closing costs. All math is done here so the
text and tables can't disagree. Writes the drafts; then run engine.py build + wire + qc."""
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = json.load(open(R + '/data/redfin-city-stats.json'))['cities']; RATE = 7.23
m = lambda v: f'${round(v):,}'; h = lambda v: m(round(v / 100) * 100); k = lambda v: f'${v/1e6:.2f}M' if v >= 999500 else f'${round(v/1000)}K'
def T(rows): return '<table>\n' + '\n'.join('<tr>' + ''.join(f'<{"th" if n == 0 else "td"}>{c}</{"th" if n == 0 else "td"}>' for c in r) + '</tr>' for n, r in enumerate(rows)) + '\n</table>'
def RF(n, s): return dict(label=f'Redfin: {n} housing market, three months ending October 2026', url=C[s]['url'])
PM = dict(label='Freddie Mac: average mortgage rates, week of December 10, 2026', url='https://www.freddiemac.com/pmms')
CTA = lambda h_, p, href, l: dict(h=h_, p=p, href=href, label=l)
def out(d): json.dump(d, open(f'{R}/drafts/{d["slug"]}.json', 'w'), ensure_ascii=False, indent=1); print(d['slug'], len(d['title']), len(d['description']))

# ---------- 1. sell and buy at the same time
cs = [('Norwalk', 'norwalk'), ('Downey', 'downey'), ('Whittier', 'whittier'), ('Bellflower', 'bellflower'), ('Long Beach', 'long-beach'), ('Lakewood', 'lakewood'), ('La Mirada', 'la-mirada'), ('Cerritos', 'cerritos'), ('Fullerton', 'fullerton'), ('Anaheim', 'anaheim')]
rows = [['City', 'Median sale price', 'Days to find a buyer', 'Plus a 30 to 45 day escrow']] + [[f'<a href="/neighborhoods/{s}">{n}</a>', k(C[s]['median_sale_price']), str(C[s]['median_days_on_market']), f"{C[s]['median_days_on_market']+30} to {C[s]['median_days_on_market']+45} days"] for n, s in sorted(cs, key=lambda x: C[x[1]]['median_days_on_market'])]
dd = C['downey']['median_days_on_market']
body = f'''
<p>Most owners here who buy and sell a house at the same time do it one of four ways: sell first and stay in the home for a few weeks, close both homes the same day, make an offer that depends on your sale, or buy first with money pulled from your equity. If you need the cash from your current home to buy the next one, start with the first two.</p>
<p>The fear is always the same. You sell and have nowhere to go, or you buy and get stuck with two payments. Both are avoidable, but you have to pick the plan before the sign goes up, not after you get an offer.</p>
<h2>What are the four ways to sell and buy at the same time?</h2>
{T([['Plan', 'Good when', 'The catch'],
['Sell first, then rent it back', 'You need your equity to buy', 'You have a set number of days to find the next home'],
['Close both the same day', 'Both deals are already lined up', 'If one is late, both are late'],
['Offer that depends on your sale', 'The home you want has been sitting', 'Sellers with other offers often say no'],
['Buy first, sell after', 'You have strong income and a lot of equity', 'You may carry two homes for a while']])}
<h2>How do you sell first without moving twice?</h2>
<p>Ask for a rent-back. Your sale closes, you get your money, and you stay in the home as the occupant for an agreed number of days while you close on the next one.</p>
<ul><li><strong>Keep it short.</strong> California agents use one form for stays under 30 days and a regular lease for 30 days or more. The longer one makes the buyer your landlord, so many buyers prefer the short one.</li><li><strong>Ask up front.</strong> Put it in your listing terms, so every offer already includes it.</li><li><strong>Expect to pay for it.</strong> A common daily fee is close to what the buyer's new home costs them each day. Sometimes a buyer gives you a week free to win the house.</li><li><strong>Know the limit.</strong> A buyer who is using a loan for a home they'll live in usually has to move in within about 60 days.</li></ul>
<h2>Can you buy before you sell?</h2>
<p>Yes, if the lender can make the numbers work. There are three common ways to get the down payment out of a home you still own.</p>
<ul><li><strong>A home equity line.</strong> Open it before you list. Many lenders won't open one on a home that's already for sale.</li><li><strong>A bridge loan.</strong> This is a short loan against your current home. Fannie Mae allows it for a down payment as long as the new home isn't used as security for it, and you can qualify for both homes and the bridge loan together.</li><li><strong>Savings or family help.</strong> Then you pay your new loan down when the old home sells. Ask the lender about a recast, which lowers the payment without a new loan.</li></ul>
<p>Here's a rule that helps a lot of people. Normally a lender counts both house payments. Under Fannie Mae's rules, they can leave out the old one if you show them the signed contract on your current home and proof that the buyer's loan contingency is cleared. So you may not need to close your sale first. You may just need it far enough along.</p>
<h2>How long will your home take to sell?</h2>
<p>This is the number that sets your whole calendar. In Downey the median home took {dd} days to find a buyer, so plan on {dd+30} to {dd+45} days from listing to money in hand.</p>
{T(rows)}
<p>Those are medians. Half of homes took longer. A home that's priced right and looks good online usually beats them, and I'd still build your plan around the slower number.</p>
<h2>What does a normal timeline look like?</h2>
<ol><li><strong>Week 1.</strong> Get a real value on your home and a pre-approval on the next one. Know both numbers before anything else.</li><li><strong>Weeks 2 to 4.</strong> Fix, clean, photograph. Start looking at homes, but don't write an offer yet.</li><li><strong>Weeks 5 to 10.</strong> List it. Choose the offer with the best terms for you, not only the highest price. A free rent-back can be worth more than a few thousand dollars.</li><li><strong>Once your buyer clears contingencies.</strong> Now write strong offers on the next home. Your money is close to certain, and sellers can see it.</li><li><strong>Closing.</strong> Close your sale, then your purchase, and use the rent-back days to move once.</li></ol>
<h2>What about taxes?</h2>
<p>Two rules come up every time. I'm not a tax person, so confirm both with yours.</p>
<ul><li><strong>Your profit.</strong> The IRS lets you exclude up to $250,000 of gain on your main home, or $500,000 on a joint return, if you owned and lived in it for two of the last five years.</li><li><strong>Your property tax.</strong> If you're 55 or older, Prop 19 can let you take your low tax base to another home in California. You can buy the new one first, as long as the old one sells within two years. Until it sells, you pay the full tax on the new home.</li></ul>
<h2>Which plan should you pick?</h2>
<p>If you need the equity, sell first with a rent-back. If you have a big cushion and you found the one, buy first. If you can't decide, sell first. It's easier to find a home with cash in hand than to rush a sale because two payments are due.</p>
<p>Start with <a href="/seller-net">what you'd walk away with</a>, then take the <a href="/move">Move Up Quiz</a> to see which plan fits. If you want the cost side too, here's <a href="/insights/cost-to-sell-a-house-in-downey">what it costs to sell</a> and <a href="/insights/la-county-closing-costs-2026">what buyers pay at closing</a>.</p>'''
out(dict(slug='buy-and-sell-at-the-same-time-socal', title='How to Sell and Buy a House at the Same Time in LA and OC', h1='How do you sell and buy a house <i>at the same time</i>?',
 description=f'Four ways to sell your home and buy the next one in LA and Orange County, how long each city takes to sell, and how to avoid two payments or moving twice.',
 category='Selling', keyword='buy and sell house at the same time', lede='You can do both without moving twice or paying for two homes. It comes down to picking the plan first.',
 tldr=['If you need your equity to buy, sell first and ask for a rent-back, so you stay a few weeks after closing.', f'Plan on {dd+30} to {dd+45} days from listing to closing in Downey: {dd} days to find a buyer, then escrow.', 'A lender can leave out your old payment once your sale is in contract and the buyer\'s loan contingency is cleared (Fannie Mae).', 'Want a home equity line for the down payment? Open it before you list.', 'If you\'re 55 or older, Prop 19 may let you keep your low property tax base.'],
 body_html=body, faq=[
 dict(q='Is it better to sell first or buy first?', a='Sell first if you need the money from your home to buy the next one. Buy first only if you can qualify for both homes and handle two payments for a few months.'),
 dict(q='What is a rent-back?', a='You close the sale, get paid, and stay in the home for an agreed number of days while you move into the next one. Under 30 days uses a short California form. Thirty days or more uses a regular lease.'),
 dict(q='Can I make an offer that depends on selling my house?', a='Yes. It works best on a home that has been on the market for a while. If a seller has other offers, they will often choose one that does not depend on a sale.'),
 dict(q='Do I have to qualify for two mortgages?', a='Often yes, if you buy first. Under Fannie Mae\'s rules the old payment can be left out once you have a signed contract on your current home and the buyer\'s financing contingency is cleared.'),
 dict(q='How long does it take to sell and buy?', a=f'Plan on about three to four months. In Downey the median home took {dd} days to find a buyer, then 30 to 45 days in escrow, plus a few weeks to get ready.')],
 cta=CTA('Want to map out your dates?', 'Tell me what you own and what you want next. I will lay out both timelines and tell you which one I would pick.', '/zoom', 'Book my 15-min call'),
 sources=[RF('Downey', 'downey'), RF('Long Beach', 'long-beach'), dict(label='Fannie Mae Selling Guide: current home pending sale', url='https://selling-guide.fanniemae.com/sel/b3-6-06/qualifying-impact-other-real-estate-owned'), dict(label='Fannie Mae Selling Guide: bridge loans', url='https://selling-guide.fanniemae.com/sel/b3-4.3-14/bridgeswing-loans'), dict(label='San Diego Association of Realtors: occupancy after closing', url='https://www.sdar.com/news/navigating-post-closing-occupancy/'), dict(label='IRS Topic 701: sale of your home', url='https://www.irs.gov/taxtopics/tc701'), dict(label='California State Board of Equalization: Proposition 19', url='https://www.boe.ca.gov/prop19/')]))

# ---------- 2. closing costs
P = C['downey']['median_sale_price'] // 1000 * 1000
def cost(p, down=.20):
    L = p * (1 - down); esc = 250 + 2 * p / 1000
    fees = [('Lender fees', 1200, 2500), ('Appraisal', 500, 800), ('Escrow, your side', esc, esc), ("Lender's title policy", .001 * L, .002 * L), ('Notary, recording and small fees', 300, 600), ('Inspections, paid before closing', 500, 900)]
    pre = [('Interest to the end of the month, about 15 days', L * RATE / 100 / 365 * 15,) * 1 + (L * RATE / 100 / 365 * 15,), ('Home insurance, first year', 1800, 1800), ('Property tax held by the lender, 2 to 6 months', p * .012 / 12 * 2, p * .012 / 12 * 6)]
    return fees, pre, sum(a for _, a, _ in fees + pre), sum(b for _, _, b in fees + pre)
F, PR, lo, hi = cost(P); r = lambda a, b: h(a) if round(a / 100) == round(b / 100) else f'{h(a)} to {h(b)}'
tab = T([['What you pay', f'On a {m(P)} home, 20% down']] + [[n, r(a, b)] for n, a, b in F] + [[n, r(a, b)] for n, a, b in PR] + [['<strong>Total</strong>', f'<strong>{h(lo)} to {h(hi)}</strong>']])
tot = T([['Price', 'My line by line math', 'What I tell people to save, 2% to 3%']] + [[m(p), f'{h(cost(p)[2])} to {h(cost(p)[3])}', f'{h(p*.02)} to {h(p*.03)}'] for p in (600000, 750000, P, 1000000, 1200000)])
pl, ph = lo / P * 100, hi / P * 100
body = f'''
<p>For closing costs in Los Angeles County, buyers should plan on about 2% to 3% of the price, on top of the down payment. On the median Downey home at {m(P)}, that's {h(P*.02)} to {h(P*.03)}. Sellers pay a different list, mostly commission.</p>
<p>About half of the line by line bill below isn't really a fee. It's your own insurance, interest and property tax, paid early. That's why two lenders can quote very different totals for the same house.</p>
<h2>What do buyers pay at closing in LA County?</h2>
{tab}
<p>The interest line uses {RATE}%, the Freddie Mac average for the week of December 10, 2026. Escrow uses a common local formula, $250 plus $2 for every $1,000 of price. The rest are my planning ranges, not quotes. Your lender has to give you the real ones in writing.</p>
<h2>Why plan on 2% to 3% if the math says less?</h2>
<p>My table adds up to {pl:.1f}% to {ph:.1f}%. I still tell people to save 2% to 3%, because these show up often and they're not in the table:</p>
<ul><li>Points, if you pay to lower your rate. One point is 1% of the loan.</li><li>HOA document and transfer fees on a condo or townhome.</li><li>Part of your own agent's fee, if the seller doesn't cover it. It has to be in writing before you tour.</li><li>Paying the seller back for property tax they already paid past your closing date.</li><li>Repairs or a home warranty you decide to buy.</li></ul>
{tot}
<h2>What do sellers pay?</h2>
<p>Sellers usually pay the agents they agreed to pay, their side of escrow, the owner's title policy, and the transfer tax. I broke that down with real numbers in <a href="/insights/cost-to-sell-a-house-in-downey">what it costs to sell a house in Downey</a>, and my <a href="/seller-net">net proceeds calculator</a> does it for your price.</p>
<h2>How much is the transfer tax in LA County?</h2>
<p>The county charges $1.10 for every $1,000 of price. On {m(P)} that's about {m(P/1000*1.1)}. The seller usually pays it here, but it's negotiable.</p>
<p>Five cities add their own tax on top: Los Angeles, Culver City, Santa Monica, Pomona and Redondo Beach. In the City of LA there's also an extra tax on sales over $5.4 million. <a href="/neighborhoods/downey">Downey</a>, <a href="/neighborhoods/whittier">Whittier</a>, <a href="/neighborhoods/norwalk">Norwalk</a>, <a href="/neighborhoods/pico-rivera">Pico Rivera</a>, <a href="/neighborhoods/long-beach">Long Beach</a> and <a href="/neighborhoods/cerritos">Cerritos</a> aren't on that list.</p>
<h2>How can you pay less at closing?</h2>
<ul><li><strong>Ask the seller for a credit.</strong> On a home you'll live in, Fannie Mae lets the seller cover up to 3% of the price with under 10% down, 6% with 10% to 25% down, and 9% with 25% or more.</li><li><strong>Close near the end of the month.</strong> You prepay fewer days of interest. On this loan each day is about {m(P*.8*RATE/100/365)}. Your first payment also comes sooner, so it helps your cash at closing, not your total cost.</li><li><strong>Get two or three <a href="/pre-approval">loan quotes</a> the same day.</strong> Compare the lender fees, not the totals. Taxes and insurance will be about the same with anyone.</li><li><strong>Check help programs.</strong> Some <a href="/insights/down-payment-assistance-california">down payment programs</a> can also go toward closing costs.</li></ul>
<h2>When do you find out the real number?</h2>
<p>Twice. The lender must send a Loan Estimate within three business days of your application. Then you get a Closing Disclosure at least three business days before you close. Put them side by side. If a fee jumped, ask why before you sign.</p>
<p>And call your escrow officer at a number you already have before you wire anything. Fake wiring emails are real, and the money is very hard to get back.</p>
<p>Insurance is the number people guess at most. Here is <a href="/insights/california-fair-plan-home-insurance-buyers">how to get a home insurance quote, and what the FAIR Plan covers</a>.</p>
<h2>One thing to do next</h2>
<p>Add 3% to your down payment and see if you're still comfortable. If it's tight, we can <a href="/insights/seller-credit-closing-costs-los-angeles-orange-county">ask the seller for a credit</a> in the offer. Run your price in my <a href="/calculator">mortgage calculator</a>, or see <a href="/insights/income-needed-to-buy-a-house-los-angeles-orange-county">how much income each city takes</a>.</p>'''
out(dict(slug='la-county-closing-costs-2026', title='LA County Closing Costs for Buyers in 2026, Line by Line', h1='What do buyers pay <i>at closing</i> in LA County?',
 description=f'Plan on 2% to 3% of the price. See every line a buyer pays on a {m(P)} home in LA County, the cities with extra transfer tax, and ways to pay less.',
 category='Buyer Education', keyword='closing costs los angeles county', lede='Every line, with real math on a Downey price, and which ones you can shrink.',
 tldr=[f'Plan on 2% to 3% of the price on top of your down payment: {h(P*.02)} to {h(P*.03)} on a {m(P)} home.', 'Your own insurance, interest and property tax, paid early, are about half of the line by line bill. They are not really fees.', 'The county transfer tax is $1.10 per $1,000, and the seller usually pays it.', 'Los Angeles, Culver City, Santa Monica, Pomona and Redondo Beach add a city transfer tax.', 'With under 10% down, a seller can cover up to 3% of the price on a Fannie Mae loan.'],
 body_html=body, faq=[
 dict(q='How much are closing costs on an $800,000 house in California?', a=f'Plan on about $16,000 to $24,000 as a buyer, which is 2% to 3%. With 20% down in LA County, the standard lines alone come to about {h(cost(800000)[2])} to {h(cost(800000)[3])}.'),
 dict(q='Who pays closing costs in Los Angeles, the buyer or the seller?', a='Both. The buyer pays the loan costs, their side of escrow, and prepaid insurance, interest and taxes. The seller usually pays the owner\'s title policy, the transfer tax and the agent fees they agreed to.'),
 dict(q='Can closing costs be added to the loan?', a='Not usually on a purchase. What you can do is ask the seller for a credit, or take a slightly higher rate in exchange for a lender credit.'),
 dict(q='Is the down payment part of closing costs?', a='No. They are separate. Your cash to close is the down payment plus closing costs, minus the deposit you already put in escrow.'),
 dict(q='Does Downey have a city transfer tax?', a='Downey is not one of the five LA County cities the Recorder lists with their own transfer tax. Sellers there pay the county tax of $1.10 per $1,000.')],
 cta=CTA('Want your real number?', 'Send me the price and your down payment. I will walk you through each line and where we can ask for a credit.', '/zoom', 'Book my 15-min call'),
 sources=[RF('Downey', 'downey'), PM, dict(label='LA County Recorder: documentary transfer tax', url='https://www.lavote.gov/home/recorder/property-document-recording/documentary-transfer-taxes/general-info'), dict(label='Fannie Mae Selling Guide: seller credit limits', url='https://selling-guide.fanniemae.com/sel/b3-4.1-02/interested-party-contributions-ipcs'), dict(label='CFPB: the Loan Estimate', url='https://www.consumerfinance.gov/ask-cfpb/what-is-a-loan-estimate-en-1995/'), dict(label='CFPB: the Closing Disclosure', url='https://www.consumerfinance.gov/ask-cfpb/what-is-a-closing-disclosure-en-1983/')]))
print('share prepaid', sum(b for *_, b in PR) / hi, sum(x[1] for x in PR) / lo)
