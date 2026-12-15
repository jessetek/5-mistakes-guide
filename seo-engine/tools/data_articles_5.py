#!/usr/bin/env python3
"""Selling a house with tenants (2026-12-15). Read on the primary pages that day: Civil Code 1946.1(b)(c)(d), 1946.2(a)(b)(d)(e)(i), 1954(a)(b)(d),
1950.5 (deposit passes to the buyer), and LA County DCBA's rent program page. 1946.2 ends January 1, 2030. No legal advice, no word about who rents."""
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def T(rows): return '<table>\n' + '\n'.join('<tr>' + ''.join(f'<{"th" if n == 0 else "td"}>{c}</{"th" if n == 0 else "td"}>' for c in r) + '</tr>' for n, r in enumerate(rows)) + '\n</table>'
body = f'''
<p>Yes, you can sell a house in California while someone is renting it. The lease doesn't end when the house sells. The buyer becomes the new landlord and takes over the same lease, the same rent and the same deposit. What you usually can't do is tell a renter of a year or more to leave just because you want to sell.</p>
<p>So the first question isn't about price. It's whether your house falls under the state's "just cause" rule. That one answer decides who your buyer can be.</p>
<h2>Can I ask my tenant to leave so I can sell?</h2>
<p>If the state rule covers your house, selling is not one of the reasons on the list. The rule starts once a tenant has lived there for 12 months. A house can be exempt. For a single family home you rent out, the most common way needs both of these:</p>
<ul><li>The owner is a person, not a corporation, a real estate investment trust, or an LLC with a corporation inside it.</li><li>The tenant got the exemption notice in writing. The law gives the exact words, and for leases made or renewed since July 1, 2020 they have to be in the rental agreement.</li></ul>
<p>There are other ways. A home whose certificate of occupancy is less than 15 years old is exempt. So is a house you live in yourself while you rent out one or two rooms, or an ADU.</p>
<p>Pull out your lease and look for that paragraph before you do anything else. A missing notice is an easy thing to overlook, and it can change your whole plan.</p>
{T([['Your situation', 'Notice you give'],
['Month to month, tenant there less than a year', '30 days'],
['Month to month, a year or more, house is exempt', '60 days'],
['Exempt house, in escrow with a buyer who will live there for a year', '30 days, if you meet every condition in the law'],
['A year or more, house is not exempt', 'You need a reason on the state list. Selling is not one.'],
['Lease with an end date', 'The buyer honors it until its end date. After that, the tenant may still have the right to stay if the house is not exempt']])}
<p>When a landlord does have an allowed reason that isn't the tenant's fault, like moving in themselves, state law says they owe the tenant one month of rent or the last month free.</p>
<h2>Does my city have stricter rules?</h2>
<p>It might, and the stricter rule can win. The City of Los Angeles has its own just cause law. So does LA County for areas that aren't part of any city, and the county says most rentals there are covered, including single family homes. That matters around here, because places like <a href="/neighborhoods/south-whittier">South Whittier</a> and <a href="/neighborhoods/hacienda-heights">Hacienda Heights</a> are county areas, even when the mailing address names a city.</p>
<p>Call your city's housing office, or the county's Department of Consumer and Business Affairs, and give them the exact address. Then talk to a landlord attorney before you send any notice. I'm a realtor, not a lawyer, and a wrong notice can set you back months.</p>
<h2>What are my options for selling?</h2>
{T([['Way to sell', 'Good', 'Hard part'],
['Sell with the tenant staying', 'Rent keeps coming in until closing', 'Mostly investors, so fewer buyers'],
['Pay the tenant to move, if they agree', 'You can sell empty, to anyone', 'It costs money, and they can say no'],
['Wait for the lease to end', 'Works best if the house is exempt', 'If it is not, a tenant of a year or more can usually stay after the lease ends'],
['Sell to the tenant', 'They already know the house', 'They need to qualify for a loan']])}
<p>Paying a tenant to move is often called cash for keys. It has to be their choice, and it has to be in writing: the amount, the move date and what shape the house should be in. The City of Los Angeles has extra rules for these deals, and the county areas can too, so check the address first.</p>
<h2>How do showings work with a tenant?</h2>
<p>You can show the house, with notice. The law treats 24 hours in writing as fair, and the note needs the date, about what time, and why. If you first tell the tenant in writing that the house is for sale and that you may call about showings, then for the next 120 days you can give that 24 hour notice by phone or in person. Leave a note inside each time you visit. If you mail a notice, allow six days. Visits should be during normal business hours unless the tenant says another time is fine.</p>
<p>The law is the floor. What helps more is making it easy on them. Group the showings into one or two windows a week, ask which times are bad, and think about a small rent credit while the house is on the market. A tenant who feels respected is far more likely to leave the place neat for a showing.</p>
<h2>What will a buyer ask for?</h2>
<ul><li>The lease and every change to it</li><li>Rent paid so far, month by month</li><li>How much deposit you're holding</li><li>A signed page from the tenant that agrees with all of it, called an estoppel certificate</li><li>Any notices you've sent</li></ul>
<p>The deposit goes to the buyer at closing or back to the tenant, with a note in writing either way. Get these papers together before you list. If the buyer plans to live there, their loan will usually have a move in deadline, so the tenant's timeline has to be settled before you pick a closing date.</p>
<h2>Where do I start?</h2>
<p>Find the lease, look for the exemption notice, and write down the date the tenant moved in. With those three things I can tell you which kind of buyer to aim for. Then check <a href="/valuation">what the home is worth today</a>, see <a href="/insights/cost-to-sell-a-house-in-downey">what it costs to sell</a>, run your number in the <a href="/seller-net">seller net sheet</a>, and look at <a href="/insights/selling-a-house-in-downey-timeline">how long a sale takes</a>. If you never lived in the house, or moved out years ago, ask a tax pro about the gain before you list.</p>'''
d = dict(slug='selling-a-house-with-tenants-california', title='Selling a House With Tenants in California: 2026 Rules', h1='Can you sell a house <i>with tenants</i> in it?',
 description='Yes, and the lease stays with the house. When you can ask a tenant to leave, how much notice to give, how showings work, and what a buyer will want to see.',
 category='Selling', keyword='selling a house with tenants california', lede='Yes. The lease goes with the house, and the buyer becomes the new landlord. Here is how to do it without a fight.',
 tldr=['You can sell with a tenant inside. The buyer takes over the lease, the rent and the deposit.', 'After 12 months, unless the house is exempt, a tenant can only be asked to leave for a reason on the state list. Selling is not on it.', 'Many single family homes owned by a person are exempt, if the tenant got the exemption notice in writing. Newer homes can be exempt too.', 'Showings need notice. The law treats 24 hours in writing as fair.', 'LA City and the county areas have their own stricter rules, so check the exact address first.'],
 body_html=body, faq=[
 dict(q='Does a lease end when a house is sold in California?', a='No. The buyer takes over the lease as it is, with the same rent and the same end date. A month to month tenancy carries over too.'),
 dict(q='Can a tenant refuse showings?', a='Not if you gave proper notice. The law treats 24 hours in writing as fair, during normal business hours. You can\'t use showings to bother a tenant, so group them together.'),
 dict(q='How much notice do I give a tenant if I sell the house?', a='If the house is exempt from the state just cause rule, 60 days for a tenant of a year or more and 30 days for less than a year. There is also a 30 day rule when you are in escrow with a buyer who will live there. If the house is not exempt, selling is not a reason to end the tenancy.'),
 dict(q='What is cash for keys?', a='It is when an owner pays a tenant to move out by a date they both agree on. The tenant has to want it, and it should be in writing. Some cities, like Los Angeles, have extra rules.'),
 dict(q='Is a house worth less with a tenant in it?', a='It can be. Fewer people can buy it, since anyone who wants to move in right away has to wait. A good tenant paying close to market rent can be a plus for an investor. I would look at both prices before you decide.')],
 cta=dict(h='Thinking of selling a rental?', p='Send me the address and the date your tenant moved in. I will tell you what it could sell for with the tenant and without.', href='/zoom', label='Book my 15-min call'),
 sources=[dict(label='California Civil Code 1946.2: just cause and the exemption notice', url='https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=CIV&sectionNum=1946.2'), dict(label='California Civil Code 1946.1: 30 and 60 day notices', url='https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=CIV&sectionNum=1946.1'), dict(label='California Civil Code 1954: showings and notice', url='https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=CIV&sectionNum=1954'), dict(label='LA County: tenant protections in county areas', url='https://dcba.lacounty.gov/rentstabilizationprogram/'), dict(label='City of Los Angeles: just cause ordinance', url='https://housing.lacity.gov/residents/just-cause-for-eviction-ordinance-jco')])
json.dump(d, open(f'{R}/drafts/{d["slug"]}.json', 'w'), ensure_ascii=False, indent=1); print(d['slug'], len(d['title']), len(d['description']))
