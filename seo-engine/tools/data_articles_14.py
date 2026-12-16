#!/usr/bin/env python3
"""Transfer tax by city, and city reports before a sale (2026-12-15). Read that day:
LA County Registrar-Recorder rate page (Los Angeles rates from 7/1/26), LA Office of Finance ULA page, CaliforniaCityFinance.com rate table (Dec 2025: all 34 Orange County cities are $1.10), IRS Pub 523.
City reports: LADBS ($70.85), Long Beach garage program page, South Gate FY 2026 fee schedule ($77), Huntington Park code 8-17, Newport Beach RBR page, and four escrow/title lists. None of Jesse's farm cities but Long Beach is on any of the four.
Check each July: Los Angeles moves its ULA lines, cities move fees."""
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def T(rows): return '<table>\n' + '\n'.join('<tr>' + ''.join(f'<{"th" if n == 0 else "td"}>{c}</{"th" if n == 0 else "td"}>' for c in x) + '</tr>' for n, x in enumerate(rows)) + '\n</table>'
a = lambda u, t: f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
def out(slug, **k): json.dump(dict(slug=slug, published='2026-12-15', **k), open(f'{R}/drafts/{slug}.json', 'w'), ensure_ascii=False, indent=1)
REC = 'https://www.lavote.gov/home/recorder/property-document-recording/documentary-transfer-taxes/general-info'; ULA = 'https://finance.lacity.gov/faq/measure-ula'; CF = 'http://www.californiacityfinance.com/PropTransfTaxRates.pdf'; P523 = 'https://www.irs.gov/publications/p523'
SM = 'https://smcacre.gov/county-clerk-recorder/documentary-transfer-tax'; SON = 'https://sonomacounty.gov/administrative-support-and-fiscal-services/clerk-recorder-assessor/clerk-recorder/recorder-services/documentary-transfer-tax'
m = lambda rate: [f'${round(p * rate / 1000):,}' for p in (500000, 900000, 1500000)]
m2 = lambda c: [f'${round(p * c / 1000):,}' for p in (500000, 900000)]
body = f"""
<p>In most cities here it's $1.10 for every $1,000 of the sale price. On a $900,000 house that's $990. Only five cities in LA County add their own tax on top, and no city in Orange County does.</p>
<p>The five are Los Angeles, Culver City, Santa Monica, Pomona, and Redondo Beach. If you're selling in <a href="/neighborhoods/downey">Downey</a>, <a href="/neighborhoods/whittier">Whittier</a>, or <a href="/neighborhoods/long-beach">Long Beach</a>, you only pay the county rate.</p>
<h2>How much is the transfer tax in each city?</h2>
{T([['City', 'Per $1,000', 'On $500,000', 'On $900,000'],
 ['Every Orange County city', '$1.10'] + m2(1.10), ['Downey, Whittier, Norwalk, Cerritos, Lakewood, Long Beach and 77 more in LA County', '$1.10'] + m2(1.10),
 ['Pomona', '$3.30'] + m2(3.30), ['Redondo Beach', '$3.30'] + m2(3.30), ['Santa Monica, under $5 million', '$4.10'] + m2(4.10), ['Culver City, under $1.5 million', '$5.60'] + m2(5.60), ['Los Angeles, up to $5.4 million', '$5.60'] + m2(5.60)])}
<p>Those are totals, with the county's $1.10 already in. The rates come from the {a(REC, 'LA County Recorder')} and a {a(CF, 'statewide list of city rates')}. Areas that aren't in any city, like parts of East Whittier, pay the county rate too.</p>
<p>The tax goes by the city the house is really in, not the one on the mail. A lot of homes with a Whittier or a Torrance address sit outside the city line. Your escrow officer checks that.</p>
<h2>What is the LA mansion tax in 2026?</h2>
<p>It's an extra tax on sales above $5.4 million inside the city of Los Angeles. People call it Measure ULA. Since July 1, 2026, it works like this:</p>
{T([['Sale price in the city of Los Angeles', 'Extra tax'], ['$5.4 million or less', 'None'], ['Over $5.4 million, under $10.9 million', '4% of the whole price'], ['$10.9 million or more', '5.5% of the whole price']])}
<p>It's on the whole price, not only the part above the line. So a sale at $5.5 million owes $220,000, and a sale at $5.4 million owes nothing extra. The city {a(ULA, 'moves those lines every July')}. It doesn't touch homes in Downey, Long Beach, or any other city.</p>
<h2>How do you figure it out yourself?</h2>
<p>Take the price and divide by 1,000. Then multiply by the number in the table. A Downey house at $874,000 is 874 times $1.10, or about $961. The same house inside the city of Los Angeles is 874 times $5.60, or about $4,894. That's $3,933 more for being on the other side of a city line.</p>
<p>The county really charges 55 cents for each $500, and it rounds up. So your bill can be off by a few cents from this math. If the buyer takes over your loan, that part usually doesn't count toward the county tax.</p>
<h2>When do you pay it?</h2>
<p>You don't write a check. Escrow takes it out of the sale money on closing day and sends it in with the deed. You'll see it on your estimated closing statement a week or two before, on a line that says county transfer tax, and city transfer tax if you have one. Look for it. If you're selling in Norwalk and there's a city tax on there, somebody used the wrong city.</p>
<h2>Who pays the transfer tax, the buyer or the seller?</h2>
<p>Here, the seller usually does. That's custom, not law. The contract says who pays, so it can be part of the deal. When a house has sat for a while, a buyer can ask for it and get it. When there are five offers, don't bother asking.</p>
<h2>When do you not owe it?</h2>
<ul>
<li><strong>A gift or an inheritance.</strong> No sale, no tax. If the person getting the house takes over a loan, ask first, because that part can count.</li>
<li><strong>Moving your house into your own living trust.</strong> You still own it, so nothing is owed.</li>
<li><strong>A divorce.</strong> Splitting the house between spouses is exempt.</li>
</ul>
<p>You have to write the reason on the deed, or the recorder will send it back. These are {a(SM, 'state code sections')}, so they work the same in every county. Skipping this tax doesn't mean you skip a property tax change. That's a different rule, and I cover it in <a href="/insights/property-tax-when-you-buy-sell-or-inherit-los-angeles-county">property tax when you buy, sell or inherit</a>.</p>
<h2>Can you write it off?</h2>
<p>Not the way you write off property tax. But it isn't lost. The IRS lets a {a(P523, 'seller count it as a selling cost')}, which lowers your gain. A buyer who pays it adds it to what the house cost them. Your tax person will ask for the closing statement, so keep it.</p>
<p>The transfer tax is a small line next to commission. If you want to see all of it together, run your price through my <a href="/seller-net">net sheet</a>, or read <a href="/insights/cost-to-sell-a-house-in-downey">what it costs to sell in Downey</a>.</p>
"""
out('transfer-tax-by-city-los-angeles-orange-county', title='Transfer Tax by City: LA and Orange County, 2026', h1='Transfer tax <i>by city</i>',
 description='Most LA and Orange County cities charge $1.10 per $1,000. Five charge more. See every rate for 2026, the LA mansion tax, who pays and when you owe nothing.', category='Selling', keyword='transfer tax by city los angeles county',
 lede='Five cities charge extra. Yours probably isn’t one of them.', city='downey',
 tldr=['Most cities here pay $1.10 for every $1,000 of the price. On $900,000 that is $990.', 'Los Angeles, Culver City, Santa Monica, Pomona and Redondo Beach add their own tax. No Orange County city does.', 'The seller usually pays, but the contract decides.'],
 body_html=body, faq=[
  dict(q='Does Downey have a city transfer tax?', a='No. A Downey sale pays only the county rate, $1.10 for every $1,000. On a $900,000 house that is $990.'),
  dict(q='Does Long Beach have a city transfer tax?', a='No. Long Beach pays the county rate, $1.10 for every $1,000 of the price. The extra city tax people hear about is in the city of Los Angeles.'),
  dict(q='How much is the transfer tax in the city of Los Angeles?', a='$5.60 for every $1,000, counting the county part. On a $900,000 sale that is $5,040. Sales over $5.4 million owe another 4%, and sales at $10.9 million or more owe 5.5%.'),
  dict(q='Does Orange County have a mansion tax?', a='No. Every city in Orange County pays $1.10 for every $1,000, at any price.')],
 cta=dict(h='Want the whole list of costs for your house?', p='Send me the address. I will put every line on one page, with what you would walk away with.', href='/seller-net', label='See my net'),
 sources=[dict(label='LA County Registrar-Recorder: documentary transfer tax', url=REC), dict(label='City of Los Angeles Office of Finance: Measure ULA', url=ULA), dict(label='California City Finance: transfer tax rates by city', url=CF), dict(label='IRS Publication 523: selling your home', url=P523), dict(label='San Mateo County: transfer tax exemptions', url=SM), dict(label='Sonoma County: transfers to a living trust', url=SON)])

