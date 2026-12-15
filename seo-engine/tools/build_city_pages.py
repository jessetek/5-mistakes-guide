#!/usr/bin/env python3
"""Builds the 10 farm-city seller pages and 10 first-time buyer pages.
  python3 seo-engine/tools/build_city_pages.py sell|buy|all
GENERATED: edit seo-engine/data/city_copy.py (words) or the data files, then rerun. Never edit the html.
Why: the old pages were 91% identical and led with "$30K+ over asking", which was one sale. These lead with a
sourced answer for that city. Values by bedroom come from the neighborhood guides (Zillow index)."""
import html, json, os, re, sys
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')); P = R + '/public/'
sys.path.insert(0, R + '/seo-engine/data')
from city_copy import BUY, SELL, SRC
RF = json.load(open(R + '/seo-engine/data/redfin-city-stats.json')); RATE, RATE_WK = .0723, 'December 10, 2026'
UPDATED, ISO = 'December 15, 2026', '2026-12-15'
SHORT = {'Condo or townhome': 'Condo', '2 bedroom home': '2 bed', '3 bedroom home': '3 bed', 'Single-family house': 'House'}
CITIES = list(SELL); OC = [c for c in BUY if c not in SELL]; esc = lambda s: html.escape(s, quote=False)
NAME = lambda c: c.replace('-', ' ').title()
money = lambda n: f'${round(n):,}'
# Comparison articles each city page links to (kept here so a rebuild never drops them).
_DN, _DW, _WL = ('/insights/downey-vs-norwalk-where-to-buy', 'Downey vs Norwalk'), ('/insights/downey-vs-whittier-where-to-buy', 'Downey vs Whittier'), ('/insights/whittier-vs-la-mirada-where-to-buy', 'Whittier vs La Mirada')
_BL, _PM = ('/insights/bellflower-vs-lakewood-where-to-buy', 'Bellflower vs Lakewood'), ('/insights/pico-rivera-vs-montebello-where-to-buy', 'Pico Rivera vs Montebello')
VS = {'downey': [_DN, _DW], 'norwalk': [_DN], 'whittier': [_WL, _DW], 'la-mirada': [_WL], 'bellflower': [_BL], 'lakewood': [_BL], 'pico-rivera': [_PM], 'montebello': [_PM]}
def k(n): return f'${n/1e6:.2f} million' if n >= 1e6 else f'${round(n/1000)},000'
def num(s): return float(s.strip('$KM')) * (1e6 if s.endswith('M') else 1e3)
def vals(c):
    h = open(P + f'neighborhoods/{c}.html').read()
    beds = {int(a): int(b.replace(',', '')) for a, b in re.findall(r'aria-label="(\d)\+? bedrooms?[^,"]*, \$([\d,]+)\.', h)}
    house = num(re.search(r'Single-family house</span><b>([^<]+)', h)[1]); condo = num(re.search(r'Condo or townhome</span><b>([^<]+)', h)[1])
    return beds, house, condo, int(re.search(r'data-hub-rent="(\d+)"', h)[1])
def med(c):
    s, r = SRC[c], RF['cities'][c]
    return s.get('median', r['median_sale_price']), s.get('days', r['median_days_on_market']), s.get('period', RF['period']), r['url']
STYLE = re.search(r'<style>\s*\.post-body\{.*?</style>', open(P + 'insights/cost-to-sell-a-house-in-downey.html').read(), re.S)[0]
CLEVER = ('https://listwithclever.com/average-real-estate-commission-rate/california/', 'Clever Real Estate: average commission in California, August 2026 survey')
LAV = ('https://www.lavote.gov/home/recorder/property-document-recording/documentary-transfer-taxes/general-info', 'Los Angeles County Registrar-Recorder: transfer tax rates')
ESC = ('https://www.neighborhoodescrow.com/fees/', 'Neighborhood Escrow: published escrow fees')
TIT = ('https://www.greysq.com/blog/title-insurance-california-los-angeles', 'Grey Square: title insurance in Los Angeles')
FRED = ('https://www.freddiemac.com/pmms', f'Freddie Mac: average mortgage rates, week of {RATE_WK}')
CASE = {
 'garcia': ('/case-studies/garcia-downey-32k-over-asking', 'The Garcias, Downey', 'They put $8,800 into paint, floors and staging over three weeks, then listed. Six offers came in and the home sold in 14 days for $32,000 over asking. That is one sale, not an average. What you can copy is the order they did it in: prep first, list second.'),
 'maria': ('/case-studies/maria-whittier-42k-over-zillow', 'Maria, Whittier', 'Zillow said $735,000 and three agents agreed. The four closest sales said otherwise. We listed at $799,000, got 7 offers, and closed at $841,000 in 8 days. One sale is not a promise. It does show what happens when the price comes from the right street.'),
 'aaron': ('/case-studies/aaron-la-mirada-bidding-war', 'Aaron, La Mirada', 'He had lost four homes in six months. The fifth had a slab leak that scared off five earlier offers. Aaron priced the repair in, offered $18,000 under the list price with an FHA loan at 3.5% down, and closed in 28 days.'),
 'carlos': ('/case-studies/carlos-pico-rivera-itin-loan', 'Carlos, Pico Rivera', 'Three lenders told him no because he files taxes with an ITIN. The right lender said yes. He put 15% down on a $635,000 home and closed in 28 days.')}
