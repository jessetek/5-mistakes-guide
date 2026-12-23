"""Loop 121 (2026-12-15): what a seller pays in LA County, city by city. Writes the draft and the CSV.
Math: 5.08% for both agents (2.57 + 2.51), escrow $250 plus $2 per $1,000, owner's title $3.50 per $1,000 (high end),
transfer tax per $1,000 of the city the house is in. Same rates as cost-to-sell-a-house-in-downey, so the two agree."""
import json, os, csv
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RED = json.load(open(f'{R}/data/redfin-city-stats.json')); RED = RED.get('cities', RED)
def T(rows): return '<table>\n' + '\n'.join('<tr>' + ''.join(f'<{"th" if n == 0 else "td"}>{c}</{"th" if n == 0 else "td"}>' for c in x) + '</tr>' for n, x in enumerate(rows)) + '\n</table>'
TAX = {'culver-city': 5.60, 'santa-monica': 4.10, 'redondo-beach': 3.30, 'sherman-oaks': 5.60}
def cost(p, tax=1.10, title=3.5):
    fees = 250 + p * .002 + p * title / 1000 + p * tax / 1000
    return p * .0508 + fees, p * .0257 + fees, fees
h = lambda n: f'${round(n, -2):,.0f}'
SHOW = 'downey whittier pico-rivera norwalk montebello bellflower lakewood long-beach cerritos la-mirada el-monte la-puente west-covina torrance redondo-beach burbank glendale pasadena culver-city santa-monica sherman-oaks'.split()
OC = set('anaheim brea buena-park costa-mesa cypress fullerton garden-grove huntington-beach irvine la-habra lake-forest mission-viejo newport-beach orange santa-ana tustin westminster yorba-linda'.split())
nm = lambda s: s.replace('-', ' ').title().replace('La Canada', 'La Cañada')
rows = [['City', 'Typical sale', 'If you pay both agents', 'If you pay only yours']]
for s in SHOW:
    p = RED[s]['median_sale_price']; a, b, _ = cost(p, TAX.get(s, 1.1))
    rows.append([f'<a href="/neighborhoods/{s}">{nm(s)}</a>' + (' (city of LA)' if s == 'sherman-oaks' else ''), h(p), h(a), h(b)])
