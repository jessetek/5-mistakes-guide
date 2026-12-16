#!/usr/bin/env python3
"""Who pays the buyer's agent, and how to pick an agent in Downey (2026-12-15). Read that day: DRE regulations for AB 2992 (10 CCR 2906.1 to 2906.3), Civil Code 1670.50, California Attorney General agent page, DRE license lookup.
Buyer agent average: Clever Real Estate survey, Aug 2026 (2.51%), and FastExpert survey, Oct 2026 (2.59%). Agent surveys, not sales records: nobody publishes those."""
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = json.load(open(R + '/data/zillow-buy-years.json'))['cities']['Downey']
def T(rows): return '<table>\n' + '\n'.join('<tr>' + ''.join(f'<{"th" if n == 0 else "td"}>{c}</{"th" if n == 0 else "td"}>' for c in x) + '</tr>' for n, x in enumerate(rows)) + '\n</table>'
a = lambda u, t: f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
def out(slug, **k): json.dump(dict(slug=slug, published='2026-12-15', **k), open(f'{R}/drafts/{slug}.json', 'w'), ensure_ascii=False, indent=1)
REG = 'https://www.dre.ca.gov/files/pdf/relaw/2025/AB2992_Title_10_CalCodeofRegs29061_29063.pdf'; CIV = 'https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=CIV&sectionNum=1670.50'; CL = 'https://www.realestatewitch.com/average-real-estate-commission-in-california/'; FE = 'https://www.fastexpert.com/blog/real-estate-agent-commissions-by-state/'
AG = 'https://oag.ca.gov/consumers/general/real_estate_agencies_agents'; LIC = 'https://www2.dre.ca.gov/publicasp/pplinfo.asp'
d = lambda n: f'${n:,.0f}'; V = round(D['now'], -3)
body = f"""
<p>Who pays the buyer's agent in California depends on your deal, and you can ask for it. In most sales here the seller still pays the buyer's agent, or pays part of it. But nobody has to. You agree on your agent's fee in writing first, and then your offer asks the seller to cover it.</p>
<p>The rules changed in 2024 and again in 2025. A lot of what's online is old. This is how it works in California right now.</p>
<h2>How much does a buyer's agent cost?</h2>
<p>About 2.5% of the price in California, going by two 2026 surveys. {a(CL, 'One')} has it at 2.51% and {a(FE, 'the other')} at 2.59%. Those are surveys of agents, not sales records, and there's no set rate. It's whatever you agree to. Here's what that looks like:</p>
{T([['Price', '2%', '2.5%', '3%']] + [[d(p)] + [d(p * r / 100) for r in (2, 2.5, 3)] for p in (500000, 700000, V, 1100000)])}
<p>{d(V)} is about what a typical home in <a href="/neighborhoods/downey">Downey</a> is worth. Your agent doesn't keep all of that. Part goes to their broker.</p>
<h2>What are the three ways it gets paid?</h2>
<ul>
<li><strong>The seller pays it.</strong> Your offer says how much, and the seller says yes, no, or a different number. It comes out of their money at closing.</li>
<li><strong>You split it.</strong> The seller covers 2%, say, and you cover the rest.</li>
<li><strong>You pay it.</strong> It's due at closing, in cash, on top of your down payment. Most loans don't let you borrow it, so bring it up when you get <a href="/pre-approval">pre-approved</a>.</li>
</ul>
<p>This is why you want to know before you shop. On a {d(V)} house, 2.5% is {d(V * .025)}. If the seller says no and you don't have that set aside, you could lose the house over it.</p>
<h2>Can you ask the seller to pay and still win?</h2>
<p>Yes. The seller looks at what they walk away with. An offer of {d(V)} that asks for 2.5% leaves them the same as an offer of {d(V * .975)} that asks for nothing. Your agent's job is to show them that math.</p>
<p>When a house has been sitting, asking is easy. When there are six offers, your other terms have to be better. If you also need help with closing costs, that's a separate ask, and <a href="/insights/seller-credit-closing-costs-los-angeles-orange-county">each loan has a limit on it</a>.</p>
<h2>How do you find out what the seller will pay?</h2>
<p>You won't see it on the listing. Since August 2024, the listing service agents use can't show what a seller is offering the buyer's agent. So your agent has to call and ask. Some sellers have a number ready. Some say send an offer and we'll look at it.</p>
<p>Ask your agent to make that call before you tour, not after you fall in love with the kitchen. It changes what you can afford. If you're figuring that out now, start with <a href="/insights/income-needed-to-buy-a-house-los-angeles-orange-county">the income each city takes</a> and <a href="/insights/la-county-closing-costs-2026">what buyers pay at closing</a>.</p>
<h2>Do you have to sign something before you see a house?</h2>
<p>Almost always, yes. The {a(REG, 'state rule')} says your agent should have a signed agreement before they show you a home, in person or on video. Since 2025 California also limits what's in it:</p>
<ul>
<li>It can't run longer than 90 days.</li>
<li>It can't renew by itself. If you want to keep going, you both sign again.</li>
<li>It has to say what the agent will do, what they get paid, when, and how it ends.</li>
</ul>
<p>An open house is different. You can walk into one without signing with anybody. The agent there usually works for the seller, so don't tell them your top number.</p>
<h2>What should you check before you sign?</h2>
<p>Read three lines. The fee, so you know the most you could owe. The end date, and it can be shorter than 90 days. And the area, so it only covers the cities you're looking in. If you just met the agent, ask for an agreement that covers one day or one house. That's allowed, and a good agent won't mind.</p>
<h2>Can you buy without an agent?</h2>
<p>You can. You'd write the offer, set the deadlines, read the disclosures, and handle the repairs yourself. The listing agent can't tell you the price is too high, because they work for the seller. Some people do fine. If it's your first house, I wouldn't. Here's <a href="/first-time-buyer-downey">what the first one looks like in Downey</a>.</p>
<h2>One thing to do this week</h2>
<p>Ask any agent you're talking to one question: what's the most I could owe you, in dollars, on a house at my price? If you get a number, good. If you get a speech, keep looking. You can <a href="/zoom">ask me the same thing</a>.</p>
"""
out('who-pays-buyers-agent-california', title='Who Pays the Buyer’s Agent in California? 2026 Rules', h1='Who pays <i>the buyer’s agent?</i>',
 description='Usually the seller, but they don’t have to. What a buyer’s agent costs in 2026, the three ways it gets paid, and the 90 day limit on what you sign.', category='Buying', keyword='who pays the buyer’s agent in california',
 lede='Usually the seller. But you have to ask, and you sign first.', city='downey',
 tldr=['The seller often pays, but nobody has to. You ask for it in your offer.', f'It averages about 2.5% in California. On a {d(V)} home that is {d(V * .025)}.', 'You sign an agreement before you tour. It can’t be longer than 90 days or renew by itself.'],
 body_html=body, faq=[
  dict(q='Does the seller have to pay the buyer’s agent in California?', a='No. It is up to the seller. Many still do, because it brings in more buyers. Your offer should say how much you are asking for.'),
  dict(q='Can I add the buyer’s agent fee to my loan?', a='Usually not. If the seller does not pay it, plan on cash at closing. Ask your lender, because the rules depend on the loan.'),
  dict(q='How long does a buyer agreement last in California?', a='90 days at most. It cannot renew by itself. You can ask for a shorter one.'),
  dict(q='Do I need an agent to go to an open house?', a='No. You can walk in without signing with anyone. The agent at the open house works for the seller.')],
 cta=dict(h='Want to know what you’d owe me?', p='I will tell you in dollars, on your price, before you sign anything. It takes one short call.', href='/zoom', label='Book a call'),
 sources=[dict(label='California DRE: buyer agreement rules', url=REG), dict(label='California Civil Code 1670.50', url=CIV), dict(label='Clever Real Estate: California commission survey, 2026', url=CL), dict(label='FastExpert: commission survey, 2026', url=FE)])

