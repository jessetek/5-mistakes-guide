#!/usr/bin/env python3
"""Home insurance and the FAIR Plan (2026-12-15). Policy counts are the FAIR Plan's own file by ZIP: seo-engine/data/fair-plan-zips.json.
ZIP codes don't follow city lines, so the table says "ZIP codes". To refresh: replace the json, change the dates, run, build, wire, qc."""
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); Z = json.load(open(R + '/data/fair-plan-zips.json'))['zips']
def T(rows): return '<table>\n' + '\n'.join('<tr>' + ''.join(f'<{"th" if n == 0 else "td"}>{c}</{"th" if n == 0 else "td"}>' for c in r) + '</tr>' for n, r in enumerate(rows)) + '\n</table>'
CT = [('Downey','downey','90240 90241 90242'),('Whittier','whittier','90601 90602 90603 90604 90605 90606'),('Pico Rivera','pico-rivera','90660'),('Montebello','montebello','90640'),('Norwalk','norwalk','90650'),('Bellflower','bellflower','90706'),('Lakewood','lakewood','90712 90713 90715'),('La Mirada','la-mirada','90638'),('Cerritos','cerritos','90703'),('La Habra','la-habra','90631')]
S = {s: [sum(Z[z][i] for z in zs.split()) for i in range(5)] for _, s, zs in CT}
rows = [['ZIP codes in', '2022', '2024', '2026', 'Last year']]
for n, s, zs in sorted(CT, key=lambda c: -S[c[1]][0]):
    a = S[s]; g = round((a[0] / a[1] - 1) * 100)
    rows.append([f'<a href="/neighborhoods/{s}">{n}</a>', f'{a[4]:,}', f'{a[2]:,}', f'{a[0]:,}', 'Same' if g == 0 else f'{"Up" if g > 0 else "Down"} {abs(g)}%'])
