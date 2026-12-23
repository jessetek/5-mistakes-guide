#!/usr/bin/env python3
"""Articles whose numbers are worked out from data files, so a refresh is: update the data, run this.
Data: seo-engine/data/zillow-cities.json (Zillow ZHVI csv files). Writes the draft json, then run engine.py build on each.
Every payment here uses the constants below. Change RATE and RATE_WK when Freddie Mac moves."""
import json,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_Z=json.load(open(os.environ.get('ZILLOW_CITIES',R+'/data/zillow-cities.json'))); Z=_Z['cities']; MON,YR=_Z['month'].split()   # @MON@ in the text = that month
PUB=os.path.join(os.path.dirname(R),'public')
RATE=float(os.environ.get('RATE',7.15)); RATE_WK=os.environ.get('RATE_WK','December 17, 2026'); TAX=.012; INS=150   # TAX and INS are my planning estimates, and the pages say so
i=RATE/1200; F=i*(1+i)**360/((1+i)**360-1)
m=lambda v:f'${v:,.0f}'
k=lambda v:(f'${v/1e6:.2f}M' if v>=999500 else f'${round(v/1000):,}K')
h=lambda v:m(round(v/100)*100)      # nearest hundred
th=lambda v:m(round(v/1000)*1000)   # nearest thousand
slug=lambda c:c.lower().replace(' ','-')
def link(c):
    return f'<a href="/neighborhoods/{slug(c)}">{c}</a>' if os.path.exists(f'{PUB}/neighborhoods/{slug(c)}.html') else c
def T(rows): return '<table>\n'+'\n'.join('<tr>'+''.join(f'<{"th" if n==0 else "td"}>{c}</{"th" if n==0 else "td"}>' for c in r)+'</tr>' for n,r in enumerate(rows))+'\n</table>'
pay20=lambda p:p*.8*F+p*TAX/12+INS
inc=lambda mo,dti:mo/dti*12
ZS=dict(label='Zillow Research: home values by city, @MON@',url='https://www.zillow.com/research/data/')
FM=dict(label=f'Freddie Mac: average mortgage rates, week of {RATE_WK}',url='https://www.freddiemac.com/pmms')
ACS=dict(label='U.S. Census Bureau: American Community Survey, 2020 to 2024',url='https://data.census.gov/')
def RF(n,c,i): return dict(label=f'Redfin: {c} housing market, three months ending October 2026',url=f'https://www.redfin.com/city/{i}/CA/{"-".join(c.split())}/housing-market')
def out(d):
    # The live drafts carry hand edits this script does not have. Never write over them: run zillow_articles.py, which merges.
    s=json.dumps(d,ensure_ascii=False,indent=1).replace('@MON@',f'{MON} {YR}').replace('@MON-10@',f'{MON} {int(YR)-10}').replace('@MON-5@',f'{MON} {int(YR)-5}')
    o=os.environ.get('DRAFTS_OUT'); assert o or '--overwrite' in __import__('sys').argv,'set DRAFTS_OUT or pass --overwrite'
    open(f'{o or R+"/drafts"}/{d["slug"]}.json','w').write(s); print(d['slug'])
LA=sorted([c for c in Z if Z[c]['county'][0]=='L'],key=lambda c:Z[c]['all']); OC=sorted([c for c in Z if Z[c]['county'][0]=='O'],key=lambda c:Z[c]['all'])
pc=lambda c:(Z[c]['all']/Z[c]['all_yr']-1)*100