os.makedirs(f'{R}/../public/downloads', exist_ok=True)
with open(f'{R}/../public/downloads/cost-to-sell-a-house-by-city-los-angeles-county.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['city', 'median_sale_price_sep_to_nov_2026', 'transfer_tax_per_1000', 'transfer_tax', 'escrow_seller_side', 'owners_title_policy_high', 'commission_both_agents_5_08_pct', 'total_both_agents', 'total_listing_agent_only_2_57_pct'])
    for s in sorted(RED):
        if s in OC or not isinstance(RED[s], dict): continue
        p = RED[s]['median_sale_price']; t = TAX.get(s, 1.1); a, b, _ = cost(p, t)
        w.writerow([nm(s), p, f'{t:.2f}', round(p * t / 1000), round(250 + p * .002), round(p * .0035), round(p * .0508), round(a), round(b)])
P = 900000
def line(tax): lo, hi = cost(P, tax, 1.75), cost(P, tax, 3.5); return lo, hi
(clo, chi), (llo, lhi) = line(1.1), line(5.6)
rng = lambda a, b: f'{h(a)} to {h(b)}'
bill = T([['On a $900,000 sale', 'Most LA County cities', 'City of Los Angeles'],
  ['Both agents, at 5.08%', '$45,720', '$45,720'], ['Escrow, your side', '$2,050', '$2,050'], ["Owner's title policy", '$1,575 to $3,150', '$1,575 to $3,150'],
  ['Transfer tax', '$990', '$5,040'], ['<b>Total</b>', f'<b>{rng(clo[0], chi[0])}</b>', f'<b>{rng(llo[0], lhi[0])}</b>']])
body = f'''<p>Plan on about 5.6% to 5.8% of the price if you pay both agents. On a $900,000 house that's {rng(clo[0], chi[0])}. If you only pay your own agent, it's a little over 3%, or {rng(clo[1], chi[1])}.</p>
<p>Inside the city of Los Angeles, add about half a percent more, because LA charges its own transfer tax. None of this counts your loan payoff or repairs. You don't write a check for any of it. Escrow takes it out of the sale money.</p>
<h2>What does a seller pay in LA County?</h2>
{bill}
<p>The agent fees are almost 90% of it. Take those out and the rest is small: {rng(clo[2], chi[2])} in most cities, which is 0.5% to 0.7% of the price.</p>
<p>So when one website tells you 2% and another says 8%, they're usually not disagreeing about the fees. One left the agents out and the other one added repairs.</p>
<h2>What does it cost to sell in my city?</h2>
<p>Same math in every row. I used what a typical home sold for from September to November 2026, and the high end for title insurance, so your real number should come in at this or a little under.</p>
{T(rows)}
<p>Prices are from Redfin and count every kind of home, condos too. <a href="/downloads/cost-to-sell-a-house-by-city-los-angeles-county.csv" download>Get the full list as a spreadsheet</a>. If your city isn't here, put your price in <a href="/seller-net">my net sheet</a> and it does the same thing.</p>
<h2>Do you have to pay the buyer's agent?</h2>
<p>No. You agree in writing on what your own agent makes. Paying the buyer's agent is up to you, and it's the biggest choice on this page. On a $900,000 sale it's about $22,600.</p>
<p>Most offers still ask for it. A buyer who has to pay their own agent needs more cash, and a lot of buyers here don't have it. So I don't say yes or no before I see the offers. I put them side by side and look at what you keep. An offer $10,000 higher that asks for $22,600 is the lower offer.</p>
<p>There's no set rate either. The 5.08% is the California average from a survey of agents in August 2026, 2.57% for yours and 2.51% for theirs. Ask every agent you meet what they charge and what you get for it. I wrote more on <a href="/insights/who-pays-buyers-agent-california">who pays the buyer's agent</a> and <a href="/insights/how-to-choose-a-real-estate-agent-in-downey">what to ask an agent</a>.</p>
<h2>Which cities charge more?</h2>
<p>Five. Los Angeles, Culver City, Santa Monica, Pomona and Redondo Beach have their own transfer tax. Everywhere else in the county you pay $1.10 for every $1,000.</p>
<p>Go by the city the house is really in. A Sherman Oaks or a San Pedro address is the city of Los Angeles, so you pay the LA rate. And a Torrance or Whittier address can sit outside that city. I have <a href="/insights/transfer-tax-by-city-los-angeles-orange-county">every rate on one page</a>, with the extra LA tax on sales over $5.4 million.</p>
<h2>What else can come out of your money?</h2>
<ul>
<li><b>Your loan payoff.</b> It runs a little higher than your last statement, because interest counts up to closing day.</li>
<li><b>A credit for repairs.</b> Buyers often ask for one after the inspection. You can say no.</li>
<li><b>A city report.</b> Some cities want one before you close. Los Angeles charges $70.85 and South Gate charges $77. Here's <a href="/insights/city-inspection-before-selling-a-house-los-angeles-county">which cities ask for it</a>.</li>
<li><b>HOA papers,</b> if it's a condo or a townhome. The HOA charges for them, so ask what it costs the week you list.</li>
<li><b>Property tax up to that day.</b> If you already paid past closing, you get money back.</li>
<li><b>Getting it ready.</b> One family I helped in Downey put about $8,800 into paint, floors and staging. It sold for $32,000 over asking. That's one house, not a promise.</li>
</ul>
<h2>How do you bring the cost down?</h2>
<p>Don't start with the escrow fee. If you got it cut in half, you'd save about $1,000. Start with the two things that move real money.</p>
<ol>
<li><b>The price you list at.</b> If it's too high and you cut it by 3% later, that's $27,000 on this house. That's more than your own agent.</li>
<li><b>The terms of the offer.</b> Who pays the buyer's agent, who pays for repairs, and how many credits they want. All of that is on paper before you sign.</li>
</ol>
<p>Then ask escrow for an estimated closing statement the week you go on the market. It's free to ask, and you'll see every line with your name on it. If a line looks wrong, you have a month to fix it.</p>
<h2>Will you owe tax on the sale?</h2>
<p>A lot of owners don't. If you owned it and lived in it for two of the last five years, the IRS lets you keep up to $250,000 of profit without tax, or $500,000 for most married couples who file together. If you bought a long time ago, you can go past that. Ask a CPA before you list, not after. And keep the closing statement, because most of the costs on this page lower your profit on paper.</p>
<h2>One thing to do next</h2>
<p>Write down two numbers: what you think it sells for and what you still owe. Put both in <a href="/seller-net">the net sheet</a>. If you're not sure about the first one, <a href="/valuation">ask me for a value</a>. I look at what sold near you and send it back myself. And if you're selling in Downey, I have <a href="/insights/cost-to-sell-a-house-in-downey">that one line by line</a>.</p>'''
faq = [('How much does it cost to sell a house in Los Angeles County?', f'About 5.6% to 5.8% of the price if you pay both agents. On a $900,000 house that is {rng(clo[0], chi[0])}, before repairs and your loan payoff. Inside the city of Los Angeles it is about {rng(llo[0], lhi[0])}.'),
 ('How much are seller closing costs in LA County without commission?', f'About 0.5% to 0.7% of the price in most cities. On $900,000 that is {rng(clo[2], chi[2])} for escrow, the owner’s title policy and the county transfer tax. In the city of Los Angeles it is {rng(llo[2], lhi[2])}.'),
 ('Who pays closing costs in Los Angeles, the buyer or the seller?', 'Both. The seller usually pays the agent fees they agreed to, the owner’s title policy, the transfer tax and their side of escrow. The buyer pays the loan costs and their side of escrow. It is custom, so the contract can change it.'),
 ('Do sellers still pay the buyer’s agent in California?', 'Only if they agree to. Many offers ask for it. The California average for the buyer’s agent was 2.51% in an August 2026 survey, which is about $22,600 on a $900,000 sale.'),
 ('Do I need cash up front to sell my house?', 'Not much. Agent fees, escrow, title and transfer tax all come out of the sale money at closing. You may pay earlier for repairs, cleaning, or a city report.')]
assert len(rows) == 22
json.dump(dict(slug='cost-to-sell-a-house-los-angeles-county', published='2026-12-15', title='Cost to Sell a House in LA County, City by City (2026)',
  h1='What it costs to <i>sell a house</i> in LA County', description=f'Sellers in LA County pay about 5.6% to 5.8% with both agents, or {rng(clo[0], chi[0])} on $900,000. See 21 cities, the LA transfer tax, and what you can change.',
  category='Selling', keyword='cost to sell a house in los angeles county', city='downey', lede='The answer for 21 cities, and the two lines that are really up to you.',
  tldr=[f'Plan on 5.6% to 5.8% of the price if you pay both agents. On $900,000 that is {rng(clo[0], chi[0])}.', f'Without agent fees it is only 0.5% to 0.7%, or {rng(clo[2], chi[2])}.', 'The city of Los Angeles and four other cities charge more transfer tax.'],
  body_html=body, faq=[dict(q=q, a=a) for q, a in faq],
  cta=dict(h='Want it for your house?', p='Send me the address. I will put every line on one page, with what you would walk away with.', href='/seller-net', label='See my net'),
  sources=[dict(label=l, url=u) for l, u in [
   ('LA County Registrar-Recorder: documentary transfer tax', 'https://www.lavote.gov/home/recorder/property-document-recording/documentary-transfer-taxes/general-info'),
   ('Clever Real Estate: average commission in California, August 2026 survey', 'https://listwithclever.com/average-real-estate-commission-rate/california/'),
   ('Neighborhood Escrow: published escrow fees', 'https://www.neighborhoodescrow.com/fees/'),
   ('Grey Square: who pays for title insurance in Los Angeles and typical cost', 'https://www.greysq.com/blog/title-insurance-california-los-angeles'),
   ('Redfin: city housing market pages, three months ending November 2026', 'https://www.redfin.com/city/5092/CA/Downey/housing-market'),
   ('IRS Topic 701: sale of your home', 'https://www.irs.gov/taxtopics/tc701')]]),
  open(f'{R}/drafts/cost-to-sell-a-house-los-angeles-county.json', 'w'), ensure_ascii=False, indent=1)
for r in rows: print(r[0][-30:], r[1:])
print(rng(clo[0],chi[0]), rng(clo[1],chi[1]), rng(clo[2],chi[2]), rng(llo[0],lhi[0]), rng(llo[2],lhi[2]), [x/P for x in (clo[0],chi[0],clo[1],chi[1],clo[2],chi[2],llo[0],lhi[0])])