for r in rows: print(r)
D = S['downey']; W = S['whittier']; dg = round((D[0] / D[4] - 1) * 100); wg = round((W[0] / W[1] - 1) * 100)
body = f'''
<p>Get a home insurance quote in the first few days after your offer is accepted, before you give up your right to cancel. Your lender won't fund the loan without insurance, and in California the price can change the payment enough to matter. If regular companies say no, the California FAIR Plan is the backup, but it only covers fire, smoke and a few other things.</p>
<p>Here's the good news for our area. Most homes around Downey and the cities next to it are still insured by regular companies. The backup plan has grown here, and it's slowing down.</p>
<h2>What is the California FAIR Plan?</h2>
<p>It is the insurer of last resort. It was set up by state law so owners can get basic fire insurance when regular companies won't cover them. Insurance companies run it, not taxpayers, and it isn't meant to be forever. The FAIR Plan itself calls it a temporary solution.</p>
{T([['What can go wrong', 'FAIR Plan covers it?'],
['Fire and lightning', 'Yes'], ['Smoke', 'Yes'], ['Explosion inside the home', 'Yes'], ['Vandalism', 'Only if you pay extra'], ['Water damage, like a burst pipe', 'No'], ['Theft', 'No'], ['Someone gets hurt and sues you', 'No'], ['Earthquake or flood', 'No, those are separate policies']])}
<p>To fill the gaps, people buy a second policy called Difference in Conditions. It covers things like water damage, theft and lawsuits. A different company sells it, so you end up with two bills. Always price both together.</p>
<h2>How many homes near Downey use the FAIR Plan?</h2>
<p>In Downey's three ZIP codes, FAIR Plan home policies went from {D[4]} in 2022 to {D[0]} in 2026. That's up {dg}%, but almost all of it happened by last year. Whittier's ZIP codes are still climbing, up {wg}% in the last year.</p>
{T(rows)}
<p>These are counts as of September 30 each year, for home policies only. I counted 90240 to 90242 for Downey, 90601 to 90606 for Whittier, 90712, 90713 and 90715 for Lakewood, and the main ZIP code for the rest. ZIP codes don't follow city lines exactly, so a few of these homes sit next door. Homes near hills and brush are harder to insure, which is likely part of why Whittier and La Habra stand out.</p>
<h2>Are insurance companies coming back to California?</h2>
<p>Slowly. In September 2026 the state said State Farm and Allstate had both filed plans to write new home policies again, after closing to new customers in 2023 and 2022. Filed is not the same as open, so ask an agent what is true the week you're buying. More companies asking for your business should help over time, but I wouldn't plan your budget around it.</p>
<p>The backup is also getting more expensive. FAIR Plan home rates went up by about 29% on average for policies that start or renew on or after October 15, 2026. Each home is different, from about 20% less to 50% more.</p>
<h2>When should you get a quote?</h2>
<ol><li><strong>Before you write the offer.</strong> Send the address to an insurance broker and ask for a rough number. It takes one email.</li><li><strong>Days 1 to 3 of escrow.</strong> Ask for real quotes from at least two brokers. A broker can check many companies at once.</li><li><strong>Before you remove contingencies.</strong> Have a written quote in hand. Once you give up your right to cancel, a bad surprise is your problem.</li><li><strong>A week or two before closing.</strong> Pick the policy and send it to your lender.</li></ol>
<h2>What makes a home here harder to insure?</h2>
<p>In our cities it's often the house itself, not only the fire map. Insurance companies ask about the same things on older homes, over and over.</p>
<ul><li><strong>The roof.</strong> How old it is and what it's made of. Ask the seller for the permit or the receipt.</li><li><strong>The electrical panel and wiring.</strong> Some old panel brands and old wiring get turned down until they're replaced.</li><li><strong>The plumbing.</strong> Old galvanized pipe worries them because of leaks.</li><li><strong>Past claims.</strong> Ask the seller for a report of claims on the house.</li><li><strong>Brush or hills nearby.</strong> Ask the broker for the home's wildfire score.</li></ul>
<p>If one of those comes up, you can ask the seller to fix it or give you a credit. That's much easier during the inspection period than after it.</p>
<h2>What if you can only get the FAIR Plan?</h2>
<p>Don't walk away yet. Get the price of the FAIR Plan and the second policy together, then put the total into your monthly payment. If the home still works at that number, it works. Then shop again every year, because the goal is to move back to a regular company. Ask about discounts for making the home safer from wildfire too.</p>
<p>Run your number in the <a href="/calculator">mortgage calculator</a>, see <a href="/insights/cost-of-owning-a-home-in-downey">what it costs to own a home in Downey</a>, and check <a href="/insights/la-county-closing-costs-2026">what you'll pay at closing</a>. I'm a realtor, not an insurance agent, so let a licensed broker have the last word on coverage.</p>'''
d = dict(slug='california-fair-plan-home-insurance-buyers', title='Home Insurance and the FAIR Plan: What LA Buyers Should Know', h1='Can you get <i>home insurance</i> in LA?',
 description=f'What the California FAIR Plan covers, how many homes near Downey use it, and when to get your insurance quote so it does not wreck your escrow.',
 category='Buying', keyword='california fair plan home insurance buyers', lede='Most homes around here can still get regular insurance. Find out about yours before you give up your right to cancel.',
 tldr=['Get a written insurance quote before you remove contingencies. No insurance means no loan.', 'The FAIR Plan covers fire, lightning, smoke and explosions inside the home. It does not cover theft, water damage or lawsuits.', f'In Downey\'s ZIP codes, FAIR Plan home policies went from {D[4]} in 2022 to {D[0]} in 2026, and barely moved in the last year.', 'FAIR Plan home rates rose about 29% on average starting October 15, 2026.', 'State Farm and Allstate have filed plans to write new home policies again. Ask a broker what is open today.'],
 body_html=body, faq=[
 dict(q='Is the California FAIR Plan bad?', a='No. It is real coverage for fire, and it lets people close on homes they could not insure any other way. It just leaves a lot out, so most owners need a second policy for water damage, theft and lawsuits.'),
 dict(q='Can I get a mortgage with the FAIR Plan?', a='Often yes, but each lender has its own rules about what the policy must cover. Send your lender the FAIR Plan quote early and ask in writing if it works for your loan.'),
 dict(q='How much does home insurance cost in LA County?', a='It depends on the house: its age, roof, size, past claims and wildfire score. Two homes on the same street can get very different prices, so use a quote for the exact address, not an average.'),
 dict(q='Do I need insurance before closing?', a='Yes, if you have a loan. The lender needs proof of a policy before it sends the money. Pick yours a week or two before closing so nothing is late.'),
 dict(q='How do I get a FAIR Plan policy?', a='Through a licensed insurance broker who is registered with the FAIR Plan. There is no extra charge for using one. Ask the broker to check regular companies first.')],
 cta=dict(h='Found a home you like?', p='Send me the address. I will tell you what insurance companies are likely to ask about, and who to call for a quote.', href='/zoom', label='Book my 15-min call'),
 sources=[dict(label='California FAIR Plan: policies by ZIP code, September 2026', url='https://www.cfpnet.com/key-statistics-data/'), dict(label='California FAIR Plan: what a home policy covers', url='https://www.cfpnet.com/policies/dwelling/'), dict(label='California FAIR Plan: Difference in Conditions', url='https://www.cfpnet.com/difference-in-conditions-dic/'), dict(label='California Department of Insurance: State Farm and Allstate filings, September 18, 2026', url='https://www.insurance.ca.gov/0400-news/0102-alerts/2026/Major-California-home-insurers-move-to-r.cfm'), dict(label='JVM Lending: FAIR Plan rate increase, October 2026', url='https://www.jvmlending.com/blog/california-fair-plan-rate-increase/')])
json.dump(d, open(f'{R}/drafts/{d["slug"]}.json', 'w'), ensure_ascii=False, indent=1); print(d['slug'], len(d['title']), len(d['description']))
