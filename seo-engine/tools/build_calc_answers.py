#!/usr/bin/env python3
"""Plain answers under the three calculators (calculator, seller-net, rent-vs-buy).
Why: a calculator is blank to Google and AI tools, because the numbers only exist after JavaScript runs.
This puts the common answers on the page as real text, with sources and FAQPage schema.
Run from landing-page: python3 seo-engine/tools/build_calc_answers.py   (safe to run again, it replaces its own block)
When the rate moves: change RATE and RATE_DAY, run it, done. Every payment below is computed, never typed."""
import html, json, pathlib, re
PUB = pathlib.Path(__file__).resolve().parents[2] / 'public'
RATE, RATE_DAY = 7.23, 'December 10, 2026'
def pay(loan, rate=RATE): m = rate / 1200; return round(loan * m / (1 - (1 + m) ** -360))
def usd(n): return f'${n:,.0f}'
FM = ('Freddie Mac weekly mortgage survey', 'https://www.freddiemac.com/pmms')
LAV = ('LA County Registrar-Recorder: transfer tax rates', 'https://www.lavote.gov/home/recorder/property-document-recording/documentary-transfer-taxes/general-info')
CLV = ('Clever: California commission survey, August 2026', 'https://listwithclever.com/average-real-estate-commission-rate/california/')
ESC = ('Neighborhood Escrow: published fees', 'https://www.neighborhoodescrow.com/fees/')
TIT = ('Grey Square: title insurance cost', 'https://www.greysq.com/blog/title-insurance-california-los-angeles')
IRS = ('IRS Topic 701: sale of your home', 'https://www.irs.gov/taxtopics/tc701')
ZIL = ('Zillow Home Value Index and Rent Index, September 2026', 'https://www.zillow.com/research/data/')
AUD = ('LA County Auditor-Controller: property tax', 'https://auditor.lacounty.gov/faqs/')
A = lambda u, t: f'<a href="{u}">{t}</a>'