def row(*c, tag='td'): return '<tr>' + ''.join(f'<{tag}>{x}</{tag}>' for x in c) + '</tr>'
def a(u, t): return f'<a href="{u}">{t}</a>'
def sell(c):
    d, s, n = SELL[c], SRC[c], NAME(c); m, days, period, url = med(c); beds, house, condo, rent = vals(c)
    com, es, tlo, thi, tx = m * .0508, 250 + m * .002, m * .00175, m * .0035, m * .0011; lo, hi = com + es + tlo + tx, com + es + thi + tx
    r = [row('Number', n, tag='th'), row('Median sale price', money(m) if m % 1000 else k(m)), row('Median days on market', days)]
    if s.get('over'): r.append(row('Sold over asking', f"{s['over']} <span>({s['when']})</span>"))
    if s.get('under'): r.append(row('Sold under asking', s['under']))
    if s.get('cut'): r.append(row('Had a price cut', s['cut']))
    if s.get('ratio'): r.append(row('Sale price vs asking, average', s['ratio']))
    r += [row('Typical house', k(house)), row('Typical condo or townhome', k(condo))]
    cu, cn, ct = CASE[d['case']]; faq = list(d['faq'])
    if s.get('over'):
        faq.insert(0, (f'How many {n} homes sell over asking?', f"{s['over']} in {s['when']}, " + (f"with {s['under']} under asking (Zillow)." if s.get('under') else f"while {s['cut']} had a price cut (Redfin).") + ' The rest sold at the asking price or close to it. The share moves with the season, so check the last 30 days before you list.'))
    faq.append((f'How much does it cost to sell a house in {n}?', f"About {money(round(lo, -2))} to {money(round(hi, -2))} on a {k(m)} sale if you pay both agents at the California average. That covers commission, your side of escrow, the owner's title policy and the county transfer tax. Repairs and your mortgage payoff are separate."))
    body = f'''<p>{esc(d['over'])}</p>
<h2>{n} home prices right now</h2>
<table>{''.join(r)}</table>
<p>Median price and days on market are from Redfin for the {period}. House and condo values are the Zillow index for September 2026. For prices by bedroom, see the {a('/neighborhoods/' + c, n + ' city guide')}.</p>
<h2>{d['areas_h']}</h2>
{''.join(f'<p><strong>{esc(x)}</strong> {esc(y)}</p>' for x, y in d['areas'])}
<h2>What trips up {n} sellers</h2>
<ul>{''.join(f'<li><strong>{esc(x)}</strong> {esc(y)}</li>' for x, y in d['trip'])}</ul>
<h2>What selling costs on a {k(m)} home</h2>
<table>{row('Cost', 'Amount', tag='th')}{row('Both agents, 5.08%', money(com))}{row('Escrow, your side', money(es))}{row('Title policy', f'{money(tlo)} to {money(thi)}')}{row('County transfer tax', money(tx))}{row('<strong>Total</strong>', f'<strong>{money(lo)} to {money(hi)}</strong>')}</table>
<p>Commission is negotiable, and paying the buyer's agent is your choice. {n} has no city transfer tax of its own. Put in your price and payoff with my {a('/seller-net', 'net proceeds calculator')} to see what you keep.</p>
<h2>How I would sell yours</h2>
<ol><li><strong>Price it from the closest sales.</strong> I build the {a('/valuation', 'home value report')} by hand, newest and nearest first.</li><li><strong>Fix what buyers see.</strong> Paint, floors, lights, yard. Nothing that will not come back to you.</li><li><strong>One weekend, one deadline.</strong> Everyone sees it, then every offer is due together.</li><li><strong>Compare what you keep.</strong> Price, credits, loan type and how likely it is to close.</li></ol>
<h2>A real sale nearby</h2>
<p><strong>{cn}.</strong> {ct} {a(cu, 'Read how it went')}.</p>'''
    more = d['more'] + [(f'/real-estate-agent-{c}', f'Working with me in {n}'), ('/insights/property-tax-when-you-buy-sell-or-inherit-los-angeles-county', 'Property tax when you sell')]
    src = ([(s['url'], s['src'])] if s.get('url') else []) + ([(url, f'Redfin: {n} housing market, {RF["period"]}')] if s.get('url') != url else []) + [(f'https://www.zillow.com/research/data/', 'Zillow Research: home value index, September 2026'), CLEVER, LAV, ESC, TIT]
    over = s.get('over')
    title = f'Sell Your {n} Home Over Asking: Real 2026 Numbers'
    desc = (f"{over} of {n} homes sold over asking in {s['when'].replace('the three months ending ', 'late ').replace('late November', 'fall')}. " if over else f'Do {n} homes sell over asking? The honest 2026 answer. ') + f'See the median price, days on market, what selling costs and what to fix first.'
    return dict(h1=f'Sell your {n} home over asking. Here is what it takes.', sub=f'Real {n} numbers, what selling costs, and what buyers here pay extra for.', title=title, desc=desc, answer=d['answer'], body=body, faq=faq, more=more, src=src, b1=('/valuation', 'Get my home value report →'), b2=('/seller-net', 'See what I keep →'), crumb=f'Sell your {n} home')
