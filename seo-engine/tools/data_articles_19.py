#!/usr/bin/env python3
"""Four seller problems nobody had answered here: unpermitted work, cash offer vs listing, solar, behind on payments (2026-12-15).
Every law line was read at leginfo.legislature.ca.gov on Dec 15, 2026. Re-read CIV 2924f and GOV 66311.7 each January."""
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def T(rows): return '<table>\n' + '\n'.join('<tr>' + ''.join(f'<{"th" if n == 0 else "td"}>{c}</{"th" if n == 0 else "td"}>' for c in x) + '</tr>' for n, x in enumerate(rows)) + '\n</table>'
a = lambda u, t: f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
def out(slug, **k): json.dump(dict(slug=slug, published='2026-12-15', **k), open(f'{R}/drafts/{slug}.json', 'w'), ensure_ascii=False, indent=1)
law = lambda c, s: f'https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode={c}&sectionNum={s}'
S = lambda l, u: dict(label=l, url=u); Q = lambda q, t: dict(q=q, a=t)
m = lambda v: f'${v:,.0f}'
TDS, FLIP, ADU = law('CIV', '1102.6'), law('CIV', '1102.6h'), law('GOV', '66311.7')
LAC = 'https://pw.lacounty.gov/bsd/lib/fp/Administrative%20Manuals/AB%202533%20-%20Legalizing%20Unpermitted%20ADUs%20and%20JADUs%20Handout%20(02-19-26).pdf'
FA, FS = 'https://selling-guide.fanniemae.com/sel/b4-1.3-05/improvements-section-appraisal-report', 'https://selling-guide.fanniemae.com/sel/b2-3-04/special-property-eligibility-considerations'