FARM=['Pico Rivera','Norwalk','Bellflower','Whittier','Montebello','Long Beach','Lakewood','Downey','La Mirada','La Habra','Cerritos']
# 1. Home prices by city -------------------------------------------------------------
rows=lambda L:[['City','Typical home','3 bed','4 bed','In a year']]+[[link(c),k(Z[c]['all']),k(Z[c]['b3']),k(Z[c]['b4']),f'{pc(c):+.1f}%'] for c in L]
top=sorted(Z,key=pc,reverse=True); low3=sorted(Z,key=lambda c:Z[c]['b3'])
u700=[c for c in LA+OC if Z[c]['all']<700000]
out(dict(slug='home-prices-by-city-southeast-la-orange-county',
 title='Home Prices by City: Southeast LA and Orange County (2026)',h1='Home prices in 34 cities, <i>side by side</i>.',
 description=f'Typical home prices in 34 cities across Southeast LA and North Orange County, from {k(Z[LA[0]]["all"])} in {LA[0]} to {k(Z["La Habra Heights"]["all"])} in La Habra Heights. @MON@ data.',
 category='Market Update',keyword='home prices by city',
 lede='One table for Southeast LA, one for North Orange County. Sorted from the lowest price to the highest, so you can see what your budget buys.',
 tldr=[f'{LA[0]}, {LA[1]} and {LA[2]} have the lowest typical prices, at about {k(Z[LA[0]]["all"])} to {k(Z[LA[2]]["all"])}.',
  f'In the cities I work in most, Pico Rivera ({k(Z["Pico Rivera"]["all"])}) and Norwalk ({k(Z["Norwalk"]["all"])}) cost the least. Cerritos ({k(Z["Cerritos"]["all"])}) costs the most.',
  f'Stanton ({k(Z["Stanton"]["all"])}) and Santa Ana ({k(Z["Santa Ana"]["all"])}) are the lowest priced on the Orange County side.',
  f'Prices rose in all 34 cities over the last year. {top[0]} rose the most, about {pc(top[0]):.1f}%.',
  'These are Zillow typical values for @MON@. Your street can be very different.'],
 body_html='\n'.join(['',
 f'<p>The lowest typical home price in Southeast LA is in {LA[0]}, at about {k(Z[LA[0]]["all"])}. The highest on this list is La Habra Heights, at about {k(Z["La Habra Heights"]["all"])}. Most cities around <a href="/neighborhoods/downey">Downey</a> land between $750K and $900K.</p>',
 '<p>Buyers ask me some version of this every week: "What does that cost over there?" So I put every city I get asked about in one place. The numbers are Zillow typical values for @MON@. They cover houses, condos and townhomes together, except where a column says how many bedrooms.</p>',
 '<h2>What do homes cost in Southeast LA cities?</h2>',T(rows(LA)),
 '<h2>What do homes cost in North Orange County cities?</h2>',T(rows(OC)),
 '<h2>Where can you still buy for under $700,000?</h2>',
 f'<p>The typical home is under $700,000 in {len(u700)} of these cities: {", ".join(u700[:-1])} and {u700[-1]}. Signal Hill is a special case. It has a lot of condos, so the typical price looks low, but a typical house there is about {k(Z["Signal Hill"]["house"])}.</p>',
 f'<p>If you want a three bedroom, look at {low3[0]} ({k(Z[low3[0]]["b3"])}), {low3[1]} ({k(Z[low3[1]]["b3"])}) and {low3[2]} ({k(Z[low3[2]]["b3"])}) first.</p>',
 '<h2>How much more is the next city over?</h2>',
 '<p>This is where the table earns its keep. Two cities that share a border can be very far apart on the same size home. These are three bedroom prices.</p>',
 T([['Compare','Lower','Higher','Difference']]+[[f'{a} and {b}',k(Z[a]['b3']),k(Z[b]['b3']),th(Z[b]['b3']-Z[a]['b3'])] for a,b in (('Norwalk','Cerritos'),('Pico Rivera','Downey'),('Norwalk','Downey'),('Bellflower','Lakewood'),('Pico Rivera','Montebello'),('Whittier','La Mirada'),('La Habra','Brea'))]),
 '<p>I wrote full guides on a few of these: <a href="/insights/downey-vs-norwalk-where-to-buy">Downey or Norwalk</a>, <a href="/insights/whittier-vs-la-mirada-where-to-buy">Whittier or La Mirada</a>, <a href="/insights/bellflower-vs-lakewood-where-to-buy">Bellflower or Lakewood</a>, and <a href="/insights/pico-rivera-vs-montebello-where-to-buy">Pico Rivera or Montebello</a>.</p>',
 '<h2>Where did prices go up the most?</h2>',
 f'<p>{top[0]} rose about {pc(top[0]):.1f}% in a year, then {top[1]} at {pc(top[1]):.1f}% and {top[2]} at {pc(top[2]):.1f}%. {top[-1]} barely moved, at {pc(top[-1]):.1f}%. A city that went up fast last year does not have to do it again, so I would not pick one for that reason.</p>',
 '<h2>How much have prices gone up in ten years?</h2>',
 f'<p>In Downey, the typical home went from about {k(Z["Downey"]["all_2016"])} in @MON-10@ to {k(Z["Downey"]["all"])} in @MON@. Here are the cities I work in most.</p>',
 T([['City','2016','2021','2026','Ten years']]+[[link(c),k(Z[c]['all_2016']),k(Z[c]['all_2021']),k(Z[c]['all']),f'+{(Z[c]["all"]/Z[c]["all_2016"]-1)*100:.0f}%'] for c in FARM]),
 '<p>Look at the middle column too. Much of the jump came before @MON-5@, when rates were low. The last five years were slower.</p>',
 '<h2>Which cities sell the fastest?</h2>',
 '<p>Redfin tracks how long homes sit before they sell. For the three months ending October 2026, the median was 31 days in Cerritos, 35 in Lakewood, 37 in Norwalk and 38 in Downey. Montebello was the slowest of the cities I follow, at 58 days. Slower cities give a buyer more room to ask for repairs or closing costs.</p>',
 '<h2>Why is my Redfin or Zillow number different?</h2>',
 '<p>Because they measure different things. Zillow estimates the value of every home in the city, sold or not. Redfin shows the middle price of the homes that sold. In a small city, a few big sales can move the Redfin number by $50,000 in a month.</p>',
 '<p>Neither one has been inside your house. If you own here and want a real number, I do <a href="/valuation">a home value report</a> by hand from the closest sales. If you are buying, see <a href="/insights/income-needed-to-buy-a-house-los-angeles-orange-county">how much income each price takes</a>.</p>']),
 faq=[dict(q='What is the cheapest city to buy a house in Southeast LA?',a=f'{LA[0]} has the lowest typical home price of the cities I track, about {m(Z[LA[0]]["all"])} in @MON@ on Zillow. {LA[1]} and {LA[2]} are next.'),
  dict(q='What is the average home price in Downey?',a=f'A typical Downey home is about {m(Z["Downey"]["all"])}, and a three bedroom is about {m(Z["Downey"]["b3"])} (Zillow, @MON@).'),
  dict(q='Which Orange County city has the lowest home prices near LA?',a=f'Of the 13 North Orange County cities here, Stanton has the lowest typical price at about {m(Z["Stanton"]["all"])}, then Santa Ana at about {m(Z["Santa Ana"]["all"])} and La Habra at about {m(Z["La Habra"]["all"])}.'),
  dict(q='Are home prices going up in Southeast LA?',a=f'Yes, slowly. All 21 LA County cities here were higher in @MON@ than a year before, and most rose between 1% and 3%.')],
 cta=dict(h='Not sure which city fits your budget?',p='Send me your budget and where you work. I will tell you which two or three cities I would look at first.',href='/zoom',label='Book my 15-min call'),sources=[ZS,dict(label='Redfin: housing market pages, three months ending October 2026',url='https://www.redfin.com/city/3268/CA/Cerritos/housing-market')]))
assert all(pc(c)>0 for c in Z),[c for c in Z if pc(c)<=0]
print('LA range',[(c,round(pc(c),1)) for c in LA])

