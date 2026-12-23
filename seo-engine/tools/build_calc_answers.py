#!/usr/bin/env python3
"""Plain answers under the three calculators (calculator, seller-net, rent-vs-buy) and on pre-approval, seller-checklist and sellers.
Why: a calculator is blank to Google and AI tools, because the numbers only exist after JavaScript runs.
This puts the common answers on the page as real text, with sources and FAQPage schema.
Run from landing-page: python3 seo-engine/tools/build_calc_answers.py   (safe to run again, it replaces its own block)
When the rate moves: change RATE and RATE_DAY, run it, done. Every payment below is computed, never typed."""
import html, json, os, pathlib, re
PUB = pathlib.Path(__file__).resolve().parents[2] / 'public'
RATE, RATE_DAY = 7.15, 'December 17, 2026'
def pay(loan, rate=RATE): m = rate / 1200; return round(loan * m / (1 - (1 + m) ** -360))
def usd(n): return f'${n:,.0f}'
FM = ('Freddie Mac weekly mortgage survey', 'https://www.freddiemac.com/pmms')
LAV = ('LA County Registrar-Recorder: transfer tax rates', 'https://www.lavote.gov/home/recorder/property-document-recording/documentary-transfer-taxes/general-info')
CLV = ('Clever: California commission survey, August 2026', 'https://listwithclever.com/average-real-estate-commission-rate/california/')
ESC = ('Neighborhood Escrow: published fees', 'https://www.neighborhoodescrow.com/fees/')
TIT = ('Grey Square: title insurance cost', 'https://www.greysq.com/blog/title-insurance-california-los-angeles')
IRS = ('IRS Topic 701: sale of your home', 'https://www.irs.gov/taxtopics/tc701')
_ZMON = __import__('datetime').date.fromisoformat(json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data', 'zillow-rent-condo.json')))['month']).strftime('%B %Y')   # month of the Zillow file
ZIL = (f'Zillow Home Value Index and Rent Index, {_ZMON}', 'https://www.zillow.com/research/data/')
AUD = ('LA County Auditor-Controller: property tax', 'https://auditor.lacounty.gov/faqs/')
A = lambda u, t: f'<a href="{u}">{t}</a>'

P = [600000, 750000, 900000, 1000000]

_Z = json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data', 'zillow-rent-condo.json')))['cities']
CONDO = [(c, round(_Z[c]['condo']['now'] / 1000) * 1000, round(_Z[c]['rent']['now'])) for c in ('Downey', 'Norwalk', 'Whittier', 'La Mirada', 'La Habra', 'Long Beach', 'Montebello', 'Lakewood')]
_V = {c: (v, r) for c, v, r in CONDO}
PAGES = {
 'calculator': dict(
  h='What the payment looks like at today’s rate',
  lead=f'On a {usd(750000)} home with 20% down, principal and interest is about {usd(pay(600000))} a month. That uses a 30 year fixed rate of {RATE}%, the Freddie Mac average for the week of {RATE_DAY}. Property tax, insurance and any HOA dues go on top.',
  table=(['Home price', '3.5% down', '10% down', '20% down'], [[usd(p)] + [usd(pay(p * (1 - d))) for d in (.035, .1, .2)] for p in P]),
  note='Monthly principal and interest only. Mortgage insurance is extra when you put down less than 20%.',
  faq=[
   (f'How much is the payment on a {usd(600000)} house?', f'About {usd(pay(480000))} a month with 20% down, or about {usd(pay(579000))} with 3.5% down, at {RATE}% for 30 years. That is principal and interest before tax and insurance.'),
   ('What does a mortgage calculator leave out?', f'Property tax, homeowners insurance, HOA dues and mortgage insurance. In most of LA County, plan on property tax of about 1.1% to 1.25% of the price each year. On a {usd(750000)} home that is roughly {usd(round(750000*.011/12, -1))} to {usd(round(750000*.0125/12, -1))} a month.'),
   ('How much does one point lower on the rate save?', f'On a {usd(600000)} loan, going from {RATE}% to {RATE-1:.2f}% lowers the payment from {usd(pay(600000))} to {usd(pay(600000, RATE-1))}. That is about {usd(pay(600000)-pay(600000, RATE-1))} a month.'),
   ('Do I need 20% down to buy a house?', 'No. FHA loans start at 3.5% down and some conventional loans start at 3%. You pay mortgage insurance until you have more equity, so compare the full payment and not only the down payment.')],
  more=[('/pre-approval', 'How pre-approval works'), ('/insights/down-payment-assistance-california', 'Down payment help in California'), ('/rent-vs-buy', 'Rent vs buy calculator'), ('/insights/la-county-closing-costs-2026', 'Closing costs, line by line')], src=[FM, AUD]),
 'seller-net': dict(
  h='What sellers in LA County really pay',
  lead='Selling a home in LA County usually costs between 5.6% and 5.8% of the price when you pay both agents. Commission is most of it. Escrow, the title policy and the transfer tax are the rest. Your mortgage payoff and any repairs come out after that.',
  table=(['Cost', '$700,000', '$1,000,000'], [['Commission, 5.08%', '$35,560', '$50,800'], ['Escrow, your side', '$1,650', '$2,250'], ['Title policy', '$1,225 to $2,450', '$1,750 to $3,500'], ['County transfer tax', '$770', '$1,100'], ['Total', '$39,205 to $40,430', '$55,900 to $57,650']]),
  note='Commission is always negotiable. 5.08% is the California average for both agents together. Cities with their own transfer tax cost more.',
  faq=[
   ('How do I figure out what I will walk away with?', 'Take the sale price. Subtract your mortgage payoff, the commission, escrow, title, transfer tax and any credits you give the buyer. What is left is your net, before any tax on your gain.'),
   ('Which LA County cities charge their own transfer tax?', 'The county lists five: Culver City, Los Angeles, Pomona, Redondo Beach and Santa Monica. Everywhere else in the county, the seller pays only the county rate of $1.10 per $1,000.'),
   ('Will I owe tax on the money I make?', 'Many owners owe nothing on their main home. The IRS lets you leave out up to $250,000 of gain, or $500,000 for a couple filing jointly, if you owned it and lived there at least 2 of the last 5 years. Ask a CPA about your own numbers.'),
   ('Do I have to pay the buyer’s agent?', 'No. It is your choice and it is part of the negotiation. Many buyers still ask for it, so compare offers by what you keep at the end and not only by the price.')],
  more=[('/insights/cost-to-sell-a-house-in-downey', 'Cost to sell in Downey, line by line'), ('/valuation', 'Get your home value'), ('/seller', 'How I sell homes'), ('/insights/buy-and-sell-at-the-same-time-socal', 'Sell and buy at the same time')], src=[CLV, ESC, TIT, LAV, IRS]),
 'rent-vs-buy': dict(
  h='Is it cheaper to rent or buy right now?',
  lead=f'Month to month, renting is cheaper in most of my area right now. A typical Downey condo costs about {usd(pay(_V['Downey'][0]*.8))} a month in principal and interest with 20% down, and the typical rent is {usd(_V['Downey'][1])}. Buying starts to win when you stay long enough for the loan balance to fall and the value to grow.',
  table=(['City', 'Typical condo', 'Loan payment', 'Typical rent'], [[c, usd(v), usd(pay(v * .8)), usd(r)] for c, v, r in CONDO]),
  note=f'Payment is principal and interest with 20% down at {RATE}% (Freddie Mac, {RATE_DAY}). Tax, insurance and HOA dues are extra. Rent is for all rentals in the city, so it is a guide and not a perfect match.',
  faq=[
   ('How long should I stay for buying to make sense?', 'There is no single number. Set your own price, rent and years in the calculator above and it shows which side comes out ahead. As a rule I ask first-time buyers to plan on at least five to seven years, because buying and selling both cost money.'),
   ('Which city near Downey is closest between renting and buying?', f'La Habra and Montebello. In La Habra the loan payment on a typical condo is about {usd(pay(_V["La Habra"][0]*.8))} and the typical rent is {usd(_V["La Habra"][1])}. Lakewood looks even closer, but many of its rentals are whole houses. Taxes, insurance and HOA dues still go on top of the loan.'),
   ('Should I wait for rates to drop?', 'Nobody knows where rates go next. If the payment works today and you plan to stay, you can refinance later if rates fall. If the payment does not work today, keep renting and save. I will tell you the same thing on a call.'),
   ('What does renting let me keep?', 'Your down payment and your freedom to move. The calculator counts what that money could earn if you invested it instead, which most rent vs buy tools leave out.')],
  more=[('/insights/rent-vs-buy-by-city-los-angeles-orange-county', 'Rent next to own in 112 cities'), ('/insights/condo-vs-house-prices-los-angeles-orange-county', 'Condo and house prices by city'), ('/first-time-buyer-downey', 'First home in Downey'), ('/first-time-buyer-norwalk', 'First home in Norwalk'), ('/calculator', 'Mortgage calculator')], src=[FM, ZIL]),
}
CFPB = ('CFPB: what happens when a lender checks your credit', 'https://www.consumerfinance.gov/ask-cfpb/what-exactly-happens-when-a-mortgage-lender-checks-my-credit-en-2005/')
NARB = ('NAR: guide to written buyer agreements', 'https://www.nar.realtor/the-facts/consumer-guide-to-written-buyer-agreements')
RED = ('Redfin: housing market pages, three months ending November 2026', 'https://www.redfin.com/city/3268/CA/Cerritos/housing-market')
# Pages that had good advice and no direct answers (added December 2026)
PAGES.update({
 'pre-approval': dict(
  h='Pre-approval questions, answered',
  lead='A pre-approval is a letter from a lender that says how much they are ready to lend you, after they check your income, savings and credit. Most buyers have one in 3 to 7 days once the documents are in. You need it before you write an offer.',
  table=(['', 'Pre-qualified', 'Pre-approved'], [['What the lender checks', 'What you tell them', 'Your real documents'], ['How long', 'A few minutes', '3 to 7 days'], ['Credit check', 'Sometimes', 'Yes'], ['Good for an offer?', 'No', 'Yes']]),
  note='An ITIN loan or a file with self-employed income can take 2 to 3 weeks.',
  faq=[
   ('How long does a pre-approval last?', 'Usually 60 to 90 days. After that the lender updates your pay stubs and bank statements and checks your credit again. If you have not found a home by then, it is a quick refresh and not a restart.'),
   ('Does getting pre-approved hurt my credit?', 'A little, for most people. The lender checks your credit, and the effect on your score is usually small. Checks from several mortgage lenders within 45 days count as one, so do your comparing in the same few weeks.'),
   ('How many lenders should I talk to?', 'At least two, and three is better. Ask each one for the rate, the fees and the full monthly payment on the same price and the same day. Then you are comparing the same thing.'),
   ('What income do I need?', 'On a typical home around here, roughly $130,000 to $200,000 a year with 20% down. It depends on the city, your other debts and your down payment. I have a table by city that shows it.'),
   ('What should I not do after I get the letter?', 'Do not open a new card, buy a car, change jobs or move money around without asking your lender first. They check again before closing, and any of those can stop the loan.')],
  more=[('/insights/income-needed-to-buy-a-house-los-angeles-orange-county', 'Income needed, by city'), ('/insights/down-payment-assistance-california', 'Down payment programs open now'), ('/calculator', 'Mortgage calculator'), ('/insights/la-county-closing-costs-2026', 'Closing costs, line by line')], src=[CFPB]),
 'seller-checklist': dict(
  h='When to do each part',
  lead='Give yourself two to three months from the day you decide to the day you get paid. Start with repairs and disclosures, because those are the two things that slow a sale down later.',
  table=(['Stage', 'What you do', 'Plan on'], [['Get ready', 'Small repairs, paint, cleaning, disclosures, photos', '1 to 4 weeks'], ['On the market', 'Showings, offers, the counteroffer', 'About 43 days in Downey'], ['In escrow', 'Inspection, appraisal, the buyer’s loan', 'Often 30 days or more'], ['Closing', 'Deed records, you hand over the keys', 'The date in the contract']]),
  note='43 days is the Downey median for the three months ending November 2026 (Redfin). Other cities near here ran from 32 to 65.',
  faq=[
   ('What should I fix before selling my house?', 'Fix the things a buyer sees in the first minute and the things an inspector will write up. Paint, lights, leaks, loose handles, peeling trim. Skip the big kitchen remodel unless the numbers clearly pay you back.'),
   ('Do I need a home inspection before I list?', 'No, it is optional. I like it for older homes, because you find out about the roof or the sewer line while you still have time to choose what to do about it.'),
   ('What do I have to tell the buyer?', 'In California you have to disclose the problems you know about. When you are not sure if something counts, write it down. Telling a buyer early rarely kills a sale. Finding out late can.'),
   ('What paperwork should I find first?', 'Your mortgage statement, permits for any work, the last property tax bill, HOA documents if you have one, and receipts for the roof, heater or water heater. Having these ready saves you a week.')],
  more=[('/insights/selling-a-house-in-downey-timeline', 'The full selling timeline'), ('/seller-net', 'What you walk away with'), ('/insights/cost-to-sell-a-house-in-downey', 'What it costs to sell'), ('/insights/buy-and-sell-at-the-same-time-socal', 'Sell and buy at the same time')], src=[RED]),
 'sellers': dict(
  h='What sellers ask me first',
  lead='Homes near Downey sit on the market for a median of 32 to 65 days, depending on the city. Escrow is often another month after that. The cost to sell is usually 5.6% to 5.8% of the price if you pay both agents. Here is how long homes are taking by city.',
  table=(['City', 'Median sale price', 'Days to sell'], [['Cerritos', '$1.07M', '32'], ['Lakewood', '$874K', '40'], ['La Mirada', '$922K', '41'], ['Downey', '$874K', '43'], ['Norwalk', '$764K', '44'], ['Whittier', '$892K', '46'], ['Montebello', '$834K', '48'], ['Long Beach', '$889K', '52'], ['Pico Rivera', '$739K', '65']]),
  note='Redfin median sale price and days on market, three months ending November 2026. Escrow comes after that.',
  faq=[
   ('What is the first thing I should do if I want to sell?', 'Find out what the home is worth today and what you still owe. Those two numbers tell you if selling makes sense. I can do the first one by hand from the closest sales, and your lender can give you the second.'),
   ('Is winter a bad time to sell?', 'It is slower, and it is not bad. Fewer people look in December and January, and there are fewer homes for them to look at. If your price is right and the house shows well, the buyers who are out are serious.'),
   ('Should I sell first or buy first?', 'If you need the money from this home to buy the next one, plan on selling first or at the same time. You can ask the buyer for extra days after closing, or make your own offer depend on your sale. We pick one before you list, not after.'),
   ('How do you pick the asking price?', 'I pull the closest sales from the last few months, adjust for size, condition and street, and look at what is for sale right now. Then I price it where buyers will come in the first two weeks. A price that is too high costs you the time when the most people are looking.')],
  more=[('/valuation', 'Get your home value'), ('/seller-net', 'What you walk away with'), ('/insights/property-tax-when-you-buy-sell-or-inherit-los-angeles-county', 'Property tax when you sell'), ('/insights/buy-and-sell-at-the-same-time-socal', 'Sell and buy at the same time')], src=[RED]),
})
# the four hub pages (loop 28, December 2026)
_RF = json.load(open(PUB.parent / 'seo-engine/data/redfin-city-stats.json')); _C = [(v['median_sale_price'], k.replace('-', ' ').title(), v['median_days_on_market'], k) for k, v in _RF['cities'].items() if v.get('homes_sold_november', 0) >= 50 and (PUB / f'neighborhoods/{k}.html').exists()]
_LOW = sorted(_C)[:8]; _FAST = sorted(_C, key=lambda x: (x[2], x[0]))[:3]
REDF = ('Redfin city pages, three months ending November 2026', 'https://www.redfin.com/city/5092/CA/Downey/housing-market')
FHA = ('Bankrate: FHA loan requirements', 'https://www.bankrate.com/mortgages/fha-loan-requirements/')
VA = ('VA: purchase loans', 'https://www.va.gov/housing-assistance/home-loans/loan-types/purchase-loan/')
def _r(d): return f'{RATE + d:.2f}%'
PAGES.update({
 'rates': dict(
  h='Mortgage rates this week, in plain words',
  lead=f'The average 30 year fixed rate was {RATE:.2f}% for the week of {RATE_DAY}, from the Freddie Mac survey. Your own rate can be higher or lower. It depends on your credit, your down payment and the type of loan.',
  table=(['Rate', '$500,000 loan', '$700,000 loan'], [[_r(d), usd(pay(500000, RATE + d)), usd(pay(700000, RATE + d))] for d in (-1, -.5, 0, .5, 1)]),
  note='Monthly principal and interest for 30 years. Property tax, insurance and any HOA dues are extra.',
  faq=[
   ('What is the mortgage rate in California right now?', f'Freddie Mac reports one average for the whole country: {RATE:.2f}% for a 30 year fixed loan, week of {RATE_DAY}. California quotes are usually close to it. Get three quotes on the same day to see your real number.'),
   ('Should I wait for rates to drop before I buy?', f'Nobody knows where rates go next, so decide on the payment you can live with today. On a {usd(500000)} loan, one full point lower saves about {usd(pay(500000) - pay(500000, RATE - 1))} a month. If rates fall later, you can look at refinancing.'),
   ('When should I lock my rate?', 'Most buyers lock once their offer is accepted, for 30 to 45 days. Ask the lender what the lock costs, what happens if closing runs late, and if you can get a lower rate when the market drops.'),
   ('Why is my quote higher than the average?', 'The average is for a borrower with good credit and a solid down payment. A lower score, a small down payment, a condo or a loan over the county limit can all add to the rate.')],
  more=[('/calculator', 'Mortgage calculator'), ('/insights/socal-mortgage-rate-history', 'Rate history'), ('/insights/income-needed-to-buy-a-house-los-angeles-orange-county', 'Income you need to buy')], src=[FM]),
 'services': dict(
  h='How working with me goes',
  lead='I help people buy, sell, or do both at once in LA County and Orange County. You work with me from the first call to the keys. The first call is 15 minutes and you do not sign anything to have it.',
  table=(['If you are', 'Start with', 'Plan on'], [['Buying your first home', 'A pre-approval', '2 to 6 months'], ['Selling', 'A home value report', '2 to 4 weeks to get ready, then about 2 to 3 months'], ['Doing both', 'What you keep from the sale', '3 to 6 months'], ['Buying a rental', 'The rent and the real costs', 'It depends on the deal']]),
  note='These are planning numbers. Your dates depend on the home, the loan and the other side.',
  faq=[
   ('Can I sell my house and buy another one at the same time?', 'Yes. The usual ways are to buy first with a short loan, to sell first and rent the home back for a few weeks, or to line up both closings. We start with what you keep from the sale, because that tells us which one works.'),
   ('How much does a real estate agent cost in California?', 'There is no set price. The average is about 5.08% of the sale price for both agents together, and it is always negotiable. You see my number in writing before you sign.'),
   ('Do buyers pay their own agent?', 'You sign an agreement that says what your agent earns. You can ask the seller to pay some or all of it as part of your offer, and many do. I tell you the number before we tour a home.'),
   ('Which cities do you work in?', 'Downey, Whittier, Pico Rivera, Norwalk, Cerritos, La Mirada, Bellflower, Lakewood, Montebello, Long Beach and La Habra most often, plus the rest of LA County and Orange County.')],
  more=[('/service-areas', 'All cities'), ('/case-studies/', 'Real closings with numbers'), ('/seller-net', 'What you keep from a sale')], src=[CLV]),
 'service-areas': dict(
  h='Where homes cost less right now',
  lead=f'Of the cities I track that had at least 50 sales in November, {_LOW[0][1]} has the lowest median sale price at {usd(_LOW[0][0])}, then {_LOW[1][1]} at {usd(_LOW[1][0])}. Homes go under contract fastest in {_FAST[0][1]}, {_FAST[1][1]} and {_FAST[2][1]}.',
  table=(['City', 'Median sale', 'Median days to sell'], [[n, usd(p), str(d)] for p, n, d, _ in _LOW]),
  note='Redfin, all home types, three months ending November 2026. A median mixes condos and houses, so open the city page for prices by home size.',
  faq=[
   ('What is the cheapest city to buy a house near Downey?', f'{_LOW[0][1]}, at a median of {usd(_LOW[0][0])}, then {_LOW[1][1]} at {usd(_LOW[1][0])}. Downey itself is {usd(next(x[0] for x in _C if x[3] == "downey"))}. These are for all home types in the three months ending November 2026.'),
   ('Do you help buyers and sellers in Orange County too?', 'Yes. My license covers all of California. I spend most of my time in southeast LA County and north Orange County, and I will tell you if a city is too far for me to do a good job.'),
   ('How do I pick between two cities?', 'Compare the price of the same size home, the drive you would do every day, the tax rate for the address and how long homes take to sell. Then visit both on a weeknight and on a Saturday.')],
  more=[('/insights/home-prices-by-city-southeast-la-orange-county', 'Home prices in 34 cities'), ('/insights/best-socal-cities-to-buy-2026', 'Best cities to buy in'), ('/insights/downey-vs-norwalk-where-to-buy', 'Downey vs Norwalk')], src=[REDF]),
 'checklist': dict(
  h='What first-time buyers ask before they start',
  lead='You can buy with 3% to 3.5% down, plus closing costs. You do not need perfect credit. You do need steady income, proof of your savings and a pre-approval before you tour.',
  table=(['Loan', 'Lowest down payment', 'Credit score'], [['FHA', '3.5%', '580 or higher'], ['FHA with a lower score', '10%', '500 to 579'], ['Conventional', '3%', 'Set by the lender, often 620'], ['VA, if you served', '0%', 'Set by the lender, often 620']]),
  note='Lenders can ask for more than the program does. A higher score usually gets a lower rate.',
  faq=[
   ('How much money do I need to buy my first home in LA County?', f'Plan on 3.5% down plus about 2% to 3% for closing costs. On a {usd(650000)} home that is about {usd(650000 * .055)} to {usd(650000 * .065)}. A down payment program or a seller credit can lower it.'),
   ('How long does it take to buy a first home?', 'Most people take two to six months from the first call to the keys. Getting the letter takes about a week, finding the home takes the longest, and escrow is usually 30 to 45 days.'),
   ('What should I do first?', 'Check your credit for free, stop opening new accounts and put your pay stubs, W-2s and bank statements in one folder. Then get pre-approved before you look at homes.')],
  more=[('/pre-approval', 'How pre-approval works'), ('/insights/down-payment-assistance-california', 'Down payment programs'), ('/calculator', 'Mortgage calculator'), ('/insights/la-county-closing-costs-2026', 'Closing costs, line by line')], src=[FHA, VA]),
})
CSS = '''<style>.ca{padding:72px 22px;background:transparent}.ca-in{max-width:820px;margin:0 auto}.ca h2{font-size:clamp(28px,4.4vw,40px);line-height:1.12;letter-spacing:-.03em;font-weight:600;margin:0 0 16px}.ca p{font-size:17px;line-height:1.6;margin:0}.ca-card{background:#fff;border-radius:22px;padding:26px;margin-top:26px;box-shadow:0 1px 2px rgba(30,25,15,.05),0 10px 30px rgba(30,25,15,.06)}.ca table{width:100%;border-collapse:collapse;font-size:16px;line-height:1.4}.ca th,.ca td{text-align:left;padding:13px 10px;border-bottom:1px solid #e9e5de;vertical-align:top}.ca tr:last-child td{border-bottom:0}.ca td:first-child{font-weight:600}.ca .ca-note{font-size:14px;margin-top:14px;opacity:.75}.ca h3{font-size:20px;line-height:1.3;letter-spacing:-.015em;font-weight:600;margin:0 0 8px}.ca-q+.ca-q{margin-top:26px;padding-top:26px;border-top:1px solid #e9e5de}.ca-more{display:flex;flex-wrap:wrap;gap:10px;margin-top:26px}.ca-more a{background:#fff;border-radius:999px;padding:12px 18px;font-size:15px;font-weight:500;color:inherit;text-decoration:none;box-shadow:0 1px 2px rgba(30,25,15,.08)}.ca-more a:hover{text-decoration:underline}.ca .ca-src{font-size:14px;margin-top:24px}.ca .ca-q a{color:inherit;font-weight:500;text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:3px}.ca .ca-src a{color:inherit;text-decoration:underline;text-underline-offset:3px}@media(max-width:640px){.ca{padding:52px 18px}.ca-card{padding:20px 16px}.ca table{font-size:14px}.ca th,.ca td{padding:11px 6px}}</style>'''
e = lambda s: html.escape(s, quote=False)
def links(b):   # an answer may hold <a> links; everything else is escaped
    return ''.join(x if re.fullmatch(r'<a href="[^"<>]*">|</a>', x) else e(x) for x in re.split(r'(<a href="[^"<>]*">|</a>)', b))
def block(d):
    hd, rows = d['table']
    t = '<table><thead><tr>' + ''.join(f'<th scope="col">{e(x)}</th>' for x in hd) + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<td>{e(c)}</td>' for c in r) + '</tr>' for r in rows) + '</tbody></table>'
    q = ''.join(f'<div class="ca-q"><h3>{e(a)}</h3><p>{links(b)}</p></div>' for a, b in d['faq'])
    ld = {'@context': 'https://schema.org', '@type': 'FAQPage', 'dateModified': '2026-12-15', 'mainEntity': [{'@type': 'Question', 'name': a, 'acceptedAnswer': {'@type': 'Answer', 'text': b}} for a, b in d['faq']]}
    return (f'<!-- calc-answers:start (seo-engine/tools/build_calc_answers.py) -->\n{CSS}\n<section class="ca" aria-labelledby="ca-h"><div class="ca-in">\n<h2 id="ca-h">{e(d["h"])}</h2>\n<p>{e(d["lead"])}</p>\n'
            f'<div class="ca-card">{t}<p class="ca-note">{e(d["note"])}</p></div>\n<div class="ca-card">{q}</div>\n'
            f'<div class="ca-more">{"".join(A(u, e(n)) for u, n in d["more"])}</div>\n<p class="ca-src">Updated December 2026. Sources: ' + ', '.join(f'<a href="{u}" target="_blank" rel="noopener">{e(n)}</a>' for n, u in d['src'])
            + '.</p>\n</div></section>\n<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>\n<!-- calc-answers:end -->\n')
if __name__ == '__main__':
    for n, d in PAGES.items():
        f = PUB / f'{n}.html'; s = f.read_text()
        s = re.sub(r'<!-- calc-answers:start.*?<!-- calc-answers:end -->\n', '', s, flags=re.S)
        at = [m.start() for m in re.finditer(r'<!-- =+ (?:CTA|LIVE REVIEWS)', s)] or [m.start() for m in re.finditer(r'<section class="(?:cta-section|rates-cta|sa-dir)', s)]
        assert at, n
        s = s[:at[0]] + block(d) + s[at[0]:]
        f.write_text(s); print(n, 'ok')
