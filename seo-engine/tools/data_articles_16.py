#!/usr/bin/env python3
"""What happens to the house in a divorce? (2026-12-15). Read that day: California Courts self-help (dividing property; served papers and the standard restraining orders), BOE change in ownership FAQ (R&T 63), IRS Pub 504 and 523, San Mateo County transfer tax exemptions.
Buyout math: typical Downey home from data/zillow-buy-years.json, a made-up $420,000 loan, 7.15% (Freddie Mac, Dec 17 2026). Refresh the rate when it moves by half a point."""
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = json.load(open(R + '/data/zillow-buy-years.json'))['cities']['Downey']
def T(rows): return '<table>\n' + '\n'.join('<tr>' + ''.join(f'<{"th" if n == 0 else "td"}>{c}</{"th" if n == 0 else "td"}>' for c in x) + '</tr>' for n, x in enumerate(rows)) + '\n</table>'
a = lambda u, t: f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
PR = 'https://selfhelp.courts.ca.gov/divorce/property-debts'; SV = 'https://selfhelp.courts.ca.gov/respond-divorce-papers'; BOE = 'https://www.boe.ca.gov/proptaxes/faqs/changeinownership.htm'; P504 = 'https://www.irs.gov/publications/p504'; P523 = 'https://www.irs.gov/publications/p523'; SM = 'https://smcacre.gov/county-clerk-recorder/documentary-transfer-tax'
pay = lambda l, r: l * (r / 1200) / (1 - (1 + r / 1200) ** -360)
V = round(D['now'], -3); L = 420000; eq = V - L; half = eq / 2; new = L + half; d = lambda n: f'${n:,.0f}'; cost = round(V * .057, -2); net = V - L - cost
body = f"""
<p>You have three choices. Sell it and split the money, have one of you buy the other out, or keep it together for a while. If you bought the house while you were married, with money you earned while you were married, California says it belongs to both of you equally. It doesn't matter whose name is on the deed.</p>
<p>I'm a real estate agent, not a lawyer. So this is the house part: what it's worth, what each choice costs, and what to do first.</p>
<h2>Who owns the house in a California divorce?</h2>
<p>The state calls it {a(PR, 'community property')}. What you earned or bought with your pay during the marriage is split in half. What you owned before, or got as a gift or an inheritance, is usually yours.</p>
<p>Houses get mixed. Maybe one of you made the down payment before the wedding, and then you both paid the mortgage for ten years. Part of that can be separate. The court's own page uses that exact example. If that's you, talk to a lawyer before you agree on a number.</p>
<h2>Can one of you sell the house without the other?</h2>
<p>No. Once a divorce is filed and the papers are served, {a(SV, 'neither one of you can sell')} or hide property without the other person agreeing in writing or a judge saying it's okay. You can still list it before the divorce is final. You both have to sign, and escrow can hold the money until you settle the split.</p>
<h2>How do you figure out a buyout?</h2>
<p>You need two numbers: what it would sell for today, and what you owe. Here's a typical <a href="/neighborhoods/downey">Downey</a> home, with a loan I made up:</p>
{T([['', 'Amount'], ['What it would sell for', d(V)], ['What’s left on the loan', d(L)], ['Equity', d(eq)], ['Half of the equity', d(half)], ['New loan to keep the house', d(new)]])}
<p>The person who stays needs a new loan that pays off the old one and pays the other person. That's where it gets hard. If the old loan was at 3%, the payment was about {d(round(pay(L, 3), -1))} a month before taxes and insurance. The new one, at 7.15% (the average the week of December 17, 2026), is about {d(round(pay(new, 7.15), -1))}. And now it has to work on one income.</p>
<p>So before you fight for the house, have a lender run your income alone. I've got a page on <a href="/insights/income-needed-to-buy-a-house-los-angeles-orange-county">the income it takes in each city</a> that gives you a quick idea.</p>
<h2>What would you each get if you sell?</h2>
<p>Take the same house. It sells for {d(V)}, you pay off {d(L)}, and it costs about 5.7% to sell, or {d(cost)}. That leaves {d(net)}, so about {d(net / 2)} each. You can put your own numbers in my <a href="/seller-net">net sheet</a>.</p>
<p>Look at that next to the buyout. A buyout number of {d(half)} skips the cost of selling. The person staying may ask to take some of that off, since they'll pay it one day. That's something the two of you, or your lawyers, work out.</p>
<h2>Who decides what the house is worth?</h2>
<p>Get an appraisal, and agree on the appraiser first. If you each bring your own, you'll have two numbers and a new argument. An agent's opinion is free and good enough to know where you stand. It shouldn't be the number you sign on.</p>
<h2>Will a divorce change your taxes on the house?</h2>
<ul>
<li><strong>Property tax:</strong> it doesn't go up. A transfer between spouses in a divorce {a(BOE, 'isn’t a change in ownership')}, so the one who stays keeps the old tax value.</li>
<li><strong>Transfer tax:</strong> {a(SM, 'no tax')} on the deed from one spouse to the other. The reason has to be written on it.</li>
<li><strong>Federal tax on the buyout:</strong> in general, {a(P504, 'neither one owes tax')} on a transfer because of the divorce.</li>
<li><strong>Tax when you sell:</strong> sell while you can still file together and you may keep up to $500,000 of profit tax free. After that it's $250,000 each. Here's <a href="/insights/capital-gains-tax-selling-a-house-los-angeles-orange-county">how that works, with numbers by city</a>.</li>
</ul>
<h2>What happens to the mortgage?</h2>
<p>This is the one that hurts people. The judge can give the house to your ex, but the bank still has your name on the loan. If they pay late, it's your credit too. Taking your name off the deed doesn't take it off the mortgage. A refinance does, or a lender agreeing to let you off. Ask for a date in the agreement, so it doesn't drag on for years.</p>
<h2>One thing to do this week</h2>
<p>Find out the two numbers. Call the bank for your payoff, and get a price on the house. You don't have to decide anything yet. But it's a calmer talk when you're both looking at the same page. If you want, I'll send the same report to both of you, and to both lawyers.</p>
"""
json.dump(dict(slug='selling-house-in-a-divorce-california', published='2026-12-15', title='Selling a House in a Divorce in California: Your 3 Choices', h1='What happens to the house <i>in a divorce?</i>',
 description='Sell and split it, buy the other person out, or wait. See the buyout math on a typical Downey home, the tax rules, and what happens to the mortgage.', category='Selling', keyword='selling a house in a divorce in california',
 lede='Three choices, and the math for each one.', city='downey',
 tldr=['You can sell and split, buy the other person out, or keep it together for a while.', f'On a typical Downey home with $420,000 owed, a buyout is about {d(half)}.', 'Property tax does not go up when one spouse keeps the house. The loan is the hard part.'],
 body_html=body, faq=[
  dict(q='Do I have to sell the house in a divorce in California?', a='No. One of you can keep it if you agree on a price and can get a loan to pay the other person. If you cannot agree, a judge can order it sold.'),
  dict(q='Can I sell the house before the divorce is final?', a='Yes, if you both agree in writing or a judge approves it. Escrow can hold the money until the split is settled.'),
  dict(q='Does property tax go up if my ex gives me their half?', a='No. In California a transfer between spouses because of a divorce does not change the tax value of the house.'),
  dict(q='Am I still responsible for the mortgage if my ex keeps the house?', a='Yes, until the loan is refinanced or the lender agrees to take your name off. A deed does not change who owes the bank.')],
 cta=dict(h='Want one honest number for both of you?', p='Send me the address. I will send the same report to both sides, with what it would sell for and what it would cost to sell.', href='/valuation', label='Get the number'),
 sources=[dict(label='California Courts: property and debts in a divorce', url=PR), dict(label='California Courts: rules once you are served', url=SV), dict(label='California Board of Equalization: change in ownership', url=BOE), dict(label='IRS Publication 504: divorced or separated', url=P504), dict(label='IRS Publication 523: selling your home', url=P523), dict(label='San Mateo County: transfer tax exemptions', url=SM), dict(label='Zillow Home Value Index by city', url='https://www.zillow.com/research/data/')]),
 open(R + '/drafts/selling-house-in-a-divorce-california.json', 'w'), ensure_ascii=False, indent=1)
print(V, eq, half, new, pay(L, 3), pay(new, 7.15), cost, net)