# 2. Income needed -------------------------------------------------------------------
C=['Pico Rivera','Norwalk','Bellflower','Whittier','Montebello','Long Beach','Santa Ana','Lakewood','Downey','La Mirada','La Habra','Anaheim','Garden Grove','Fullerton','Cerritos']; C.sort(key=lambda c:Z[c]['all'])
def price(income,dti): return (income/12*dti-INS)/(.8*F+TAX/12)
D=Z['Downey']['all']; base=D*.965; fl=base*1.0175; mip=base*.0075/12; fha=fl*F+mip+D*TAX/12+INS
out(dict(slug='income-needed-to-buy-a-house-los-angeles-orange-county',
 title='Income Needed to Buy a House in LA and Orange County (2026)',h1='How much do you need to make <i>to buy a house here</i>?',
 description=f'Income needed to buy a typical home in 15 LA and Orange County cities at {RATE}%, from about {th(inc(pay20(Z[C[0]]["all"]),.45))} a year in {C[0]}. See what $100K, $150K and $200K buys.',
 category='Buyer Education',keyword='income needed to buy a house',
 lede='Real prices, a real rate, and the two rules lenders use. Find your city, then find your income.',
 tldr=[f'To buy a typical {C[0]} home with 20% down you need roughly {th(inc(pay20(Z[C[0]]["all"]),.45))} to {th(inc(pay20(Z[C[0]]["all"]),.36))} a year. In Downey it is {th(inc(pay20(D),.45))} to {th(inc(pay20(D),.36))}.',
  'The low number means 45% of your income goes to the home and nothing else. The high number is 36%, which is easier to live with.',
  f'On $150,000 a year, you can look at homes from about {th(price(150000,.36))} to {th(price(150000,.45))} with 20% down.',
  'Car payments, student loans and credit cards lower every number here. $500 a month in debt costs you about '+th(500/(.8*F+TAX/12))+' of house.',
  f'This uses {RATE}% for 30 years, the Freddie Mac average for the week of {RATE_WK}.'],
 body_html='\n'.join(['',
 f'<p>For a typical home in this area, plan on a household income of about {th(inc(pay20(Z[C[0]]["all"]),.45))} to {th(inc(pay20(D),.36))} a year with 20% down. Where you land depends on the city, your other debts and how much you put down.</p>',
 '<p>People are often surprised in both directions. Some have been renting for years and already qualify. Others are looking $150,000 over what a lender will approve. It is better to know before you fall for a house.</p>',
 '<h2>How much income do you need in each city?</h2>',
 T([['City','Typical home','Monthly cost','Income at 45%','Income at 36%']]+[[link(c),k(Z[c]['all']),m(round(pay20(Z[c]['all']),-1)),k(inc(pay20(Z[c]['all']),.45)),k(inc(pay20(Z[c]['all']),.36))] for c in C]),
 f'<p>The monthly cost is the loan payment with 20% down at {RATE}%, plus property tax and insurance. I used 1.2% of the price for tax and $150 a month for insurance. Those two are my estimates for planning. Your tax rate depends on the address, and insurance near the hills can be much more.</p>',
 '<h2>What can you afford on your income?</h2>',
 '<p>Here is the same math the other way. This is 20% down with no other monthly debt.</p>',
 T([['Household income','Comfortable, 36%','Stretch, 45%']]+[[m(x),th(price(x,.36)),th(price(x,.45))] for x in (100000,125000,150000,175000,200000,250000)]),
 '<p>If you have a $500 car payment, take about '+th(500/(.8*F+TAX/12))+' off either number. Paying off a car before you apply can do more for you than another year of saving.</p>',
 '<h2>Where do the 36% and 45% rules come from?</h2>',
 '<p>They are debt to income limits. Lenders add up your new house payment and your other monthly debts, and compare the total to your income before taxes.</p>',
 '<ul><li><strong>36%</strong> is the standard limit in Fannie Mae\'s rules when a person reviews your file.</li><li><strong>45%</strong> is as far as that goes, with strong credit and money left in the bank.</li><li><strong>50%</strong> is the top if Fannie Mae\'s computer approves you. It is allowed. I would not want you to live on it.</li><li><strong>43%</strong> is the basic total limit on an FHA loan reviewed by hand. It can go higher if the rest of your file is strong.</li></ul>',
 '<h2>How much income do you need with 3.5% down?</h2>',
 f'<p>More, because the loan is bigger and FHA adds mortgage insurance. Take the typical Downey home at {m(D)}. With 3.5% down, or {m(D*.035)}, the full monthly cost is about {m(round(fha,-1))}. At 43% of income, that takes about {th(inc(fha,.43))} a year. With 20% down, the same home takes about {th(inc(pay20(D),.43))}.</p>',
 f'<p>So a small down payment saves you cash today and costs you about {m(round(fha-pay20(D),-1))} a month. Sometimes that is the right trade. If cash is the thing holding you back, read <a href="/insights/down-payment-assistance-california">which down payment programs are open</a> before you decide.</p>',
 '<h2>What if you do not make enough yet?</h2>',
 '<ul><li><strong>Add a person.</strong> Two incomes on the loan count. A parent or a brother or sister can sometimes go on it too. Ask the lender what that means for them.</li><li><strong>Look one city over.</strong> '+f'A typical three bedroom is about {th(Z["Downey"]["b3"]-Z["Norwalk"]["b3"])} less in Norwalk than in Downey.</li><li><strong>Look at a duplex.</strong> A lender may count part of the rent from the other unit.</li><li><strong>Start with a condo.</strong> Remember to add the HOA fee to your monthly cost. It counts against you like any other debt.</li><li><strong>Pay off the smallest debt with the biggest payment.</strong> The payment is what hurts you, not the balance.</li></ul>',
 '<h2>One thing to do this week</h2>',
 '<p>Put your own price and down payment in my <a href="/calculator">mortgage calculator</a>, then <a href="/pre-approval">get a real pre-approval</a>. A lender will look at your pay, your debts and your credit and give you one number. To see prices in more places, use my <a href="/insights/home-prices-by-city-southeast-la-orange-county">price table for 34 cities</a>.</p>']),
 faq=[dict(q='How much do you need to make to buy a house in Downey?',a=f'About {th(inc(pay20(D),.45))} to {th(inc(pay20(D),.36))} a year for a typical home at {m(D)}, with 20% down, a {RATE}% rate and no other debt.'),
  dict(q='Can I buy a house in Los Angeles County making $100,000 a year?',a=f'Yes, but the price range is tight. With 20% down and no other debt, $100,000 a year supports a price of about {th(price(100000,.36))} to {th(price(100000,.45))}. In Southeast LA that is mostly condos and townhomes.'),
  dict(q='What house can I afford on $150,000 a year?',a=f'About {th(price(150000,.36))} to {th(price(150000,.45))} with 20% down at {RATE}%, if you have no car loan or other debt.'),
  dict(q='Do lenders use income before or after taxes?',a='Before taxes. That is why a payment that fits the lender\'s rule can still feel heavy. Check it against what lands in your bank account.')],
 cta=dict(h='Want me to run yours?',p='Tell me your income, your debts and the city. I will tell you honestly if it is time to shop or time to save.',href='/zoom',label='Book my 15-min call'),
 sources=[ZS,FM,dict(label='Fannie Mae Selling Guide: debt to income ratios',url='https://selling-guide.fanniemae.com/sel/b3-6-02/debt-income-ratios'),dict(label='HUD Handbook 4000.1: FHA ratios',url='https://www.hud.gov/hudclips/handbooks/housing'),dict(label='HUD Mortgagee Letter 2023-05: FHA mortgage insurance',url='https://www.hud.gov/sites/dfiles/OCHCO/documents/2023-05hsgml.pdf')]))