# 1. Unpermitted work
out('selling-a-house-with-unpermitted-work-california', title='Selling a House With Unpermitted Work in California (2026)', h1='Can you sell a house <i>with unpermitted work</i>?',
 description='Yes, as long as you tell the buyer. What to disclose about a garage conversion or room addition, what the appraiser does with it, and when a permit is worth it.',
 category='Selling', keyword='selling a house with unpermitted work california', lede='Yes, as long as you tell the buyer. Here is what to say, and when getting the permit first is worth it.',
 tldr=['You can sell it. You have to tell the buyer in writing about work you know was done without a permit.',
  'A converted garage or back house built before 2020 has an easier path to a permit than it used to. The city can’t say no just because it breaks today’s rules.',
  'You have three choices: sell it as it is, get the permit first, or put it back the way it was. Price all three before you spend money.'],
 body_html=f"""
<p>Yes, you can sell a house in California that has work done without a permit. Garage conversions, patio rooms and extra bathrooms are common in older neighborhoods. The rule is simple: if you know about it, you tell the buyer in writing. Hiding it is what gets sellers in trouble after closing.</p>
<h2>What do you have to disclose?</h2>
<p>The state form every seller fills out, the {a(TDS, 'Transfer Disclosure Statement')}, asks if you know of room additions or other changes made without the permits they needed. If the answer is yes, check yes and explain it. If a past owner did the work and you aren’t sure, say that.</p>
<p>Did you buy the house less than 18 months ago? Then {a(FLIP, 'a newer state law')} asks for more. On a single family home, you list the additions and repairs a contractor did for you, and name the contractor on any job over $1,000.</p>
<h2>What are your three choices?</h2>
{T([['Choice','When it makes sense','The catch'],
['Sell it as it is and disclose it','The work is safe and buyers would keep it','Some buyers and lenders will want a lower price'],
['Get the permit first','A back house or garage unit built before 2020 that is in decent shape','It takes time, and the inspector may ask for repairs'],
['Put it back','A rough garage conversion that buyers would undo anyway','You pay for the work, and you lose the extra room']])}
<p>Before you pick, ask two people for a price: a contractor, for the permit and the repairs, and an agent, for what the house sells for each way. If the permit costs more than it adds, sell it as it is.</p>
<h2>Can you get a permit for a garage conversion that’s already built?</h2>
<p>Often, yes. If it’s a separate living unit, called an ADU, and it was built before January 1, 2020, {a(ADU, 'state law')} says the city or county can’t refuse a permit just because the unit breaks building standards or local ADU rules. The exception is health and safety. Bad wiring, no heat or a leaking roof has to be fixed, and a building that is unsafe to live in doesn’t get this help.</p>
<p>Los Angeles County has {a(LAC, 'a handout with the steps and the checklist')} for the areas it covers. You can also hire a contractor to look at it privately first, so you know what would come up before you apply. If your house is in a city with its own building department, like Downey, ask that counter how they do it. Here are the <a href="/insights/adu-rules-downey-ca">ADU rules in Downey</a>.</p>
<p>An extra bedroom or a patio room that isn’t its own unit doesn’t fall under that law. It goes through a normal permit.</p>
<h2>What happens with the appraisal and the loan?</h2>
<p>A loan isn’t off the table. Fannie Mae, which sets the rules for many home loans, {a(FA, 'tells the appraiser')} to describe an addition without a permit, say how well it was built, and say if it changes the value. So a clean, solid room can still help. Just don’t count on it being valued like permitted space.</p>
<p>That’s why I wouldn’t advertise a converted garage as a bedroom. List the permitted square feet, then describe the bonus space for what it is.</p>
<h2>What should you do first?</h2>
<ol><li>Pull the permit history from your city’s building department. Sometimes there is a permit nobody knew about.</li><li>Check if your city inspects homes before a sale. <a href="/insights/city-inspection-before-selling-a-house-los-angeles-county">Some LA County cities do</a>.</li><li>Find photos, bills or receipts that show when the work was done. The year 2020 matters.</li><li>Get the two prices, then decide.</li></ol>
<p>For a starting point, look at what homes are selling for now in <a href="/neighborhoods/downey">Downey</a>, <a href="/neighborhoods/norwalk">Norwalk</a>, <a href="/neighborhoods/pico-rivera">Pico Rivera</a> or <a href="/neighborhoods/whittier">Whittier</a>. Then take off what a buyer would pay to fix or permit the room.</p>
<p>This is general information and not legal advice. If there is an open city notice on the house, talk to a lawyer before you list.</p>
""", faq=[
 Q('Do I have to tell a buyer about unpermitted work in California?', 'Yes, if you know about it. The state disclosure form asks about additions and changes made without the permits they needed. If a past owner did the work and you are not sure, write that.'),
 Q('Can a buyer get a loan on a house with an unpermitted garage conversion?', 'Often, yes. Fannie Mae has the appraiser describe the addition, its quality and any effect on value. FHA, VA and each lender can have their own rules, so ask the lender early.'),
 Q('Can the city make me tear out an unpermitted ADU?', 'If it was built before 2020, state law says the city can’t refuse a permit just because it breaks building standards or ADU rules. Health and safety problems still have to be fixed, and an unsafe building is not covered.'),
 Q('Does unpermitted square footage count in the price?', 'Not the same way. Buyers and appraisers look at permitted living space first. A well built extra room can still help the price, but it should be described as what it is.'),
 Q('Should I get a permit before I sell?', 'Only if it adds more than it costs. Get a price from a contractor and a price for the house both ways, then compare.')],
 cta=dict(h='Not sure if the permit is worth it?', p='Send me the address and what was added. I will look at what homes sell for with it and without it, and tell you what I would do.', href='/zoom', label='Book my 15-min call'),
 sources=[S('California Civil Code 1102.6: Transfer Disclosure Statement', TDS), S('California Civil Code 1102.6h: sales within 18 months', FLIP), S('California Government Code 66311.7: unpermitted ADUs built before 2020', ADU), S('Los Angeles County: legalizing unpermitted ADUs, February 2026', LAC), S('Fannie Mae Selling Guide B4-1.3-05: additions without permits', FA)])