def buy(c):
    d, s, n = BUY[c], SRC[c], NAME(c); m, days, period, url = med(c); beds, house, condo, rent = vals(c)
    def pay(p): L = p * .965; i = RATE / 12; return L * i / (1 - (1 + i) ** -360)
    lines = sorted([('Condo or townhome', condo), ('2 bedroom home', beds.get(2)), ('3 bedroom home', beds.get(3)), ('Single-family house', house)], key=lambda x: x[1])
    t = row('Home', 'Value', '3.5% down', 'Monthly', tag='th') + ''.join(row(SHORT[x], k(v) if v < 1e6 else f'${v/1e6:.2f}M', money(v * .035), money(round(pay(v) + v * .012 / 12, -1))) for x, v in lines)
    cu, cn, ct = CASE['carlos' if c in ('pico-rivera', 'montebello', 'santa-ana') else 'aaron']; low = lines[0]
    faq = list(d['faq']) + [(f'How much money do I need to buy my first home in {n}?', f"At 3.5% down, about {money(round(low[1] * .035, -2))} on a typical {low[0].lower()} at {k(low[1])}. Closing costs come on top, so ask your lender for a written estimate early. A state loan can cover some or all of the down payment if you qualify.")]
    body = f'''<h2>What a first home costs in {n}</h2>
<table>{t}</table>
<p>Values are the Zillow index for September 2026. Condo includes townhomes. The monthly number is a 30 year loan at 7.23%, the Freddie Mac average for the week of {RATE_WK}, plus property tax at about 1.2% a year. Homeowners insurance, mortgage insurance and HOA dues are extra. The typical asking rent here is {money(rent)} a month. Try your own numbers in the {a('/calculator', 'mortgage calculator')}.</p>
<h2>Where to start looking in {n}</h2>
{''.join(f'<p><strong>{esc(x)}</strong> {esc(y)}</p>' for x, y in d['where'])}
<h2>Down payment help that works in {n}</h2>
<p><strong>From the city or county.</strong> {esc(d['city_help'])}</p>
<ul><li><strong>CalHFA MyHome.</strong> A state loan for 3% to 3.5% of the price with no monthly payment. You pay it back when you sell, refinance or pay off the home. Income limits apply.</li><li><strong>GSFA Platinum.</strong> Up to 5.5% of the loan amount toward your down payment or closing costs. Repeat buyers can use it too. The second loan usually has its own monthly payment.</li><li><strong>Mortgage Credit Certificate.</strong> {'An Orange County tax credit on part of your mortgage interest each year, while funds last. Income and price caps apply.' if c in OC else 'A tax credit on part of your mortgage interest each year. LA County has offered one, but its page was offline when I checked in December 2026. Ask a lender if it has funds before you count on it.'}</li><li><strong>Closed for now: Dream For All.</strong> The 2026 sign-up ended March 16. No 2027 round was announced when I checked.</li></ul>
<p>Programs open and close all year. Pick a lender who does these loans every month, and ask which ones are funded this week.</p>
<h2>One thing to know before you shop here</h2>
<p>{esc(d['tip'])}</p>
<h2>Your first four steps</h2>
<ol><li><strong>Get the real number.</strong> A full approval, not a guess. Here is {a('/pre-approval', 'how it works and what papers you need')}.</li><li><strong>Set your monthly limit.</strong> Yours, not the bank's. They are rarely the same.</li><li><strong>See three homes in two areas.</strong> You will know more after one Saturday than after a month of scrolling.</li><li><strong>Write one clean offer.</strong> I call the listing agent first to learn what the seller needs.</li></ol>
<h2>A real first purchase</h2>
<p><strong>{cn}.</strong> {ct} {a(cu, 'Read how it went')}.</p>'''
    more = [(f'/neighborhoods/{c}', f'{n} city guide: prices, schools and parks'), ] + ([(f'/real-estate-agent-{c}', f'{n}, area by area')] if c not in OC else [(f'/first-time-buyer-{o}', f'First-time buyer help in {NAME(o)}') for o in OC if o != c]) + VS.get(c, []) + [('/insights/income-needed-to-buy-a-house-los-angeles-orange-county', f'Income needed to buy in {n}'), ('/insights/down-payment-assistance-california', 'All down payment programs, open and closed'), ('/rates', 'This week\'s mortgage rates')]
    src = [(d['city_url'], d['city_src']), ('https://www.calhfa.ca.gov/homebuyer/programs/myhome.htm', 'CalHFA: MyHome assistance'), ('https://calhfa.ca.gov/dream/', 'CalHFA: Dream For All'), ('https://www.gsfahome.org/programs/dpa/platinum.shtml', 'Golden State Finance Authority: Platinum program'), *([('https://www.ocgov.com/residents/mortgage-credit-certificate-program', 'County of Orange: Mortgage Credit Certificate')] if c in OC else []), FRED, ('https://www.zillow.com/research/data/', 'Zillow Research: home value and rent index, September 2026'), (url, f'Redfin: {n} housing market')]
    return dict(h1=f'Buying your first home in {n}.', sub=f'What it costs, where to start looking, and which help is open today.', title=f'First-Time Home Buyer in {n}, CA: 2026 Guide', desc=f'First home in {n}, CA? See what a condo, 2 bedroom and house cost, the monthly payment at 3.5% down, and which down payment programs are open now.', answer=d['answer'], body=body, faq=faq, more=more, src=src, b1=('/zoom', 'Book my 15-min call'), b2=('/insights/income-needed-to-buy-a-house-los-angeles-orange-county', 'What income do I need? →'), crumb=f'First-time buyer in {n}')