# 3 and 4. City against city -----------------------------------------------------------
pi=lambda p:p*.8*F
def cmp3(a,b,extra): 
    x,y=Z[a],Z[b]; d=lambda p,q:f'{th(q-p)} more' if q>p else f'{th(p-q)} less'
    return T([['Home',a,b,f'{b} is']]+[[n,k(x[c]),k(y[c]),d(x[c],y[c])] for n,c in (('2 bed','b2'),('3 bed','b3'),('4 bed','b4'),('All homes','all'))])
B,L=Z['Bellflower'],Z['Lakewood']
out(dict(slug='bellflower-vs-lakewood-where-to-buy',title='Bellflower vs Lakewood: Where Should You Buy in 2026?',h1='Bellflower vs Lakewood: <i>where should you buy</i>?',
 description=f'Bellflower vs Lakewood from a local realtor: a three bedroom costs about {th(L["b3"]-B["b3"])} more in Lakewood. Compare prices, payments, schools, trains and home types.',
 category='Buyer Education',keyword='bellflower vs lakewood',city='bellflower',
 lede='They share a border and a lot of buyers. One is mostly houses. The other gives you more ways in.',
 tldr=[f'Lakewood costs more. A typical three bedroom is about {k(L["b3"])}, against {k(B["b3"])} in Bellflower (Zillow, @MON@).',
  f'That is about {m(round(pi(L["b3"])-pi(B["b3"]),-1))} a month more at {RATE}% with 20% down.',
  'Lakewood is about 80% detached houses and 71% of homes are lived in by the owner. In Bellflower it is about 48% and 39%.',
  'Bellflower is better for a duplex or a lower first price. Lakewood is better for a house on a street of houses.',
  'Metro plans a light rail stop in Bellflower around 2035. None is planned in Lakewood.'],
 body_html='\n'.join(['',
 '<p>Buy in Bellflower if price comes first, or if you want a duplex that helps pay the loan. Buy in Lakewood if you want a detached house on a street of houses, and you can handle the higher payment.</p>',
 '<p>I help buyers in both. They sit side by side, and you can cross from one to the other without noticing. The homes and the prices are what change. Here is how I compare <a href="/neighborhoods/bellflower">Bellflower</a> and <a href="/neighborhoods/lakewood">Lakewood</a>.</p>',
 '<h2>Is Bellflower or Lakewood more expensive?</h2>',f'<p>Lakewood, at every size.</p>',cmp3('Bellflower','Lakewood',0),
 '<p>Those are Zillow typical values for @MON@, and the two bedroom row includes condos and townhomes. The gap shrinks as the house gets bigger. If you need four bedrooms, Lakewood costs you less extra than you would expect.</p>',
 '<p>Be careful with the monthly headlines in Bellflower. Only about 50 homes sell there in a month. Redfin had the median at about $822,000 through October and $774,000 through November. Homes did not lose $48,000 in a month. A different mix sold.</p>',
 '<h2>What is the difference in the monthly payment?</h2>',
 f'<p>On a typical three bedroom with 20% down at {RATE}%, principal and interest is about {m(round(pi(B["b3"])))} in Bellflower and {m(round(pi(L["b3"])))} in Lakewood. Taxes and insurance come on top. Try your own price in my <a href="/calculator">mortgage calculator</a>.</p>',
 '<h2>What kind of homes will you find?</h2>',
 T([['','Bellflower','Lakewood'],['Detached houses','47.7% of homes','79.6% of homes'],['Lived in by the owner','39.3%','71.4%'],['Typical year built','1966','1957'],['Size of the city','6.1 square miles','9.4 square miles']]),
 '<p>That table explains most of the difference. Lakewood was planned and built in one burst after the war, so you will see the same few floor plans again and again. It makes pricing easy to check. Many have been expanded, so ask for the permits before you write an offer.</p>',
 '<p>Bellflower is more mixed. There are houses, condos, townhomes and many two to four unit lots. If you are open to living in one unit and renting the other, start there. FHA lets you put 3.5% down on a duplex if you live in it.</p>',
 '<h2>How do the schools work?</h2>',
 '<p>Check the address, not the city name. Lakewood says four districts serve the city: ABC, Bellflower, Long Beach and Paramount Unified. Two homes a few streets apart can be in different ones. Bellflower lists Bellflower Unified as its district. Either way, confirm the school with the district before you remove your contingencies.</p>',
 '<h2>Which one is better for getting around?</h2>',
 '<p>Both are a short drive to the 91, the 605 and the 105. The big difference is in the future. Metro plans a Bellflower stop on the Southeast Gateway Line, a light rail from Slauson to Artesia, and expects to finish around 2035. It is still in design, and I would not pay extra for it today.</p>',
 '<h2>What about parks and errands?</h2>',
 '<p>Lakewood is strong here. It has big neighborhood parks like Mayfair, Bloomfield and Mae Boyar, city pools, and the shops around Lakewood Center. Bellflower has three staffed parks, Caruthers, Simms and Thompson, and Caruthers sits close to the San Gabriel River path.</p>',
 '<h2>Which one sells faster?</h2>',
 '<p>They are close. Redfin had the median at 35 days on the market in Lakewood and 40 in Bellflower for the three months ending October 2026. Zillow counted more than half of Lakewood sales over the asking price in September. Have your pre-approval done before you tour in either one.</p>',
 '<h2>Is there help for first-time buyers?</h2>',
 '<p>Bellflower lists a city loan of up to $50,000, but the price cap on the page is $476,900, so call before you count on it. Lakewood has no city loan for buyers. State programs work in both. I keep the list current in <a href="/insights/down-payment-assistance-california">which down payment programs are open</a>, and there is a guide for <a href="/first-time-buyer-bellflower">a first home in Bellflower</a> and <a href="/first-time-buyer-lakewood">a first home in Lakewood</a>.</p>',
 '<h2>So which one would I pick?</h2>',
 '<ul><li><strong>Pick Bellflower</strong> if you want the lower price, a duplex, or a condo to start with.</li><li><strong>Pick Lakewood</strong> if you want a detached house, big parks and an easy home to resell.</li><li><strong>Look at both</strong> if you need four bedrooms. The gap is smaller than you think.</li></ul>']),
 faq=[dict(q='Is Lakewood more expensive than Bellflower?',a=f'Yes. A typical three bedroom is about {m(L["b3"])} in Lakewood and {m(B["b3"])} in Bellflower, based on Zillow values for @MON@.'),
  dict(q='Is Bellflower a good place to buy a first home?',a='It can be. Prices start lower than in Lakewood, and there are condos, townhomes and duplexes as well as houses. Walk the exact street at night and on a weekend before you decide.'),
  dict(q='What school district is Lakewood in?',a='Four of them, depending on the address: ABC Unified, Bellflower Unified, Long Beach Unified and Paramount Unified. The city says the districts run the schools, not the city.'),
  dict(q='Is Bellflower getting a Metro train?',a='A Bellflower stop is planned on the Southeast Gateway Line. Metro expects to finish the line around 2035. The project is in the design phase.')],
 cta=dict(h='Torn between the two?',p='Send me your budget and where you work. I will tell you which side of the border I would shop first.',href='/zoom',label='Book my 15-min call'),
 sources=[ZS,RF(0,'Bellflower',1328),RF(0,'Lakewood',10167),FM,ACS,dict(label='Metro: Southeast Gateway Line',url='https://www.metro.net/projects/southeastgateway/'),dict(label='City of Lakewood: schools',url='https://www.lakewoodca.gov/About/About-Lakewood/Schools-Libraries'),dict(label='City of Bellflower: parks and recreation',url='https://bellflower.ca.gov/departments/parks___recreation/recreation_facilities/index.php')]))