# 2. Cash offer vs listing
V = 874000; LO, HI = 48900, 50400; NET = V - HI; CASH = V * .9
UC, CH, MLS = 'https://today.ucsd.edu/story/all-cash-home-buyers-pay-10-less-than-mortgage-buyers', 'https://www.calhomenews.com/2026/12/15/home-flipping-gets-hammered-home-value-growth-slows-a-lot-vacaville-becomes-very-popular-and-car-takes-on-las-permit-delays/', 'https://www.zillow.com/research/mls-pln-sale-price/'
out('cash-offer-vs-listing-your-house-los-angeles', title='Cash Offer vs Listing Your House: What You Keep (LA, 2026)', h1='Cash offer or list it: <i>which one leaves you more?</i>',
 description='Cash buyers pay about 10% less on average. The math on an $874,000 Downey home, when a cash offer still makes sense, and what to check before you sign.',
 category='Selling', keyword='cash offer vs listing house los angeles', lede='Listing usually leaves you with more. A cash offer buys you speed and skips the repairs. Here is the math.',
 tldr=['Cash buyers pay about 10% less than buyers with a loan, on average (UC San Diego).',
  f'On an $874,000 Downey home, that is about {m(NET - CASH)} less in your pocket, even after paying every cost of listing it.',
  'Cash still makes sense if the house needs a lot of work or you need to close by a certain date. You can also list it as is and let cash buyers compete.'],
 body_html=f"""
<p>For most homes in good shape, listing leaves you with more money. A cash offer is worth a look when the house needs a lot of work, or when you need to be done by a certain date. You get those postcards and texts because buying below the market is how investors make money. That doesn’t make it wrong. It just means you should know the price of the shortcut.</p>
<h2>How much less do cash buyers pay?</h2>
<p>About 10% less on average, according to {a(UC, 'a study from UC San Diego')}. Sellers take less because a cash sale is less likely to fall apart. That number covers every kind of cash buyer, not only investors. For a house that needs work, expect an investor’s offer to be lower than that.</p>
<p>Investors need room because they have to fix the house and sell it again. In Los Angeles, the typical flip sold for {a(CH, '$108,819 more than the flipper paid')} in the third quarter of 2026. Repairs and costs come out of that, but it shows you the size of the gap.</p>
<h2>What does each one leave you with?</h2>
<p>Here is an $874,000 home, close to <a href="/neighborhoods/downey">the Downey median</a>, before you pay off your loan. In <a href="/neighborhoods/whittier">Whittier</a> or <a href="/neighborhoods/norwalk">Norwalk</a> the prices change, but the math works the same way.</p>
{T([['','List it','Cash offer, 10% less'],
['Sale price', m(V), m(CASH)],
['Cost to sell', f'About {m(HI)}', '$0 if the buyer pays all of it'],
['Left over', f'About {m(NET)}', f'About {m(CASH)}'],
['Difference', f'About {m(NET - CASH)} more', '']])}
<p>The listing side includes both agents, escrow, title and the county transfer tax. Here is <a href="/insights/cost-to-sell-a-house-in-downey">where each of those numbers comes from</a>. It doesn’t include repairs. If your house needs {m(40000)} of work before a regular buyer will touch it, the two come out about the same. That is the line I’d look for.</p>
<h2>When does a cash offer make sense?</h2>
<ul><li>The house needs big repairs you can’t pay for, like a roof, a foundation or old plumbing.</li><li>You have a date you can’t move, like a job, a divorce deadline or <a href="/insights/behind-on-mortgage-payments-california">an auction</a>.</li><li>It’s full of belongings and nobody in the family can clear it.</li><li>A lender won’t lend on it the way it is.</li></ul>
<h2>Is there something in the middle?</h2>
<p>Yes, and people forget about it. You can list the house as is, with no repairs, on the open market. Investors will see it, and so will regular buyers who don’t mind a project. Now they have to beat each other instead of only you. {a(MLS, 'Zillow looked at sales from 2023 and 2024')} and found that California homes sold off the open market went for about $30,000 less at the median.</p>
<h2>What should you check before you sign?</h2>
<ol><li><strong>Proof of funds.</strong> Ask for a recent bank statement with the buyer’s name on it.</li><li><strong>Who is really buying.</strong> If the contract says they can assign it, they may plan to sell your contract to someone else for a fee.</li><li><strong>The deposit.</strong> A serious buyer puts real money in escrow in the first few days.</li><li><strong>The inspection period.</strong> Some offers start high, then drop after the inspection. Ask for a short one.</li><li><strong>A second number.</strong> Ask an agent what it would sell for as is. It costs you nothing and it tells you if the offer is fair.</li></ol>
<p><a href="/sellers">I’m an agent</a>, so I get paid when you list. Run the math with your own numbers and see which side wins. If the cash offer wins, I’ll tell you.</p>
""", faq=[
 Q('Do cash buyers pay less for a house?', 'Yes, about 10% less on average than buyers with a loan, according to a UC San Diego study. Investors buying a house that needs work usually pay less than that.'),
 Q('Is a cash offer ever better than listing?', 'It can be, when the house needs repairs you can’t pay for or you have a date you can’t move. Add up the repairs and the cost to sell, then compare what you would keep.'),
 Q('Are the we buy houses companies legit?', 'Some are. Ask for proof of funds, check who the buyer on the contract is, and see if the contract can be assigned to someone else. Get a second price before you sign.'),
 Q('Can I sell my house as is and still list it?', 'Yes. You list it with no repairs and say so. You still have to fill out the disclosure forms and tell buyers what you know is wrong.'),
 Q('How fast can a cash sale close?', 'Often in a few weeks, because there is no loan to approve. Title and escrow still need time to do their part.')],
 cta=dict(h='Got a cash offer in hand?', p='Send it to me with the address. I will tell you what the house could sell for as is, and if the offer is fair.', href='/zoom', label='Book my 15-min call'),
 sources=[S('UC San Diego: all-cash home buyers pay 10% less', UC), S('ATTOM numbers for Los Angeles flips, third quarter of 2026, in Cal Home News', CH), S('Zillow Research: homes sold off the MLS', MLS), S('Redfin: Downey housing market, three months ending October 2026', 'https://www.redfin.com/city/5092/CA/Downey/housing-market')])