def write(kind, c):
    d = (sell if kind == 'sell' else buy)(c); slug = ('sell-over-asking-' if kind == 'sell' else 'first-time-buyer-') + c; f = P + slug + '.html'; n = NAME(c); h = open(f).read(); U = 'https://jessetek.net/' + slug
    q = lambda s: html.escape(s, quote=True)
    h = re.sub(r'<title>.*?</title>', f"<title>{q(d['title'])}</title>", h, count=1, flags=re.S)
    for attr, v in (('name="description"', 'desc'), ('property="og:title"', 'title'), ('property="og:description"', 'desc'), ('name="twitter:title"', 'title'), ('name="twitter:description"', 'desc')):
        h, x = re.subn(rf'(<meta {attr} content=")[^"]*', lambda m: m[1] + q(d[v]), h); assert x == 1, (slug, attr)
    if '.post-body{' not in h: h = h.replace('<style id="navPally">', STYLE + '\n<style id="navPally">', 1)
    h = re.sub(r'<style[^>]*>\.post-body td span.*?</style>\n', '', h); h = h.replace('<style id="navPally">', '<style>.post-body td span{color:var(--text3);font-size:13px}.post-more a{display:inline-block;margin:0 14px 8px 0}@media(max-width:640px){.post-body table{font-size:13.5px}.post-body th,.post-body td{padding:12px 9px}.post-body td span{display:block;font-size:12px;white-space:normal}}</style>\n<style id="navPally">', 1)
    hero = f'''<section class="page-hero">
  <div class="page-hero-inner">
    <div class="hero-badge">
      <span class="hero-badge-dot"></span>
      <span>{n}, CA</span>
    </div>
    <h1>{d['h1']}</h1>
    <p>{d['sub']}</p>
    <div style="margin-top:24px;display:flex;gap:10px;flex-wrap:wrap;justify-content:center">
      <a href="{d['b1'][0]}" class="btn-primary">{d['b1'][1]}</a>
      <a href="{d['b2'][0]}" class="btn-ghost">{d['b2'][1]}</a>
    </div>
  </div>
</section>'''
    h = re.sub(r'<section class="page-hero">.*?</section>', lambda m: hero, h, count=1, flags=re.S)
    art = f'''<!-- GENERATED by seo-engine/tools/build_city_pages.py: edit seo-engine/data/city_copy.py -->
<article class="post-body">
  <p class="post-updated">By Jesse Oñate, Realtor, DRE #02133131 · Updated {UPDATED}</p>
  <div class="post-tldr"><b>The short answer</b><p>{esc(d['answer'])}</p></div>
{d['body']}
<h2>{n} questions, answered</h2>
<section class="post-faq">{''.join(f"<details><summary>{esc(x)}</summary><p>{esc(y)}</p></details>" for x, y in d['faq'])}</section>
<p class="post-more">{''.join(a(u, t) for u, t in d['more'])}</p>
<div class="post-sources"><b>Sources, checked {UPDATED}</b><ul>{''.join(f'<li><a href="{u}" rel="nofollow noopener" target="_blank">{esc(t)}</a></li>' for u, t in d['src'])}</ul><p>General information, not tax, legal or loan advice.</p></div>
</article>
<!-- /GENERATED -->

'''
    if '<!-- GENERATED by' in h: h = re.sub(r'<!-- GENERATED by.*?<!-- /GENERATED -->\s*', lambda m: art, h, count=1, flags=re.S)
    else: h, x = re.subn(r'<section class="bento-section".*?(?=<!-- CTA)', lambda m: art, h, count=1, flags=re.S); assert x == 1, slug
    h = re.sub(r'<script type="application/ld\+json">.*?</script>\s*', '', h, flags=re.S)
    person = {'@type': 'Person', '@id': 'https://jessetek.net/about#jesse', 'name': 'Jesse Onate', 'jobTitle': 'Realtor', 'identifier': 'DRE #02133131', 'url': 'https://jessetek.net/about'}
    G = [{'@context': 'https://schema.org', '@type': 'WebPage', '@id': U, 'url': U, 'name': d['title'], 'description': d['desc'], 'dateModified': ISO, 'inLanguage': 'en-US', 'author': person, 'about': {'@type': 'City', 'name': n, 'containedInPlace': {'@type': 'State', 'name': 'California'}}},
         {'@context': 'https://schema.org', '@type': 'RealEstateAgent', 'name': 'Jesse Onate', 'url': 'https://jessetek.net/', 'telephone': '+1-562-609-4200', 'image': 'https://jessetek.net/img/jesse-headshot.jpeg', 'sameAs': ['https://instagram.com/jessetek', 'https://www.youtube.com/channel/UCOuyY2yg-q2F3l3jQb9DWXQ'], 'areaServed': {'@type': 'City', 'name': f'{n}, CA'}},
         {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i, 'name': x, 'item': y} for i, (x, y) in enumerate([('Home', 'https://jessetek.net/'), (n, f'https://jessetek.net/neighborhoods/{c}'), (d['crumb'], U)], 1)]},
         {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': x, 'acceptedAnswer': {'@type': 'Answer', 'text': y}} for x, y in d['faq']]}]
    ld = ''.join(f'<script type="application/ld+json">\n{json.dumps(g, ensure_ascii=False, indent=1)}\n</script>\n' for g in G)
    h = h.replace('<script src="/js/analytics.js" defer>', ld + '\n<script src="/js/analytics.js" defer>', 1)
    open(f, 'w').write(h); assert 35 <= len(d['title']) <= 68 and 100 <= len(d['desc']) <= 168, (slug, len(d['title']), len(d['desc']))
    return slug, len(d['title']), len(d['desc'])
if __name__ == '__main__':
    w = sys.argv[1] if len(sys.argv) > 1 else 'all'
    for kind in ('sell', 'buy'):
        if w in (kind, 'all'):
            for c in CITIES + (OC if kind == 'buy' else []): print(*write(kind, c))