LB = 'https://www.longbeach.gov/lbcd/enforcement/garage/'; RPR = 'https://dbs.lacity.gov/services/zoning/residential-property-report'; HP = 'https://ecode360.com/45818597'; NB = 'https://www.newportbeachca.gov/government/departments/community-development/building-division/residential-building-records-rbr/rbr-information'
SG = 'https://www.cityofsouthgate.org/files/sharedassets/public/v/1/government/departments/administrative-services/budgets-amp-financial-transparency/documents/master_fee_schedule-fy-2026-for-publishing.pdf'; PK = 'https://pickfordescrow.com/wp-content/uploads/2025/06/CityInspectionReports05.2025.pdf'
body = f"""
<p>Most of them don't. <a href="/neighborhoods/downey">Downey</a>, <a href="/neighborhoods/whittier">Whittier</a>, <a href="/neighborhoods/norwalk">Norwalk</a>, <a href="/neighborhoods/cerritos">Cerritos</a>, <a href="/neighborhoods/lakewood">Lakewood</a>, <a href="/neighborhoods/bellflower">Bellflower</a>, <a href="/neighborhoods/pico-rivera">Pico Rivera</a>, <a href="/neighborhoods/la-mirada">La Mirada</a>, <a href="/neighborhoods/montebello">Montebello</a>, and <a href="/neighborhoods/la-habra">La Habra</a> aren't on any of the four city lists I checked, the ones escrow and title companies work from.</p>
<p>But drive ten minutes and it changes. South Gate, Lynwood, Huntington Park, and Hawaiian Gardens all want a city report first. So does part of Long Beach. If you find out in the last week of escrow, you close late.</p>
<h2>Which cities near Downey ask for a report?</h2>
{T([['City', 'What they want', 'Does someone come out?'],
 ['South Gate', 'Pre-sale inspection report. The city’s 2026 fee is $77', 'Yes'], ['Huntington Park', 'Pre-sale inspection report. It’s in the city code', 'Yes'], ['Lynwood', 'Pre-sale report', 'Yes, outside only'], ['Hawaiian Gardens', 'Pre-sale inspection', 'Yes'], ['Maywood', 'Pre-sale inspection', 'Yes'], ['Bell', 'Pre-sale report', 'Call the city'], ['Cudahy', 'Pre-sale report', 'Call the city'], ['Compton', 'Pre-sale inspection', 'Yes'], ['Long Beach', 'Garage report, only in the parking impacted area', 'Yes'], ['Signal Hill', 'Inspection, only for 4 units or more', 'Yes'], ['City of Los Angeles', 'Residential property report, also called a 9A. $70.85', 'No']])}
<p>The fees and rules I could confirm came from the cities: {a(SG, 'South Gate')}, {a(HP, 'Huntington Park')}, {a(LB, 'Long Beach')}, and {a(RPR, 'Los Angeles')}. The rest come from {a(PK, 'an escrow company’s list from May 2025')}. Cities change these, so call before you count on it.</p>
<h2>How does the Long Beach garage report work?</h2>
<p>Parts of Long Beach are so short on parking that the city checks your garage before you sell. They want to see that the parking you're supposed to have is still there. A garage turned into a bedroom is what they're looking for.</p>
<p>It only counts if you're in the area the city calls parking impacted. If you are, you call Code Enforcement at (562) 570-2633 to set it up, and the report can take five business days. Miss the appointment and it's a $220 fee. Condos and townhomes with shared parking skip the visit, but they still need a certificate that says so.</p>
<h2>What about Orange County?</h2>
<p>Almost none. Laguna Beach has a property report. Newport Beach used to require one, and now {a(NB, 'it’s your choice')}. Anaheim, Santa Ana, Garden Grove, and Fullerton aren't on the lists I checked.</p>
<h2>What happens if the city finds something?</h2>
<p>The report lists what doesn't match the permits. The usual ones are a garage turned into a room, a patio that got closed in, or an addition with no permit. You can fix it, or you can sell with the buyer knowing about it and agreeing in writing to take care of it. Some cities give the buyer a set time to do that.</p>
<p>Order it before you list, not after you have an offer. Then you find out when you still have time, and the buyer doesn't find out first.</p>
<h2>How long does it take, and how long is it good for?</h2>
<p>Plan on one to three weeks. The city has to set the visit, someone comes out, and then they write it up. South Gate sells a rush report, but its fee list has it at $600, so waiting until the end gets expensive.</p>
<p>The reports run out. Some lists say six months and some say a year, and it depends on the city. If your house sat and you took it off the market, check the date before you list again.</p>
<h2>Should you check your permits if your city doesn't ask?</h2>
<p>Yes, and it's the part sellers skip. In Downey or Whittier nobody from the city comes out, but the buyer's agent, the appraiser, and the home inspector all compare the house to the county record. If the record says two bathrooms and you have three, they'll ask about it in escrow.</p>
<p>So ask the building counter for your permit history before you list. If something's missing, you have choices. You can get it permitted, you can price for it, or you can tell buyers up front. California makes sellers disclose what they know either way. If it's a back unit, start with <a href="/insights/adu-rules-downey-ca">the ADU rules in Downey</a>.</p>
<h2>What do you need in every city?</h2>
<p>Even where there's no report, state law still applies. You need working smoke alarms and carbon monoxide alarms, and the water heater has to be strapped. Expect the buyer's appraiser to look. I walk through it with you before photos, and it's on my <a href="/seller-checklist">seller checklist</a>.</p>
<p>Thinking about dates? Here's <a href="/insights/selling-a-house-in-downey-timeline">how long a sale takes in Downey</a>, week by week.</p>
"""
out('city-inspection-before-selling-a-house-los-angeles-county', title='Pre-Sale Inspections: LA County Cities That Want One', h1='Does your city <i>inspect before you sell?</i>',
 description='Downey, Whittier and Norwalk do not ask for a city report before a sale. South Gate, Lynwood, Huntington Park and parts of Long Beach do. See the list.', category='Selling', keyword='pre-sale inspection los angeles county cities',
 lede='Most cities around Downey don’t. A few do, and it can hold up your closing.', city='downey',
 tldr=['Downey, Whittier, Norwalk, Cerritos and Lakewood are not on the lists escrow companies use.', 'South Gate, Lynwood, Huntington Park, Hawaiian Gardens, Maywood and Compton want a report before you sell.', 'Long Beach checks the garage, but only in some areas. Los Angeles wants a $70.85 report with no visit.'],
 body_html=body, faq=[
  dict(q='Does Downey require a city inspection before selling a house?', a='Not that I can find. Downey is not on any of the four city report lists I checked in December 2026. You still need smoke alarms, carbon monoxide alarms and a strapped water heater.'),
  dict(q='Does Long Beach require an inspection to sell a house?', a='Only in the part of the city called the parking impacted area. There, the city checks that your garage and parking are still there. Call Code Enforcement at (562) 570-2633 to ask about your address.'),
  dict(q='How much is the 9A report in Los Angeles?', a='$70.85. It is a records report, so nobody comes to the house. It is for homes inside the city of Los Angeles.'),
  dict(q='Does the city inspection replace a home inspection?', a='No. The city looks at permits and zoning. A home inspector looks at the roof, the plumbing and the rest of the house. Buyers still get their own.')],
 cta=dict(h='Not sure what your city wants?', p='Send me the address. I will check the rule for your city and tell you what to order before we list.', href='/valuation', label='Ask about my house'),
 sources=[dict(label='City of Long Beach: garage resale program', url=LB), dict(label='City of South Gate: 2026 fee schedule', url=SG), dict(label='Huntington Park code: pre-sale inspection report', url=HP), dict(label='City of Los Angeles: residential property report', url=RPR), dict(label='City of Newport Beach: building records report', url=NB), dict(label='Pickford Escrow: city report list, May 2025', url=PK)])