# 3. Solar
out('selling-a-house-with-solar-panels-california', title='Selling a House With Solar Panels in California (2026)', h1='Selling a house with solar: <i>owned, leased or financed?</i>',
 description='Owned panels can help your price. Leased ones have to move to the buyer or be paid off. What each kind does to the sale, and the papers to ask for before you list.',
 category='Selling', keyword='selling a house with solar panels california', lede='It depends on who owns the panels. Find that out before you list, because a lease can hold up a sale.',
 tldr=['Panels you own outright go with the house and can help your price.',
  'Leased panels add nothing to the appraised value. The buyer has to take over the contract, or you pay it off.',
  'Solar on your property tax bill, called PACE, usually has to be paid off for the buyer to get a regular loan.'],
 body_html=f"""
<p>You can sell a house with solar panels, and it’s easy if you own them. If they’re leased or financed, the solar company becomes one more party in your sale. The fix is to start early. Call them before you list, not once you’re in escrow.</p>
<h2>Which kind of solar do you have?</h2>
{T([['What you have','What it means when you sell','Can it add to the appraised value?'],
['Owned, paid in full','The panels go with the house','Yes'],
['A solar loan','Most sellers pay it off at closing','Only if the lender can’t take the panels back'],
['A lease','The buyer takes over the payment, or you buy it out','No'],
['A power purchase agreement, or PPA','The buyer takes over paying for the power the panels make','No'],
['PACE, on your property tax bill','Plan to pay it off at closing','Not while the debt is still on it']])}
<p>The value column comes from {a(FS, 'Fannie Mae’s rules')}, which many lenders follow. Not sure which one is yours? Look at what you pay. A bill from a solar company is a lease or a PPA. A loan payment is a loan. If there’s an extra charge on your property tax bill, that can be PACE.</p>
<h2>How does a solar lease affect the buyer’s loan?</h2>
<p>The lender reads the contract. On a lease, the monthly payment normally counts as the buyer’s debt, so they can borrow less. On a PPA where you only pay for the power the panels make, the lender can leave the payment out. That one detail can decide who can afford your house, so have the contract ready.</p>
<p>FHA and VA loans have their own rules about solar contracts. If your buyer uses one, have their lender read the contract in the first week.</p>
<h2>What if the buyer doesn’t want the lease?</h2>
<p>You have three ways to go. Pay off the contract from your sale money. Lower the price and let the buyer take it over. Or wait for a buyer who wants it. Ask for the buyout number before you list, so you know which one is cheapest. If there are only a few years left, paying it off is often the simple answer. If there are twenty, the transfer may be easier, as long as the payment is lower than the power it saves.</p>
<h2>What should you ask for before you list?</h2>
<ol><li>The full contract, with the end date and how much the payment goes up each year.</li><li>The cost to buy it out today, in writing.</li><li>The steps to transfer it, how long that takes, and what they need from the buyer.</li><li>Twelve months of electric bills. If the panels save money, this is how you show it.</li><li>The permit and the final inspection from the city.</li><li>The roof’s age, and who pays to take the panels off if it needs work.</li></ol>
<p>Send all of it to buyers with the disclosures. A buyer who finds out about a 25 year contract late in escrow is a buyer who may walk.</p>
<h2>Do solar panels raise the price?</h2>
<p>Owned ones can. Start with what similar homes sell for in your city without solar. Here are the current prices in <a href="/neighborhoods/downey">Downey</a>, <a href="/neighborhoods/whittier">Whittier</a> and <a href="/neighborhoods/yorba-linda">Yorba Linda</a>, for example. Then look for two or three nearby sales that had owned panels and see if buyers paid more. Sometimes they did, sometimes they didn’t. I wouldn’t count on getting back every dollar you paid. Buyers look at the price, the kitchen and the block first. Low electric bills in August are a nice reason to pick yours over the one down the street. Here is <a href="/insights/seller-pricing-strategy-socal">how I’d set the price</a>, and <a href="/sellers">how I work with sellers</a>.</p>
<p>This is general information, not legal or loan advice. Your contract is the one that counts.</p>
""", faq=[
 Q('Can I sell my house if I have a solar lease?', 'Yes. The buyer takes over the lease, or you pay it off. The solar company has to approve the transfer, so ask them for the steps before you list.'),
 Q('Do leased solar panels add value to a house?', 'Not on the appraisal. Under Fannie Mae’s rules, the value of leased panels can’t be included, because the solar company owns them.'),
 Q('Does a solar lease count against the buyer’s loan?', 'Usually, yes. The monthly lease payment is counted as debt in most cases. A PPA where you only pay for the power made can be left out.'),
 Q('Do I have to pay off PACE solar when I sell?', 'Plan on it. Fannie Mae won’t take the buyer’s loan unless the PACE loan is paid in full by closing. It can come out of your sale money.'),
 Q('Who pays to remove solar panels for a roof repair?', 'Check the contract. With a lease or PPA there is often a set fee or a process for taking them down. If you own them, it is your cost, or something you agree on with the buyer.')],
 cta=dict(h='Selling a house with solar?', p='Send me the address and a photo of your solar bill. I will tell you which kind it is and what to ask the solar company for.', href='/zoom', label='Book my 15-min call'),
 sources=[S('Fannie Mae Selling Guide B2-3-04: properties with solar panels', FS), S('Fannie Mae Selling Guide B4-1.3-05: energy efficiency improvements', FA)])

