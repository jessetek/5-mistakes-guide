#!/usr/bin/env python3
"""FHA or conventional on the median Downey home (2026-12-15). FHA: 1.75% upfront; yearly 0.75% on loans over $726,200 with under 5% down, for the life
of the loan; 580 score for 3.5% down (HUD ML 2023-05 and Handbook 4000.1, read through a lender page that links HUD). Conventional: 3% down stops at the
basic limit; Fannie Mae dropped the fixed 620 score Nov 16, 2025; PMI can be dropped at 80%, ends at 78% (CFPB). We never quote a PMI range: no primary
source found, so the page shows the break even instead. Update RATE and the limits each January."""
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); C = json.load(open(R + '/data/redfin-city-stats.json'))['cities']
P = C['downey']['median_sale_price']; RATE = 7.23; r = RATE / 1200; m = lambda v: f'${v:,.0f}'; h = lambda v: f'${round(v / 100) * 100:,.0f}'; t = lambda v: f'${round(v / 10) * 10:,.0f}'
pm = lambda L: L * r / (1 - (1 + r) ** -360)
def T(rows): return '<table>\n' + '\n'.join('<tr>' + ''.join(f'<{"th" if n == 0 else "td"}>{c}</{"th" if n == 0 else "td"}>' for c in x) + '</tr>' for n, x in enumerate(rows)) + '\n</table>'
LF = P * .965; FEE = LF * .0175; piF = pm(LF + FEE); mip = LF * .0075 / 12; totF = piF + mip
L3 = P * .97; pi3 = pm(L3); L5 = P * .95; pi5 = pm(L5); b3 = totF - pi3; b5 = totF - pi5
body = f'''
<p>FHA is usually easier to get. Conventional is usually cheaper to keep. If your credit score is in the 600s or your debts run high, start with FHA. If your score is 700 or better, ask for both quotes, because conventional often wins and its mortgage insurance goes away.</p>
<p>That's the short answer. Here's the long one, with real numbers for a home around here instead of a $300,000 example from another state.</p>
<h2>What is the difference between FHA and conventional?</h2>
{T([['', 'FHA', 'Conventional'],
['Lowest down payment', '3.5%', '3%, or 5% on bigger loans'],
['Credit score', '580 for 3.5% down', 'Set by the lender'],
['Upfront fee', '1.75% of the loan', 'None'],
['Monthly mortgage insurance', 'Yes, same price for every score', 'Yes under 20% down, cheaper with better credit'],
['When it ends', 'Never, if you put down less than 10%', 'You can ask at 80% if your payments are current, and it ends at 78%'],
['The house itself', 'Must pass FHA safety checks', 'Fewer checks'],
['Condos', 'The building must be approved', 'Easier, but it has rules too']])}
<p>One thing changed recently. Fannie Mae used to require a 620 score. Since November 2025 its computer looks at your whole file instead. Many lenders still set their own floor, so one no isn't the final answer.</p>
<h2>What does each one cost on a Downey home?</h2>
<p>The median Downey home sells for {m(P)}. I used {RATE}% for every loan so you can see the difference in fees. Your real rates won't match, and FHA rates are often a bit lower, so ask for both. The last two columns are conventional.</p>
{T([['', 'FHA, 3.5%', '3% down', '5% down'],
['Down payment', m(P*.035), m(P*.03), m(P*.05)],
['Fee added to the loan', m(FEE), '$0', '$0'],
['Monthly loan payment', t(piF), t(pi3), t(pi5)],
['Monthly mortgage insurance', t(mip), 'Your quote', 'Your quote']])}
<p>Property tax and home insurance are the same either way, so I left them out. The 3% loan works at this price starting January 1, when <a href="/insights/2027-loan-limits-los-angeles-orange-county">the 2027 loan limits</a> begin.</p>
<h2>How do I know which one is cheaper for me?</h2>
<p>Ask the lender for one number: the monthly mortgage insurance on the conventional loan. On this house, if it's under about {h(b3)} a month with 3% down, conventional costs less each month than FHA. With 5% down, the line is about {h(b5)}.</p>
<p>Now look further out. The conventional insurance ends one day. On FHA with a small down payment it doesn't, unless you refinance or sell. If you plan to stay ten years, that matters more than a small gap in the first payment.</p>
<h2>Do sellers care which loan I use?</h2>
<p>Some do. An FHA appraiser also checks for safety problems, like peeling paint on an older house, a broken heater or missing handrails. Most homes in Downey, Norwalk and Whittier were built decades ago, so this comes up. The seller may have to fix something before closing.</p>
<p>It isn't a deal breaker. I look at the house for those things before we write the offer, and we can talk about them with the seller up front. A strong <a href="/pre-approval">pre-approval</a> and a clean offer do more than the name of the loan. FHA also lets <a href="/insights/seller-credit-closing-costs-los-angeles-orange-county">the seller pay more of your closing costs</a>.</p>
<h2>Which loan should I pick?</h2>
<ul><li><strong>Pick FHA if</strong> your score is between 580 and the 600s, your debts are high for your income, or you had a credit problem in the last few years.</li>
<li><strong>Pick conventional if</strong> your score is 700 or better, you're buying a condo in a building FHA hasn't approved, or the house needs work.</li>
<li><strong>Ask about VA first if</strong> you or your spouse served. The person who served usually has to be on the loan. It can be zero down with no monthly mortgage insurance, though most buyers pay a one time VA fee.</li></ul>
<h2>What should I do next?</h2>
<p>Get both quotes from the same lender on the same day, so the rates are fair to compare. Then check <a href="/insights/income-needed-to-buy-a-house-los-angeles-orange-county">how much income your price takes</a>, see <a href="/insights/down-payment-assistance-california">which down payment programs are open</a>, and run the payment in my <a href="/calculator">mortgage calculator</a>. If you're looking here in town, start with my <a href="/neighborhoods/downey">Downey guide</a> and <a href="/first-time-buyer-downey">first time buyer page</a>. I'm a realtor, not a lender, so yours has the last word on rates and approval.</p>'''
d = dict(slug='fha-vs-conventional-los-angeles-orange-county', title='FHA vs Conventional Loans in LA and Orange County', h1='FHA vs conventional: <i>which loan</i> is better here?',
 description=f'FHA is easier to get. Conventional is often cheaper to keep. See both on the median Downey home, with the down payment, the fees and the monthly cost.',
 category='Buying', keyword='fha vs conventional', lede='FHA is easier to get. Conventional is usually cheaper to keep. Here are both on a real Downey price.',
 tldr=['FHA: 3.5% down with a 580 score. Easier on credit and debt.', 'Conventional: as low as 3% down if a buyer has not owned a home in three years, or your income is under a set limit. Otherwise plan on 5%. The mortgage insurance ends.', f'On the median Downey home, {m(P)}, FHA insurance is about {t(mip)} a month, plus {h(FEE)} added to the loan.', f'If your conventional insurance quote is under about {h(b3)} a month, conventional is cheaper from day one.', 'Get both quotes from one lender on the same day.'],
 body_html=body, faq=[
 dict(q='Is FHA or conventional better for a first time buyer?', a='It depends on your credit. With a score in the 600s or a lot of debt, FHA is usually the easier yes. With a score of 700 or better, conventional is often cheaper, and the mortgage insurance ends.'),
 dict(q='Can I get rid of FHA mortgage insurance?', a='If you put down less than 10%, it stays for the life of the loan. Most people get rid of it by refinancing into a conventional loan or by selling. With 10% down or more, it ends after 11 years.'),
 dict(q='What credit score do I need for a conventional loan?', a='There is no single number anymore. Fannie Mae dropped its fixed 620 rule in November 2025 and looks at your whole file. Many lenders still want 620 or more, so ask more than one.'),
 dict(q='Do I need 20% down for a conventional loan?', a='No. You can put down 3% or 5%. Under 20% you pay mortgage insurance, and you can ask to drop it once you owe 80% of what the home was worth when you bought it.'),
 dict(q='Can I buy a fixer with an FHA loan?', a='Only if it is safe to live in. Peeling paint, a bad roof or no heat can stop a regular FHA loan. There is a special FHA loan that includes repair money, but it takes longer.')],
 cta=dict(h='Want both numbers for your price?', p='Tell me your city, your down payment and a rough credit score. I will show you what to ask the lender.', href='/zoom', label='Book my 15-min call'),
 sources=[dict(label='FHA loan rules: score, down payment and mortgage insurance', url='https://jd.mortgage/fha-loan-requirements/'), dict(label='Orrick: Fannie Mae removes its minimum credit score, November 2025', url='https://infobytes.orrick.com/2025-11-14/fannie-mae-updates-selling-guide-removes-minimum-credit-score-for-loans-using-desktop-underwriter/'), dict(label='Fannie Mae: who can use 3% down', url='https://singlefamily.fanniemae.com/learning-center/originating-and-underwriting/faqs-97-ltv-options'), dict(label='CFPB: when mortgage insurance ends', url='https://www.consumerfinance.gov/ask-cfpb/when-can-i-remove-private-mortgage-insurance-pmi-from-my-loan-en-202/'), dict(label='Redfin: Downey housing market, three months ending October 2026', url=C['downey']['url'])])
json.dump(d, open(f'{R}/drafts/{d["slug"]}.json', 'w'), ensure_ascii=False, indent=1); print(d['slug'], len(d['title']), len(d['description']), round(totF), round(b3), round(b5), round(mip), round(FEE))