P,M=Z['Pico Rivera'],Z['Montebello']
out(dict(slug='pico-rivera-vs-montebello-where-to-buy',title='Pico Rivera vs Montebello: Where Should You Buy in 2026?',h1='Pico Rivera vs Montebello: <i>where should you buy</i>?',
 description=f'Pico Rivera vs Montebello from a local realtor: a three bedroom is about {th(M["b3"]-P["b3"])} more in Montebello. See prices, payments, schools and trains.',
 category='Buyer Education',keyword='pico rivera vs montebello',city='pico-rivera',
 lede='One is the lower price for a real house. The other gives you hills, a train stop and more time to decide.',
 tldr=[f'Montebello costs more. A typical three bedroom is about {k(M["b3"])}, against {k(P["b3"])} in Pico Rivera (Zillow, @MON@).',
  f'That is about {m(round(pi(M["b3"])-pi(P["b3"]),-1))} a month more at {RATE}% with 20% down.',
  'Two bedrooms cost about the same in both cities.',
  'Homes take longer to sell in Montebello, a median of 58 days against 45, so you have more room to ask for things.',
  'Montebello has its own Metrolink station. Pico Rivera does not.'],
 body_html='\n'.join(['',
 '<p>Buy in Pico Rivera if you want a detached house for the lowest price. Buy in Montebello if you want a condo, a home with a view, or a train to work, and you would like more time to decide.</p>',
 '<p>I have helped people buy in this area and the question comes up a lot, because the two cities touch. Here is how I compare <a href="/neighborhoods/pico-rivera">Pico Rivera</a> and <a href="/neighborhoods/montebello">Montebello</a>.</p>',
 '<h2>Is Pico Rivera or Montebello more expensive?</h2>','<p>Montebello, once you get past two bedrooms.</p>',cmp3('Pico Rivera','Montebello',0),
 '<p>Those are Zillow typical values for @MON@. Look at the last bedroom. Going from three to four costs about '+th(P['b4']-P['b3'])+' in Pico Rivera and about '+th(M['b4']-M['b3'])+' in Montebello. If you need a big house on a budget, that settles it.</p>',
 '<p>On actual sales the gap looks wider. Redfin had the median at about $739,000 in Pico Rivera and $852,000 in Montebello for the three months ending October 2026. Some of that is the hillside homes in Montebello pulling the number up.</p>',
 '<h2>What is the difference in the monthly payment?</h2>',
 f'<p>On a typical three bedroom with 20% down at {RATE}%, principal and interest is about {m(round(pi(P["b3"])))} in Pico Rivera and {m(round(pi(M["b3"])))} in Montebello. Taxes and insurance come on top. Run your own in my <a href="/calculator">mortgage calculator</a>.</p>',
 '<h2>What kind of homes will you find?</h2>',
 T([['','Pico Rivera','Montebello'],['Detached houses','75.9% of homes','47.3% of homes'],['Lived in by the owner','70.5%','45.9%'],['Typical year built','1957','1963'],['Days to sell','45','58']]),
 '<p>Pico Rivera is full of postwar houses that look alike. That is good for you. When the house down the block has the same floor plan, you can tell fast if one is priced too high. Ask about the garage, because conversions are common and some never got permits.</p>',
 '<p>Montebello is more of a mix. There are flats, hills, condos and streets by the golf course, and the price changes with each one. Compare homes from the same side of town only.</p>',
 '<h2>How do the schools work?</h2>',
 '<p>Most of Pico Rivera is in El Rancho Unified. One pocket in the north, around Montebello Gardens Elementary, is in Montebello Unified. Montebello is served by Montebello Unified, a large district that also covers parts of nearby cities. Confirm the school by address.</p>',
 '<h2>Which one has the better commute?</h2>',
 '<p>Montebello, if you would take the train. The Montebello/Commerce Metrolink station is on the Riverside Line. Pico Rivera has no station of its own. If you drive, test it yourself at 7:30 on a weekday morning. That one drive will tell you more than any map.</p>',
 '<h2>Where do you have more room to negotiate?</h2>',
 '<p>Montebello. Homes there took a median of 58 days to sell this fall, the slowest of the cities I follow closely. A home that has been listed for 45 days is a fair place to ask for a closing cost credit or a repair.</p>',
 '<p>Pico Rivera moves quicker, but you can still win without overpaying. My client Carlos bought there for $635,000 with an ITIN loan and 15% down, and closed in 28 days. <a href="/case-studies/carlos-pico-rivera-itin-loan">Here is how that went</a>.</p>',
 '<h2>What about parks and errands?</h2>',
 '<p>Montebello lists ten parks on more than 84 acres, two pools, a skate park, and a city golf course. Pico Rivera runs eight parks and has trails along the Rio Hondo and San Gabriel rivers. Both have a big shopping center: The Shops at Montebello, and the Towne Center in Pico Rivera.</p>',
 '<h2>Is there help for first-time buyers?</h2>',
 '<p>I found no city loan for buyers in either one, and neither is on the list for the LA County loan. State programs work in both. See <a href="/insights/down-payment-assistance-california">which down payment programs are open</a>, or read my guides to <a href="/first-time-buyer-pico-rivera">a first home in Pico Rivera</a> and <a href="/first-time-buyer-montebello">a first home in Montebello</a>.</p>',
 '<h2>So which one would I pick?</h2>',
 '<ul><li><strong>Pick Pico Rivera</strong> if you want a house with a yard and the lowest payment, or you need four bedrooms.</li><li><strong>Pick Montebello</strong> if you want a view, a condo, or the train, and you do not like bidding wars.</li><li><strong>Look at both</strong> if two bedrooms are enough. Prices are almost the same.</li></ul>']),
 faq=[dict(q='Is Montebello more expensive than Pico Rivera?',a=f'Yes, for most homes. A typical three bedroom is about {m(M["b3"])} in Montebello and {m(P["b3"])} in Pico Rivera (Zillow, @MON@). Two bedrooms are almost the same price.'),
  dict(q='Is Pico Rivera a good place to buy a house?',a=f'If you want a detached house at a lower price, yes. About three in four homes there are detached houses, and a typical one costs about {th(Z["Pico Rivera"]["house"])}. Walk the exact street at different times before you write an offer.'),
  dict(q='Does Montebello or Pico Rivera have a train station?',a='Montebello has the Montebello/Commerce Metrolink station at 2000 Flotilla Street. Pico Rivera does not have its own station.'),
  dict(q='What school district is Pico Rivera in?',a='Mostly El Rancho Unified. The Montebello Gardens area in the north is in Montebello Unified. Confirm by address with the district.')],
 cta=dict(h='Torn between the two?',p='Send me your budget and where you work. I will tell you which one I would shop first, and why.',href='/zoom',label='Book my 15-min call'),
 sources=[ZS,RF(0,'Pico Rivera',14737),RF(0,'Montebello',12502),FM,ACS,dict(label='Metrolink: Montebello/Commerce station',url='https://metrolinktrains.com/rider-info/general-info/stations/montebellocommerce/'),dict(label='El Rancho Unified School District',url='https://www.erusd.org/apps/pages/about'),dict(label='City of Pico Rivera: Montebello Gardens Elementary',url='https://www.pico-rivera.org/local-school-selected-for-prestigious-award/'),dict(label='City of Montebello: parks and facilities',url='https://www.cityofmontebello.com/departments/recreation_community/facilities')]))

