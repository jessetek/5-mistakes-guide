"""Loop 122 (2026-12-15): add the city of Los Angeles loans (LIPA and MIPA) to the down payment page.
Read on the city housing department's own two pages that day. The round dates go stale: recheck after April 7, 2027."""
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); F = f'{R}/drafts/down-payment-assistance-california.json'
d = json.load(open(F)); b = d['body_html']
def put(a, new, after=False):
    global b
    assert b.count(a) == 1, (b.count(a), a[:60]); b = b.replace(a, a + new if after else new + a)
if 'LIPA' not in b:
    put('<tr><td>Santa Ana, My First Home</td>', '<tr><td>City of Los Angeles, LIPA</td><td>Inside LA city limits</td><td>Up to $161,000 at 0%</td><td>Opens on set days. Next ones: January 20, March 3 and April 7, 2027</td></tr>\n<tr><td>City of Los Angeles, MIPA</td><td>Inside LA city limits</td><td>Up to $115,000 at 0%</td><td>Closed for 2026 after December 16. No 2027 date posted yet</td></tr>\n')
    put('<tr><td>HOP150, household of 4</td><td>$162,150</td><td>$850,000</td></tr>', '\n<tr><td>City of LA LIPA, household of 2</td><td>$106,600</td><td>$956,465</td></tr>\n<tr><td>City of LA LIPA, household of 4</td><td>$133,250</td><td>$956,465</td></tr>\n<tr><td>City of LA MIPA, household of 2</td><td>$106,601 to $146,600</td><td>$956,465</td></tr>\n<tr><td>City of LA MIPA, household of 4</td><td>$133,251 to $183,250</td><td>$956,465</td></tr>', True)
    put('<h2>What about FHA and VA loans?</h2>', '''<h2>How do the city of Los Angeles loans work?</h2>
<p>These are the biggest loans on this page, and the hardest to get. LIPA is for lower incomes and goes up to $161,000. MIPA is for middle incomes and goes up to $115,000. Both are 0% with no monthly payment. You pay it back when you sell, when you pay off the first loan, or after 30 years, plus a share of what the home gained.</p>
<p>The catch is the calendar. The city only takes requests on certain days, and each day has a few spots. The next three LIPA days have 13 spots each. So you want your lender, your class and your paperwork ready weeks before, not that morning.</p>
<ul>
<li>The home has to be inside the city of Los Angeles. Downey, Whittier and Long Beach don't count.</li>
<li>You need a 660 credit score and 1% of the price from your own money.</li>
<li>You take an 8-hour class from a provider on the city's list.</li>
<li>You go through a lender on the city's list. You can't apply by yourself.</li>
<li>A home with a tenant in it doesn't work, unless the tenant is you.</li>
</ul>
<p>Read the city's own page before you make a plan. They can change the dates, and there are rules on who can apply that I didn't list here.</p>
''')
    d['body_html'] = b
    d['title'] = 'First-Time Buyer and Down Payment Programs: LA and OC'
    d['description'] = 'Every first-time home buyer program I could confirm in LA and Orange County in December 2026: which are open, income limits, and help up to $161,000.'
    d['tldr'][2] = 'The city of Los Angeles lends up to $161,000, but only on set days with a few spots. LA County lends up to $100,000 in certain cities, and La Mirada is one of them. Santa Ana, Garden Grove and Anaheim have city loans too.'
    d['faq'][0:1] = [dict(q='What first-time home buyer programs are there in Los Angeles County?', a='The main ones are CalHFA MyHome, which works in every city and lends up to 3.5% of the price, the LA County loan of up to $100,000 in certain cities, and the city of Los Angeles loans of up to $161,000. GSFA Platinum works statewide too, and you don’t have to be a first-time buyer.'),
        dict(d['faq'][0], a=d['faq'][0]['a'].replace('Both depend on', 'The city of Los Angeles lends up to $161,000 on set days. All of them depend on')),
        dict(q='How much does the city of Los Angeles give first-time buyers?', a='Up to $161,000 with LIPA or up to $115,000 with MIPA, at 0% with no monthly payment. It is a loan, and the city gets a share of what the home gained. The home has to be inside city limits and cost $956,465 or less.')]
    d['sources'][1:1] = [dict(label='City of Los Angeles Housing Department: LIPA loan, limits and 2027 dates', url='https://housing.lacity.gov/housing/helping-low-income-first-time-homebuyers'), dict(label='City of Los Angeles Housing Department: MIPA loan', url='https://housing.lacity.gov/housing/help-moderate-income-first-home-buyers')]
    json.dump(d, open(F, 'w'), ensure_ascii=False, indent=1)
print(d['faq'][1]['a'])
