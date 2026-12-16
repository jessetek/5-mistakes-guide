#!/usr/bin/env python3
"""Buying a home with an ITIN (2026-12-15). Read at the source that day: HUD Mortgagee Letter 2025-09 (FHA case numbers from May 25, 2025), Fannie Mae
B2-2-01 and B2-2-02, Redwood Credit Union's ITIN page (20% down, work papers), OCC bulletin 2026-57a. No legal advice, and no talk about who lives where."""
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); C = json.load(open(R + '/data/redfin-city-stats.json'))['cities']
m = lambda v: f'${v:,.0f}'; th = lambda v: m(round(v / 1000) * 1000)
def T(rows): return '<table>\n' + '\n'.join('<tr>' + ''.join(f'<{"th" if n == 0 else "td"}>{c}</{"th" if n == 0 else "td"}>' for c in x) + '</tr>' for n, x in enumerate(rows)) + '\n</table>'
HUD = 'https://www.hud.gov/sites/dfiles/OCHCO/documents/2025-09hsgml.pdf'; F1 = 'https://selling-guide.fanniemae.com/sel/b2-2-01/general-borrower-eligibility-requirements'; F2 = 'https://selling-guide.fanniemae.com/sel/b2-2-02/non-us-citizen-borrower-eligibility-requirements'; OCC = 'https://www.occ.gov/news-issuances/news-releases/2026/nr-ia-2026-57a.pdf'; RCU = 'https://www.redwoodcu.org/loans/home/itin-mortgages/'
a = lambda u, t: f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
cty = [('Pico Rivera', 'pico-rivera'), ('Norwalk', 'norwalk'), ('Bellflower', 'bellflower'), ('Downey', 'downey'), ('Whittier', 'whittier')]
body = f"""
<p>Yes, you can buy a home in California with an ITIN. There's no rule that says you need a Social Security number to own property. The hard part is the loan. You can't use FHA, and most big banks will say no. Some credit unions and private lenders make ITIN loans, and each one sets its own rules.</p>
<p>I've helped a family do it in Pico Rivera, with 15% down and 28 days from offer to keys. You can read <a href="/case-studies/carlos-pico-rivera-itin-loan">how that purchase went</a>. Here's what I'd want you to know before you call a lender.</p>
<h2>Which loans can you get with an ITIN?</h2>
{T([['Loan', 'Can you use it with an ITIN?'],
['ITIN loan from a credit union or private lender', 'Yes. This is the usual path. Rules, rates and down payment change from lender to lender'],
['Conventional (Fannie Mae)', 'Only if you also live here legally. Fannie Mae accepts an ITIN, and the lender still has to check your status'],
['FHA', 'No. FHA needs a Social Security number, and since May 25, 2025 it is only for citizens, green card holders and a few others'],
['Cash', 'Yes. The seller needs proof of funds, and escrow will ask for ID']])}
<p>You can read the {a(HUD, 'FHA rule')} and the Fannie Mae pages on {a(F1, 'tax ID numbers')} and {a(F2, 'legal residency')} yourself. If someone offers you an FHA loan with only an ITIN, slow down and ask questions.</p>
<h2>How much money do you need down?</h2>
<p>Plan on 10% to 25%. One credit union in Northern California lists {a(RCU, 'a 20% minimum')} on its website, and it also asks for a green card, a work permit or a work visa. Others ask for less down or different papers. Here's what that looks like at today's prices:</p>
{T([['City', 'Median price', '10% down', '15% down', '20% down']] + [[f'<a href="/neighborhoods/{s}">{n}</a>', th(C[s]['median_sale_price']), th(C[s]['median_sale_price'] * .1), th(C[s]['median_sale_price'] * .15), th(C[s]['median_sale_price'] * .2)] for n, s in cty]).replace('<table>', '<table class="w6">')}
<p>Then add closing costs, about 2% to 3% of the price, and some savings left over. Many lenders want to see a few months of payments still in the bank after you close. Prices are medians from Redfin for the three months ending October 2026.</p>
<h2>Will the rate be higher?</h2>
<p>Yes, usually. The lender keeps these loans or sells them to a smaller group of buyers, so they charge more. Get a written quote from at least two lenders, on the same day, for the same price and down payment. Ask three things: the rate, the total fees, and whether you pay a penalty if you pay it off early.</p>
<h2>What papers will the lender ask for?</h2>
<ul><li><strong>Two years of tax returns</strong> filed with your ITIN.</li><li><strong>Twelve months of bank statements.</strong> Keep your down payment in the account, not at home.</li><li><strong>Proof you paid rent on time.</strong> Canceled checks or bank transfers are best.</li><li><strong>A valid ID,</strong> like a passport or consular ID.</li><li><strong>If you own a business,</strong> your license and profit and loss statements.</li></ul>
<p>No credit score? Some lenders will look at rent, phone and utility bills instead. Start saving those now.</p>
<h2>What changed in 2026?</h2>
<p>In the summer, federal regulators told lenders to think about whether a borrower is allowed to work in the United States when they decide if the loan can be repaid. {a(OCC, 'The guidance')} did not ban ITIN loans. But a lender that said yes last year may ask for more now, or may have stopped. Call and check before you count on one.</p>
<h2>How do you get a seller to say yes?</h2>
<p>Some listing agents hear "ITIN loan" and get nervous. My job is to fix that before they open the offer. I call the agent, explain the loan, and have the lender call too. A strong pre-approval helps, and so does a bigger deposit. Give yourself enough time in the contract, because these loans often take longer to approve.</p>
<h2>Should you talk to a lawyer first?</h2>
<p>If you have any question about your immigration status, yes. Talk to an immigration attorney before you fill out a loan application. I sell homes. I can't give you legal or tax advice, and neither can a lender.</p>
<h2>Where should you start?</h2>
<ol><li>Get your last two tax returns and a year of bank statements in one folder.</li><li>Add up what you have for the down payment and closing costs.</li><li>Call a lender that does ITIN loans often. I can introduce you to one.</li><li>Look at homes after you have a number, not before. My guide to <a href="/insights/buyer-deep-dive-pre-approval-vs-pre-qual">what a real pre-approval is</a> shows what to ask for.</li></ol>
"""
s = dict(slug='itin-home-loan-los-angeles-orange-county', published='2026-12-15', title='Buying a Home With an ITIN in Los Angeles: 2026 Guide', h1='Buying a home <i>with an ITIN.</i>',
 description='Yes, you can buy a home in California with an ITIN. See which loans work, how much down at local prices, what papers you need, and what changed in 2026.', category='Buyer Education', keyword='home with an itin',
 lede='Which loans work, how much cash you need at local prices, and what changed this year.',
 tldr=['You can own a home without a Social Security number. The loan is the hard part.', 'FHA is out. Credit unions and private lenders are the usual path.', 'Plan on 10% to 25% down, plus 2% to 3% for closing costs.'],
 body_html=body, faq=[
  dict(q='Can I buy a house in California with an ITIN?', a='Yes. You can own property without a Social Security number. For the loan, look at credit unions and private lenders that make ITIN loans, or pay cash.'),
  dict(q='Can I get an FHA loan with an ITIN?', a='No. FHA needs a Social Security number. Since May 25, 2025 it is also closed to people who are not citizens, green card holders or part of a few small groups.'),
  dict(q='How much down payment do I need for an ITIN loan?', a=f"Plan on 10% to 25%. On a {th(C['downey']['median_sale_price'])} home, the median in Downey, 15% is about {th(C['downey']['median_sale_price'] * .15)}."),
  dict(q='Do I need a credit score for an ITIN loan?', a='Not always. Some lenders use rent, phone and utility bills to see how you pay. The less credit history you have, the more they may want down.'),
  dict(q='Are ITIN loans still available in 2026?', a='Yes, from some lenders. Federal regulators told lenders this summer to look at work authorization when they decide if a loan can be repaid, so some have added rules or stopped. Check with the lender before you shop for a home.')],
 cta=dict(h='Not sure who to call?', p='Tell me where you want to live and what you have saved. I will introduce you to a lender who makes these loans.', href='/zoom', label='Book a 15-minute call'),
 sources=[dict(label='HUD: Mortgagee Letter 2025-09, FHA residency rules', url=HUD), dict(label='Fannie Mae Selling Guide B2-2-01: tax identification numbers', url=F1), dict(label='Fannie Mae Selling Guide B2-2-02: non U.S. citizen borrowers', url=F2), dict(label='OCC: 2026 guidance for lenders', url=OCC), dict(label='Redwood Credit Union: ITIN mortgages', url=RCU)])
json.dump(s, open(R + f"/drafts/{s['slug']}.json", 'w'), ensure_ascii=False, indent=1)