# 5. Property tax ---------------------------------------------------------------------
old=300000; np=900000
out(dict(slug='property-tax-when-you-buy-sell-or-inherit-los-angeles-county',title='LA County Property Tax When You Buy, Sell or Inherit a Home',h1='Property tax when a home <i>changes hands</i>.',
 description='How LA County property tax works when you buy, sell or inherit a home: the extra bill new owners get, and how Prop 19 lets some people keep a low tax.',
 category='Homeowner Education',keyword='property tax los angeles county',
 lede='The bill nobody warned you about, the break you may be leaving behind, and what happens when a parent leaves you the house.',
 tldr=['When you buy, the county resets the taxable value to about what you paid. The seller\'s low tax bill does not come with the house.',
  'New owners usually get an extra bill, called a supplemental bill. It goes to you, not to your lender, even if you pay taxes through your loan.',
  'If you are 55 or older, you can take your low tax value with you to another main home anywhere in California, up to three times.',
  'If you inherit a parent\'s home, you keep most of the low tax value only if you move in and file on time.',
  'This is how the rules work, not tax advice. Check your own case with the county or a tax pro before you act.'],
 body_html='\n'.join(['',
 '<p>In California, a home\'s taxable value is set when someone buys it, and after that it can only go up by 2% a year at most. When the home sells, it resets. So two identical houses on the same street can have very different tax bills.</p>',
 '<p>It catches people at three moments: when they buy, when they sell to move somewhere smaller, and when they inherit. Here is each one in plain words. I sell homes and I do not give tax advice, so use this to know what to ask.</p>',
 '<h2>How is property tax figured in LA County?</h2>',
 '<p>It starts at 1% of the taxable value. Then the county adds voter approved bonds, which depend on your exact address, and a few flat charges. The exact rate for a home is on its tax bill, and the county has a lookup by address. When I plan with a buyer, I use 1.2% as a rough number until we see the real one.</p>',
 f'<p>Say you buy at {m(np)}. At 1.2% that is about {m(np*.012)} a year, or {m(np*.012/12)} a month. If the seller bought years ago and is taxed on {m(old)}, they pay about {m(old*.012)}. Do not use their bill to plan yours.</p>',
 '<h2>When is property tax due?</h2>',
 T([['Payment','Due','Late after'],['First half','November 1','December 10'],['Second half','February 1','April 10']]),
 '<p>The county mails the main bill in October. If you did not get one, you still owe it. You can look it up online.</p>',
 '<h2>What is the extra bill new owners get?</h2>',
 '<p>It is called a supplemental bill. It covers the difference between the old taxable value and your new one, from the day you bought to the end of the tax year on June 30. The county says it can take about six months to arrive, so it lands after you have already bought the couch.</p>',
 f'<p>Here is the idea with round numbers. The old value was {m(old)} and you paid {m(np)}. The difference is {m(np-old)}. At 1.2% that is {m((np-old)*.012)} for a full year. If you closed with half the year left, the bill is about {m((np-old)*.006)}.</p>',
 '<ul><li><strong>It comes to you.</strong> The county sends it only to the owner, even when your lender pays your regular taxes.</li><li><strong>You may get two.</strong> If you closed between January and May, expect one for this tax year and one for the next.</li><li><strong>You can question it.</strong> You have 60 days from the mailing date to appeal the value.</li></ul>',
 '<p>I tell every buyer to put this money aside the week they get their keys. It is one of the five things in my <a href="/guide">free buyer guide</a>.</p>',
 '<h2>Can you keep your low property tax when you move?</h2>',
 '<p>Often, yes, if you are 55 or older. The rule is Prop 19. You can move your taxable value from your old main home to a new main home anywhere in California. You have to buy or build the new one within two years of selling the old one, and you can do it up to three times.</p>',
 '<p>If the new home costs the same or less, the whole low value moves with you. If it costs more, the extra gets added on top.</p>',
 T([['Example','Amount'],['Your taxable value today',m(old)],['You sell for',m(900000)],['You buy the new one for, before you sell',m(1000000)],['Extra over the sale price',m(100000)],['New taxable value, about',m(400000)],['Without Prop 19 it would be',m(1000000)]]),
 '<p>The state gives a little room on price when you buy after you sell: 5% in the first year and 10% in the second. Order matters, so talk to the assessor before you list. You file the claim with the county where the new home is, within three years of buying it.</p>',
 '<p>I see owners stay in a house that no longer fits because they think their taxes will triple. Sometimes they would not move much at all. If that is you, start with <a href="/seller-net">what you would walk away with</a> from a sale.</p>',
 '<h2>What happens to the taxes when you inherit a parent\'s home?</h2>',
 '<p>Since February 2021, you keep the low value only if the home was your parent\'s main home and it becomes yours too. You have to move in and file for the homeowner\'s exemption within one year. The full claim is due within three years.</p>',
 '<p>There is also a cap. If the home is worth more than its taxable value plus $1,044,586, the part above that gets added. That number is good for transfers through February 15, 2027.</p>',
 f'<p>For example, a parent\'s home in Whittier is taxed on {m(200000)} and is worth {m(850000)}. That is under the cap. If the child moves in and files on time, the taxable value stays at {m(200000)}. If the child rents it out instead, it resets to about {m(850000)}.</p>',
 '<p>If there are brothers and sisters, talk early about who wants to live there, who wants to keep it as a rental, and who wants their share. Get a real value first so everyone starts from the same number. I can do that with <a href="/valuation">a home value report</a>.</p>',
 '<h2>One thing to do this week</h2>',
 '<p>Find your last property tax bill and look at two lines: the taxable value and the total rate. Write both down. If you are thinking about selling, or you are helping a parent, those two numbers start the whole conversation.</p>']),
 faq=[dict(q='How much is property tax on a $900,000 house in Los Angeles County?',a=f'About {m(np*.01)} a year at the 1% base rate, plus local bonds and flat charges. I plan on about 1.2%, or {m(np*.012)}, until I see the exact rate for the address.'),
  dict(q='Do property taxes go up when you buy a house in California?',a='The taxable value resets to about what you paid. If the last owner had the home for many years, your bill will be higher than theirs. After that, the value can rise up to 2% a year.'),
  dict(q='What is a supplemental tax bill?',a='An extra, one time bill for the difference between the old taxable value and your new one, from the date you bought. LA County mails it only to the owner, even if your lender pays your regular property taxes.'),
  dict(q='Can I transfer my property tax base if I am over 55 in California?',a='Yes, under Prop 19, to another main home anywhere in the state, up to three times. You have to buy or build it within two years of selling the old one, and file a claim with the county assessor.'),
  dict(q='Do I keep my parents\' low property tax if I inherit the house?',a='Only if it was their main home, you make it your main home, and you file for the homeowner\'s exemption within one year. There is also a value cap of the taxable value plus $1,044,586 for transfers through February 15, 2027.'),
  dict(q='When are property taxes due in Los Angeles County?',a='The first half is due November 1 and late after December 10. The second half is due February 1 and late after April 10.')],
 cta=dict(h='Thinking about selling or helping a parent?',p='I will tell you what the home is worth today, so you can take a real number to the county or your tax pro.',href='/valuation',label='Get a home value report'),
 sources=[dict(label='LA County Auditor-Controller: property tax questions',url='https://auditor.lacounty.gov/faqs/'),dict(label='LA County Treasurer and Tax Collector: annual bills',url='https://ttc.lacounty.gov/secured-property-taxes-general-information/'),dict(label='LA County Treasurer and Tax Collector: new property owners',url='https://ttc.lacounty.gov/new-property-owner/'),dict(label='California State Board of Equalization: Prop 19',url='https://www.boe.ca.gov/prop19/'),dict(label='Board of Equalization: family home rules, August 2026',url='https://www.boe.ca.gov/proptaxes/pdf/lta26026.pdf'),dict(label='Board of Equalization: family home value cap',url='https://www.boe.ca.gov/proptaxes/pdf/lta25009.pdf')]))

