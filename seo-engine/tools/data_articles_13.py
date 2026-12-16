#!/usr/bin/env python3
"""Can I build an ADU in Downey? (2026-12-15). Read at the source that day: Downey Municipal Code 9414 (Ord. 25-1523, changed by Ord. 26-1544 on June 9 2026, ecode360.com/44401643),
the city's ADU page and pre-approved plans page, the state HCD ADU Handbook (March 2026), LA County Assessor "New Construction", CalHFA ADU grant page.
Check again when the city changes 9414 or the state updates the handbook (usually every January)."""
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def T(rows): return '<table>\n' + '\n'.join('<tr>' + ''.join(f'<{"th" if n == 0 else "td"}>{c}</{"th" if n == 0 else "td"}>' for c in x) + '</tr>' for n, x in enumerate(rows)) + '\n</table>'
CODE = 'https://ecode360.com/44401643'; HB = 'https://www.hcd.ca.gov/sites/default/files/docs/policy-and-research/adu-handbook-update.pdf'; CITY = 'https://www.downeyca.org/our-city/departments/adu-information'; PRE = 'https://www.downeyca.org/our-city/departments/community-development/building-safety-division/preapproved-adu-plans'; ASR = 'https://assessor.lacounty.gov/real-estate-toolkit/new-construction'; CAL = 'https://www.calhfa.ca.gov/adu/'
a = lambda u, t: f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
body = f"""
<p>Yes. If you own a house in <a href="/neighborhoods/downey">Downey</a>, the city allows up to two ADUs on the lot, plus one junior ADU inside the house. One ADU can be new construction. The other has to come from space you already have, like a garage.</p>
<p>An ADU is a second home on your lot, with its own kitchen and bathroom. People call it a back house, a granny flat, or a casita. These rules come from {a(CODE, 'section 9414 of the Downey code')}, which the city last changed in June 2026.</p>
<h2>How big can an ADU be in Downey?</h2>
{T([['Type', 'Biggest size'], ['New ADU, studio or one bedroom', '850 square feet'], ['New ADU, two bedrooms or more', '1,000 square feet'], ['Attached to the house', '800 square feet or half the size of the house, whichever is more, up to 1,000'], ['Garage or other space turned into an ADU', 'No limit on size. You can add up to 150 square feet for the way in and out'], ['Junior ADU, inside the house', '500 square feet']])}
<p>The number to remember is 800. At 800 square feet or less, the city can't turn you down over how much of the lot is covered, open space, or design. State law sets that floor for every city.</p>
<h2>How close to the property line can it be?</h2>
<p>Four feet from the side and back lines for a new one. It can't go in the front setback, unless you show the city that 800 square feet won't fit anywhere else.</p>
<p>A detached ADU can be up to 16 feet tall. That goes to 18 feet within half a mile walk of a major transit stop or a busy bus corridor, plus 2 feet more to match your roof. One that's attached to the house can go up to 25 feet, if the zone allows it.</p>
<h2>Do I need to add parking?</h2>
<p>One open space per ADU, and your driveway can count. You don't need any if one of these is true:</p>
<ul>
<li>The ADU is within half a mile walk of public transit.</li>
<li>It's made from part of the house, the garage, or another building you already have.</li>
</ul>
<p>The code lists a few more. And if you turn the garage into an ADU, state law says the city can't make you replace those parking spots.</p>
<h2>How long does the city take to approve it?</h2>
<p>The city has 60 days from the day your application is complete. If it doesn't answer by then, the code says the application counts as approved, with a few exceptions. There's no public hearing and your neighbors don't get a vote.</p>
<p>The part people miss is the word complete. Missing drawings stop the clock. Plans go in online, and as of July 28, 2026, {a(PRE, 'Downey had no ready-made ADU plans')} for owners to use. So plan on hiring someone to draw yours.</p>
<h2>What fees will I pay?</h2>
<p>If the ADU is 750 square feet or smaller, the city can't charge impact fees, which are the fees for things like parks and roads. Above that, the fee is based on the ADU's size next to your house. You still pay for the plan check and permits.</p>
<p>A new detached ADU also needs its own utility hookup in most cases. Ask for that price early. It surprises people. A garage conversion usually doesn't need one.</p>
<h2>Will my property taxes go up?</h2>
<p>Yes, but only for the new part. {a(ASR, 'The LA County Assessor')} counts an ADU as new construction. Your house keeps the tax value it has, and the value of the ADU gets added on top. At about 1.2% a year, every $100,000 of added value is about $1,200 in tax. I explain the rest in <a href="/insights/property-tax-when-you-buy-sell-or-inherit-los-angeles-county">property tax when a home changes hands</a>.</p>
<h2>Can I rent it out? Can I sell it?</h2>
<p>You can rent it, for 30 days or longer. Nightly rentals aren't allowed. You don't have to live on the property to rent an ADU. A junior ADU is different. If it shares a bathroom with the house, you have to live in one of the two.</p>
<p>You can't sell the ADU by itself. It goes with the house, outside of a narrow case in state law for some nonprofits.</p>
<h2>What if there's already a back house with no permit?</h2>
<p>You may be able to make it legal. If it was built before January 1, 2020, the city can't refuse just because it doesn't meet today's ADU rules. It can still say no if the unit isn't safe. Start with the city's planning counter before you put money into it.</p>
<p>This matters a lot when you sell. A unit with no permit can't be counted the same way as one with a permit, and buyers will ask. If you're thinking about selling, <a href="/valuation">send me the address first</a>. I'll pull what I can on the permits and we'll look at whether fixing it is worth it. Here's <a href="/insights/cost-to-sell-a-house-in-downey">what selling costs in Downey</a>.</p>
<h2>What could it rent for?</h2>
<p>The typical rent in Downey is about $2,275 a month, counting apartments, condos, and houses together. A small one bedroom will likely be under that. Look at what one bedrooms near you are asking today, then compare it with <a href="/calculator">the loan payment</a> on the build. I put <a href="/insights/rent-vs-buy-by-city-los-angeles-orange-county">rents for 115 cities</a> in one table.</p>
<h2>Is there a grant to help pay for it?</h2>
<p>Not right now. California had one for up to $40,000, and {a(CAL, 'the state says')} the money ran out in December 2023. The same page says that anyone who offers to get you that grant is running a scam.</p>
<h2>What if I'm buying a house for the ADU?</h2>
<p>Ask three things before you write the offer. Is the ADU permitted, and can I see the final sign off? Is it on its own meters? And if there's no ADU yet, is there room for 800 square feet after four feet on each side? Pools, trees, and power lines get in the way more than people expect. The {a(CITY, 'city ADU page')} has a fact sheet for single-family lots that helps.</p>
<p>Other cities have their own version of these rules. The state sets the floor, so 800 square feet, four feet, and 60 days should hold wherever you look. If you're still choosing, here's <a href="/insights/best-neighborhoods-in-downey">where I'd look in Downey by budget</a>.</p>
"""
json.dump(dict(slug='adu-rules-downey-ca', published='2026-12-15', title='Can I Build an ADU in Downey? 2026 Rules and Sizes', h1='Can I build an ADU <i>in Downey?</i>',
 description='Downey allows up to two ADUs and one junior ADU on a lot with a house. Sizes, setbacks, parking, fees, taxes and the 60 day rule, from the city code.', category='Owning', keyword='adu in downey',
 lede='How big, how close to the fence, how long it takes, and what it does to your taxes.', city='downey',
 tldr=['Yes. Up to two ADUs and one junior ADU on a lot with a house.', 'A new one can be 850 square feet with one bedroom, or 1,000 with two. It sits four feet from the side and back lines.', 'The city has 60 days to answer once your application is complete.'],
 body_html=body, faq=[
  dict(q='How many ADUs can I have in Downey?', a='Two on a lot with a house: one new, and one made from space you already have. You can also have one junior ADU inside the house, up to 500 square feet.'),
  dict(q='Can I turn my garage into an ADU in Downey?', a='Yes. A permitted garage can become an ADU with no limit on size, and you do not have to replace the parking. You can add up to 150 square feet for the way in and out.'),
  dict(q='How far does an ADU have to be from the property line in Downey?', a='Four feet from the side and back lines for a new ADU. It cannot sit in the front setback unless 800 square feet will not fit anywhere else.'),
  dict(q='Do I have to live there to rent out an ADU in Downey?', a='Not for a regular ADU. For a junior ADU, only if it shares a bathroom with the main house. Rentals have to be 30 days or longer.')],
 cta=dict(h='Have a back house, or room for one?', p='Send me the address. I will tell you what similar homes with an ADU sold for, and what buyers will ask about the permits.', href='/valuation', label='Ask about my house'),
 sources=[dict(label='Downey Municipal Code, section 9414 (changed June 9, 2026)', url=CODE), dict(label='City of Downey: ADU information', url=CITY), dict(label='City of Downey: pre-approved ADU plans', url=PRE), dict(label='California HCD: ADU Handbook, March 2026', url=HB), dict(label='LA County Assessor: new construction', url=ASR), dict(label='CalHFA: ADU grant program', url=CAL)]),
 open(R + '/drafts/adu-rules-downey-ca.json', 'w'), ensure_ascii=False, indent=1)