P = [600000, 750000, 900000, 1000000]
CONDO = [('Downey', 543000, 2257), ('Norwalk', 556000, 2662), ('Whittier', 592000, 2402), ('La Mirada', 586000, 3191)]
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
  more=[('/pre-approval', 'How pre-approval works'), ('/insights/down-payment-assistance-california', 'Down payment help in California'), ('/rent-vs-buy', 'Rent vs buy calculator')], src=[FM, AUD]),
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
  more=[('/insights/cost-to-sell-a-house-in-downey', 'Cost to sell in Downey, line by line'), ('/valuation', 'Get your home value'), ('/seller', 'How I sell homes')], src=[CLV, ESC, TIT, LAV, IRS]),
 'rent-vs-buy': dict(
  h='Is it cheaper to rent or buy right now?',
  lead=f'Month to month, renting is cheaper in most of my area right now. A typical Downey condo costs about {usd(pay(543000*.8))} a month in principal and interest with 20% down, and the typical rent is {usd(2257)}. Buying starts to win when you stay long enough for the loan balance to fall and the value to grow.',
  table=(['City', 'Typical condo', 'Loan payment', 'Typical rent'], [[c, usd(v), usd(pay(v * .8)), usd(r)] for c, v, r in CONDO]),
  note=f'Payment is principal and interest with 20% down at {RATE}% (Freddie Mac, {RATE_DAY}). Tax, insurance and HOA dues are extra. Rent is for all rentals in the city, so it is a guide and not a perfect match.',
  faq=[
   ('How long should I stay for buying to make sense?', 'There is no single number. Set your own price, rent and years in the calculator above and it shows which side comes out ahead. As a rule I ask first-time buyers to plan on at least five to seven years, because buying and selling both cost money.'),
   ('Which city near Downey is closest between renting and buying?', f'La Mirada, of the four I checked. The loan payment on a typical condo is about {usd(pay(586000*.8))} and the typical rent is {usd(3191)}. Taxes, insurance and HOA dues still go on top of the loan.'),
   ('Should I wait for rates to drop?', 'Nobody knows where rates go next. If the payment works today and you plan to stay, you can refinance later if rates fall. If the payment does not work today, keep renting and save. I will tell you the same thing on a call.'),
   ('What does renting let me keep?', 'Your down payment and your freedom to move. The calculator counts what that money could earn if you invested it instead, which most rent vs buy tools leave out.')],
  more=[('/first-time-buyer-downey', 'First home in Downey'), ('/first-time-buyer-norwalk', 'First home in Norwalk'), ('/calculator', 'Mortgage calculator')], src=[FM, ZIL]),
}
CSS = '''<style>.ca{padding:72px 22px;background:transparent}.ca-in{max-width:820px;margin:0 auto}.ca h2{font-size:clamp(28px,4.4vw,40px);line-height:1.12;letter-spacing:-.03em;font-weight:600;margin:0 0 16px}.ca p{font-size:17px;line-height:1.6;margin:0}.ca-card{background:#fff;border-radius:22px;padding:26px;margin-top:26px;box-shadow:0 1px 2px rgba(30,25,15,.05),0 10px 30px rgba(30,25,15,.06)}.ca table{width:100%;border-collapse:collapse;font-size:16px;line-height:1.4}.ca th,.ca td{text-align:left;padding:13px 10px;border-bottom:1px solid #e9e5de;vertical-align:top}.ca tr:last-child td{border-bottom:0}.ca td:first-child{font-weight:600}.ca .ca-note{font-size:14px;margin-top:14px;opacity:.75}.ca h3{font-size:20px;line-height:1.3;letter-spacing:-.015em;font-weight:600;margin:0 0 8px}.ca-q+.ca-q{margin-top:26px;padding-top:26px;border-top:1px solid #e9e5de}.ca-more{display:flex;flex-wrap:wrap;gap:10px;margin-top:26px}.ca-more a{background:#fff;border-radius:999px;padding:12px 18px;font-size:15px;font-weight:500;color:inherit;text-decoration:none;box-shadow:0 1px 2px rgba(30,25,15,.08)}.ca-more a:hover{text-decoration:underline}.ca .ca-src{font-size:14px;margin-top:24px}.ca .ca-src a{color:inherit;text-decoration:underline;text-underline-offset:3px}@media(max-width:640px){.ca{padding:52px 18px}.ca-card{padding:20px 16px}.ca table{font-size:14px}.ca th,.ca td{padding:11px 6px}}</style>'''
e = lambda s: html.escape(s, quote=False)
def block(d):
    hd, rows = d['table']
    t = '<table><thead><tr>' + ''.join(f'<th scope="col">{e(x)}</th>' for x in hd) + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<td>{e(c)}</td>' for c in r) + '</tr>' for r in rows) + '</tbody></table>'
    q = ''.join(f'<div class="ca-q"><h3>{e(a)}</h3><p>{e(b)}</p></div>' for a, b in d['faq'])
    ld = {'@context': 'https://schema.org', '@type': 'FAQPage', 'dateModified': '2026-12-15', 'mainEntity': [{'@type': 'Question', 'name': a, 'acceptedAnswer': {'@type': 'Answer', 'text': b}} for a, b in d['faq']]}
    return (f'<!-- calc-answers:start (seo-engine/tools/build_calc_answers.py) -->\n{CSS}\n<section class="ca" aria-labelledby="ca-h"><div class="ca-in">\n<h2 id="ca-h">{e(d["h"])}</h2>\n<p>{e(d["lead"])}</p>\n'
            f'<div class="ca-card">{t}<p class="ca-note">{e(d["note"])}</p></div>\n<div class="ca-card">{q}</div>\n'
            f'<div class="ca-more">{"".join(A(u, e(n)) for u, n in d["more"])}</div>\n<p class="ca-src">Updated December 2026. Sources: ' + ', '.join(f'<a href="{u}" target="_blank" rel="noopener">{e(n)}</a>' for n, u in d['src'])
            + '.</p>\n</div></section>\n<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>\n<!-- calc-answers:end -->\n')
if __name__ == '__main__':
    for n, d in PAGES.items():
        f = PUB / f'{n}.html'; s = f.read_text()
        s = re.sub(r'<!-- calc-answers:start.*?<!-- calc-answers:end -->\n', '', s, flags=re.S)
        at = [m.start() for m in re.finditer(r'<!-- =+ (?:CTA|LIVE REVIEWS)', s)]
        assert at, n
        s = s[:at[0]] + block(d) + s[at[0]:]
        f.write_text(s); print(n, 'ok')