# 6. Best cities to buy (rewrite of the May 2026 page: the old one ranked schools and quoted a 6.30% rate with no source)
X=_Z['more']; A={**Z,**X}
jump=lambda c:A[c]['b4']-A[c]['b3']
B3=sorted((c for c in A if A[c]['b3']),key=lambda c:A[c]['b3']); U7=[c for c in B3 if A[c]['b3']<700000 and A[c]['county'][0]=='L']; NX=[c for c in B3 if A[c]['b3']>=700000][:2]
O20=json.load(open(R+'/data/zillow-20-years.json'))['cities']
row=lambda c,why:[link(c),k(A[c]['all']),why]
out(dict(slug='best-socal-cities-to-buy-2026',published='2026-05-01',
 title='Best SoCal Cities to Buy a Home in 2026, by What You Need',h1='The best SoCal city to buy in <i>depends on what you need.</i>',
 description=f'The best LA and Orange County cities to buy in 2026, picked by need: lowest price, cheap fourth bedroom, near the beach, room to negotiate. Real prices.',
 category='Buyer Education',keyword='best socal cities to buy',
 lede='Pick the thing that matters most to you. Each list below starts with a real price and a reason.',
 tldr=[f'Lowest price for a three bedroom: {B3[0]} ({k(A[B3[0]]["b3"])}), {B3[1]} ({k(A[B3[1]]["b3"])}) and {B3[2]} ({k(A[B3[2]]["b3"])}).',
  f'Cheapest fourth bedroom: in Santa Fe Springs it adds about {th(jump("Santa Fe Springs"))}, and in Pico Rivera about {th(jump("Pico Rivera"))}. In Downey it adds about {th(jump("Downey"))}.',
  f'Near the beach for under $900,000: Long Beach, at about {k(A["Long Beach"]["all"])}.',
  f'Lowest prices in Orange County, outside the 55 and older communities: Stanton ({k(A["Stanton"]["all"])}), then Santa Ana ({k(A["Santa Ana"]["all"])}).',
  'Most room to negotiate: Montebello, where homes took a median of 58 days to sell this fall.'],
 body_html='\n'.join(['',
 f'<p>If price comes first, look at Compton, Paramount, <a href="/neighborhoods/norwalk">Norwalk</a> and <a href="/neighborhoods/pico-rivera">Pico Rivera</a>. If you want Orange County, start in Santa Ana or Stanton. If you want the ocean close by, Long Beach is the one most people can still reach.</p>',
 '<p>I do not believe in one ranked list. A buyer who needs four bedrooms and a buyer who works in Irvine should not get the same answer. So I split this by what you need. Prices are Zillow typical values for @MON@.</p>',
 '<h2>Where can you buy a three bedroom for the least?</h2>',
 T([['City','3 bedroom','4 bedroom']]+[[link(c),k(A[c]['b3']),k(A[c]['b4'])] for c in sorted(A,key=lambda c:A[c]['b3'])[:10]]),
 '<p>These are all LA County cities. Prices this close together mean the street matters more than the city name. Drive it on a weekday night and again on a Saturday before you decide.</p>',
 '<h2>Where is the fourth bedroom cheap?</h2>',
 '<p>This is the question I wish more buyers asked. In some cities, going from three bedrooms to four costs very little.</p>',
 T([['City','3 bedroom','4 bedroom','Extra for one more']]+[[link(c),k(A[c]['b3']),k(A[c]['b4']),th(jump(c))] for c in ['Santa Fe Springs','South Gate','Pico Rivera','Norwalk','La Mirada','Lakewood','Whittier','Downey']]),
 '<p>In Norwalk and Pico Rivera, some fourth bedrooms were added later. Ask for the permits. If the city never signed off on the room, a lender may not count it.</p>',
 '<h2>Which Orange County cities cost the least?</h2>',
 T([['City','Typical home','Why look']]+[row('Stanton','The lowest typical price in the north county'),row('Santa Ana','Older homes with character, and a city loan for first-time buyers'),row('La Habra','Next to Whittier, with a lower price than Fullerton or Brea'),row('Buena Park','Right at the county line, next to La Mirada'),row('Anaheim','The widest choice of homes, and a city loan for first-time buyers')]),
 f'<p>Laguna Woods ({k(O20["Laguna Woods"]["now"])}) and Seal Beach ({k(O20["Seal Beach"]["now"])}) show low numbers too, because so many of their homes are in 55 and older communities.</p>',
 '<h2>Where can you live near the beach?</h2>',
 T([['City','Typical home','Why look']]+[row('Long Beach','The lowest price on the coast, with a lot of condos'),row('Huntington Beach','Surf, long beaches, mostly houses'),row('Costa Mesa','Close to the sand without the Newport price'),row('Redondo Beach','South Bay, at less than half of Manhattan Beach'),row('Newport Beach','The top of the market')]),
 f'<p>The gap is huge. A typical home in Long Beach is about {k(A["Long Beach"]["all"])}, and in Huntington Beach it is about {k(A["Huntington Beach"]["all"])}. A condo in Long Beach is often the first step for people who want the coast.</p>',
 '<h2>Where do you have more room to negotiate?</h2>',
 '<p>Look at how long homes sit. Redfin had the median at 58 days in Montebello and 51 in Long Beach for the three months ending October 2026. In Cerritos it was 31. A home that has been listed for six weeks is a fair place to ask for repairs or a credit.</p>',
 '<h2>Which cities are planned communities?</h2>',
 T([['City','Typical home','Know this first']]+[row('Lake Forest','Check for an HOA and a Mello-Roos tax'),row('Mission Viejo','Older villages, many with an HOA'),row('Irvine','Newer homes, HOA dues, and often Mello-Roos'),row('Cerritos','Mostly detached houses, typically built in the 1970s')]),
 '<p>Two homes at the same price can have very different monthly costs once you add the HOA and Mello-Roos. Read <a href="/insights/mello-roos-explained-socal-buyers">how Mello-Roos works</a> before you tour in south Orange County.</p>',
 '<h2>What about schools?</h2>',
 '<p>Check the exact address. In cities like Whittier and Lakewood, homes a few streets apart can be in different districts. Look up the school with the district itself, visit it, and decide with your own eyes. A score on a website is a starting point and nothing more.</p>',
 '<h2>How do you choose between two cities?</h2>',
 '<ul><li><strong>Drive your commute.</strong> Do it at 7:30 on a weekday, both ways.</li><li><strong>Compare the same size home.</strong> City averages hide a lot. My <a href="/insights/home-prices-by-city-southeast-la-orange-county">price table for 34 cities</a> has three and four bedrooms side by side.</li><li><strong>Add up the whole month.</strong> Loan, tax, insurance, HOA. Then see <a href="/insights/income-needed-to-buy-a-house-los-angeles-orange-county">how much income it takes</a>.</li><li><strong>Spend a Saturday there.</strong> Get coffee, walk the main street, sit in the park. You will know.</li></ul>',
 '<p>If you are down to two, I may have already compared them: <a href="/insights/downey-vs-whittier-where-to-buy">Downey or Whittier</a>, <a href="/insights/downey-vs-norwalk-where-to-buy">Downey or Norwalk</a>, <a href="/insights/bellflower-vs-lakewood-where-to-buy">Bellflower or Lakewood</a>.</p>']),
 faq=[dict(q='What is the best city to buy a first home in Southeast LA?',a=f'It depends on your budget and commute. Norwalk and Pico Rivera are where I start with most first-time buyers, because a three bedroom runs about {th(A["Pico Rivera"]["b3"])} to {th(A["Norwalk"]["b3"])} and most homes are detached houses.'),
  dict(q='What is the cheapest beach city in LA or Orange County?',a=f'Long Beach, at about {m(A["Long Beach"]["all"])} for a typical home. Condos bring the price down more. Huntington Beach is about {m(A["Huntington Beach"]["all"])}.'),
  dict(q='Where can I buy a house in Southern California for under $700,000?',a=f'In LA County, typical three bedrooms are under $700,000 in {", ".join(U7[:-1])} and {U7[-1]}. Several more cities are just above that, including {NX[0]} and {NX[1]}.'),
  dict(q='Is 2026 a good time to buy in Southern California?',a=f'If the payment works and you plan to stay at least five years, yes. Rates are higher than last year, at {RATE}% the week of {RATE_WK}, so run the full monthly cost first. If it does not fit, waiting is fine.')],
 cta=dict(h='Want me to narrow it down?',p='Send me your budget, your commute and the one thing you will not give up. I will send back two or three cities.',href='/zoom',label='Book my 15-min call'),
 sources=[ZS,dict(label='Redfin: housing market pages, three months ending October 2026',url='https://www.redfin.com/city/12502/CA/Montebello/housing-market'),FM,dict(label='City of Santa Ana: My First Home',url='https://santa-ana.gov/my-first-home/'),dict(label='City of Anaheim: First-Time Homebuyer Program',url='https://www.anaheim.net/6695/First-Time-Homebuyer-Program')]))
print('3bd under 700:',[c for c in A if A[c]['b3']<700000])