# 4. Behind on payments
CF, HUD = 'https://www.consumerfinance.gov/ask-cfpb/how-long-will-it-take-before-ill-face-foreclosure-en-1849/', 'https://www.consumerfinance.gov/find-a-housing-counselor/'
F, N, C5, EQ = law('CIV', '2924f'), law('CIV', '2924'), law('CIV', '2924c'), law('CIV', '1695.4')
out('behind-on-mortgage-payments-california', title='Behind on Your Mortgage in California? Your Time and Options', h1='Behind on your mortgage? <i>You have more time than you think.</i>',
 description='How long foreclosure takes in California, how a listing can push an auction back 45 days under state law, and who to call for free help first.',
 category='Selling', keyword='behind on mortgage payments california sell house', lede='Here is how long it takes, how to slow it down, and who to call first. The first call is free.',
 tldr=['The lender usually can’t start until you’re at least 120 days behind. After the first notice is filed, the auction can’t happen for at least three months and 20 days.',
  'Putting your home on the market with a licensed agent can push an auction back 45 days. A signed offer that covers what you owe can push it back again.',
  'Call a free housing counselor before you pay anyone for help.'],
 body_html=f"""
<p>If you missed a payment or got a letter, take a breath. In California, losing a home to foreclosure takes months, and you can stop it at almost every step. You can catch up, work out a new payment, or sell and keep what’s left. What hurts people most is waiting.</p>
<p><strong>Make this call first.</strong> A {a(HUD, 'housing counselor approved by the government')} will look at your papers and talk to your lender with you. It’s free or close to it. I’m an agent, so I get paid if you sell. Talk to them before you talk to me.</p>
<h2>How long does foreclosure take in California?</h2>
{T([['What happens','When'],
['You miss payments. Your lender should be calling about options','The legal process usually can’t start until you’re at least 120 days behind'],
['A Notice of Default is filed with the county','This starts the clock'],
['You can catch up and stop it','Normally up to five business days before the auction'],
['A Notice of Sale sets the auction date','After about three months'],
['The auction','No sooner than three months and 20 days after the Notice of Default']])}
<p>Those are the shortest times the law allows. The 120 days comes from {a(CF, 'federal rules')}. The rest is in {a(N, 'state')} {a(C5, 'law')}.</p>
<h2>Can you stop an auction by selling the house?</h2>
<p>Yes, and {a(F, 'state law')} gives you extra time to do it. This is for a home with one to four units:</p>
<ol><li><strong>List it.</strong> Send the trustee a signed listing agreement with a California licensed broker at least five business days before the auction. It has to put your home on the open market where the public can see it, like the MLS. A private listing doesn’t count. The auction moves back 45 days. You can use this once.</li><li><strong>Get an offer.</strong> After that, send a signed purchase contract at least five business days before the new date. It needs both signatures, the buyer’s name, the price, the closing date and the escrow company’s acceptance. The auction moves to at least 45 days after they receive it. You can use this once too. The price has to cover everything owed that is recorded against the house.</li></ol>
<p>Both have to go by certified mail or an overnight service that gets a signature. The trustee is the company named on your Notice of Sale. Don’t wait for the last day to send it.</p>
<h2>What do you keep if you sell?</h2>
<p>Whatever is left after the loan, the late fees and the cost to sell. If you’ve owned for years, that can be a lot. Look up what homes sell for in your city first, like <a href="/neighborhoods/downey">Downey</a>, <a href="/neighborhoods/norwalk">Norwalk</a> or <a href="/neighborhoods/long-beach">Long Beach</a>. Say you owe $400,000 on a home that sells for $800,000. After about $46,000 in selling costs and $25,000 in missed payments and fees, you’d keep about $329,000. At an auction, you don’t set the price. On a first mortgage, the law says it can’t go for less than 67% of its value at the first auction, but that’s still far from a normal sale.</p>
<h2>What if you owe more than the house is worth?</h2>
<p>Call the counselor and your lender. You may be able to change the loan, or do a short sale, where the lender agrees to take less. Talk to a lawyer and a tax person before you sign one.</p>
<h2>Who should you watch out for?</h2>
<p>Once a Notice of Default is filed, it’s public, and people will call and knock. Be careful with anyone who:</p>
<ul><li>wants money up front to stop the foreclosure</li><li>tells you to stop talking to your lender</li><li>asks you to sign over the deed, even for a little while</li><li>says you have to decide today</li></ul>
<p>If you do sign with an investor to sell your home after that notice, {a(EQ, 'state law')} lets you cancel until midnight of the fifth business day, or 8 a.m. on the day of the auction, whichever comes first. Not sure if their price is fair? Here is <a href="/insights/cash-offer-vs-listing-your-house-los-angeles">a cash offer next to a normal listing</a>.</p>
<p>This is general information, not legal or tax advice. If you have an auction date, call a lawyer or a housing counselor today.</p>
""", faq=[
 Q('How many payments can I miss before foreclosure in California?', 'The legal process usually can’t start until you are at least 120 days behind, which is about four payments. Call your lender after the first one. You have more options early.'),
 Q('How long after a Notice of Default is the auction?', 'At least three months and 20 days in California. It often takes longer.'),
 Q('Can I sell my house after a Notice of Default?', 'Yes. It is still your house until the auction. The sale has to close and pay what you owe before that date, and listing it with a licensed broker can move the auction back 45 days.'),
 Q('Does listing my house stop foreclosure?', 'It doesn’t stop it, but it can delay it. Under state law, an agreement to list your home on the open market moves the date back 45 days, one time, if it reaches the trustee at least five business days before the auction. A signed contract that covers what you owe can move it once more.'),
 Q('Who can help me for free?', 'A housing counselor approved by HUD, the federal housing agency. They go over your options and can talk to your lender with you.')],
 cta=dict(h='Want to know what your home would sell for?', p='Send me the address and the date on your notice. I will tell you what it could sell for and if there is time. It stays between us.', href='/zoom', label='Book my 15-min call'),
 sources=[S('Consumer Financial Protection Bureau: when foreclosure can start', CF), S('California Civil Code 2924: Notice of Default and the three months', N), S('California Civil Code 2924c: catching up before the sale', C5), S('California Civil Code 2924f: postponing a sale, and the 67% rule', F), S('California Civil Code 1695.4: canceling a contract with an equity purchaser', EQ), S('Find a HUD approved housing counselor', HUD)])