Q = [['Is your license active, and can I see it?', 'The name on the card and the name on the license match'], ['How many homes have you closed, and where?', 'Real addresses, close to yours'], ['What did the last three sell for, next to the asking price?', 'Numbers, with the reason when one missed'], ['Who answers when I call?', 'One name'], ['What do you charge, in dollars, at my price?', 'A number, in writing'], ['What would you change about my house before we list it?', 'Something specific, after they’ve seen it'], ['What happens if it doesn’t sell in 30 days?', 'A plan, not only a price cut'], ['How do I cancel if this isn’t working?', 'A clear date and no big fee'], ['Can I call two past clients?', 'Yes, and they send names that day']]
body = f"""
<p>Here's how to choose a real estate agent in Downey, or anywhere near it. Talk to two or three, ask them all the same questions, and check their license before you sign. That's it. The best agent for your cousin may not be the best one for your street.</p>
<p>I <a href="/real-estate-agent-downey">sell homes in Downey</a>, so I'm not neutral. Use this list on me too.</p>
<h2>How do you check an agent's license?</h2>
<p>Go to the state's {a(LIC, 'license lookup')} and type in the name or the number. It takes a minute and it's free. You'll see if the license is active, when it expires, what company they work under, and if the state has ever taken action against them. You can also {a(AG, 'call the state')} at (877) 373-4542.</p>
<p>Every agent has to put their license number on their ads. Mine is 02133131. If you can't find a number on someone's sign or website, ask why.</p>
<h2>What should you ask a real estate agent?</h2>
<p>Ask every agent the same nine, and write down what they say.</p>
{T([['Ask this', 'A good answer sounds like']] + Q)}
<p>The third one tells you the most. Anybody can show you their best sale. Ask for the last three, in order, and see what they say about the one that didn't go great.</p>
<h2>How do you know if their price is real?</h2>
<p>Ask to see the homes they used. My <a href="/neighborhoods/downey">Downey guide</a> has the median price and how long homes take to sell, so you can tell if a number sounds off. You want three to six that sold in the last few months, close to your size and close to your street. In Downey that matters a lot. The north side, 90240, and the south side, 90242, don't sell for the same money. You can see the gap in my <a href="/insights/home-values-by-zip-code-los-angeles-orange-county">prices by ZIP code</a>.</p>
<p>Watch out for the highest number. Some agents say a big price to get your signature, and then ask you to cut it a month later. If one agent is way above the other two, ask which sale backs it up. Here's <a href="/insights/seller-pricing-strategy-socal">how I think about pricing</a>.</p>
<h2>Should you use an agent who lives in your city?</h2>
<p>It helps, but ask about sales and not about where they live. Someone who's sold ten homes near you knows which streets get the truck noise, and what the city says about the garage someone turned into a room. That comes from doing it.</p>
<h2>Do reviews matter?</h2>
<p>Yes, but read them, don't count them. Look for what happened when something went wrong. Look at the dates. Twenty reviews over four years says more than twenty in one week. Mine are <a href="/reviews">on this page</a>, and they're all from Google, so you can check them there too.</p>
<h2>What should you read before you sign?</h2>
<ul>
<li><strong>If you're selling:</strong> the length, the fee, and how you get out. Three to six months is common. You can ask for less.</li>
<li><strong>If you're buying:</strong> the agreement can't be longer than 90 days in California, and it has to say the fee. I wrote more on <a href="/insights/who-pays-buyers-agent-california">who pays the buyer's agent</a>.</li>
</ul>
<p>Never sign at the first meeting because someone says the price is only good today. Take it home. A good agent will still be there tomorrow.</p>
<h2>When should you walk away?</h2>
<ul>
<li>They won't put the fee in writing.</li>
<li>They tell you a price before they've seen the house or the sales near it.</li>
<li>They promise it will sell by a date. Nobody can promise that.</li>
<li>They want to represent you and the other side, and they don't explain what that means for you. It's legal here, but you both have to agree in writing.</li>
</ul>
<h2>One thing to do this week</h2>
<p>Pick three names. One from a friend, one from a sign on your street, and one from Google. Send all three the same nine questions. The way they answer tells you how they'll answer when you're in escrow. If you want me to be one of the three, <a href="/zoom">set up a call</a>.</p>
"""
out('how-to-choose-a-real-estate-agent-in-downey', title='How to Choose a Real Estate Agent in Downey: 9 Questions', h1='How to choose a real estate agent <i>in Downey</i>',
 description='Check the license first, then ask every agent the same nine questions. What a good answer sounds like, what to read before you sign, and when to walk.', category='Selling', keyword='how to choose a real estate agent in downey',
 lede='Nine questions, and what a good answer sounds like. Use them on me too.', city='downey',
 tldr=['Talk to two or three agents and ask them all the same questions.', 'Look up the license on the state’s site. It’s free and takes a minute.', 'Ask for their last three sales, not their best one.'],
 body_html=body, faq=[
  dict(q='How many real estate agents should I interview?', a='Two or three. Ask them the same questions so you can compare the answers side by side.'),
  dict(q='How do I check if a real estate agent is licensed in California?', a='Use the license lookup on the California Department of Real Estate website, or call (877) 373-4542. It shows the license status and any action the state has taken.'),
  dict(q='Can one agent represent both the buyer and the seller in California?', a='Yes, if both sides agree in writing. Ask what changes for you, because that agent cannot push for your price against the other side.'),
  dict(q='How long should I sign with a listing agent?', a='Three to six months is common. You can ask for less, and you should ask how to cancel before you sign.')],
 cta=dict(h='Ask me the nine questions', p='Fifteen minutes, on video or on the phone. Bring the list. I will answer every one, in dollars where it matters.', href='/zoom', label='Book a call'),
 sources=[dict(label='California DRE: license lookup', url=LIC), dict(label='California Attorney General: real estate agents', url=AG), dict(label='California DRE: buyer agreement rules', url=REG)])
