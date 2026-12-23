#!/usr/bin/env python3
"""Builds the 10 farm-city seller pages and 10 first-time buyer pages.
  python3 seo-engine/tools/build_city_pages.py sell|buy|all
GENERATED: edit seo-engine/data/city_copy.py (words) or the data files, then rerun. Never edit the html.
Why: the old pages were 91% identical and led with "$30K+ over asking", which was one sale. These lead with a
sourced answer for that city. Values by bedroom come from the neighborhood guides (Zillow index).
Prices inside the copy are tokens ({condo}, {med@downey}; list in city_copy_market.py), filled here. If a sentence says "up" and the
new number is down, the build stops and names the sentence: rewrite it, then rerun."""
import html, json, os, re, sys
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')); P = R + '/public/'
sys.path.insert(0, R + '/seo-engine/data')
from city_copy import BUY, SELL, SRC
from city_copy_extra import PREP, HOMES   # city-only sections, 2026-12-20
from city_copy_market import SELL_MORE, BUY_MORE, SELL_FAQ, BUY_FAQ   # price history, ZIP, size and next-door sections, 2026-12-23
RF = json.load(open(R + '/seo-engine/data/redfin-city-stats.json'))
_r = re.search(r"RATE, RATE_DAY = ([\d.]+), '([^']+)'", open(R + '/seo-engine/tools/build_calc_answers.py').read()); RATE, RATE_WK = float(_r[1]) / 100, _r[2]   # one rate for the whole site
ZC = json.load(open(R + '/seo-engine/data/zillow-city-pages.json')); _mo = ('', 'January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December')
MONTH = f"{_mo[int(ZC['month'][5:7])]} {ZC['month'][:4]}"; ZC = ZC['cities']
UPDATED, ISO = 'December 23, 2026', '2026-12-23'
SHORT = {'Condo or townhome': 'Condo', '2 bedroom home': '2 bed', '3 bedroom home': '3 bed', 'Single-family house': 'House'}
CITIES = list(SELL); OC = [c for c in BUY if c not in SELL]; esc = lambda s: html.escape(s, quote=False)
NAME = lambda c: c.replace('-', ' ').title()
money = lambda n: f'${round(n):,}'
# Comparison articles each city page links to (kept here so a rebuild never drops them).
_DN, _DW, _WL = ('/insights/downey-vs-norwalk-where-to-buy', 'Downey vs Norwalk'), ('/insights/downey-vs-whittier-where-to-buy', 'Downey vs Whittier'), ('/insights/whittier-vs-la-mirada-where-to-buy', 'Whittier vs La Mirada')
_BL, _PM = ('/insights/bellflower-vs-lakewood-where-to-buy', 'Bellflower vs Lakewood'), ('/insights/pico-rivera-vs-montebello-where-to-buy', 'Pico Rivera vs Montebello')
VS = {'downey': [_DN, _DW], 'norwalk': [_DN], 'whittier': [_WL, _DW], 'la-mirada': [_WL], 'bellflower': [_BL], 'lakewood': [_BL], 'pico-rivera': [_PM], 'montebello': [_PM]}
def k(n): return f'${n/1e6:.2f} million' if round(n, -3) >= 1e6 else f'${round(n/1000)},000'
an = lambda v: ('an ' if re.match(r'\$(8|11,|18,)', k(v)) else 'a ') + k(v)
_f = RATE / 12 / (1 - (1 + RATE / 12) ** -360)
def val(x, c):
    """One number for a token: condo, condo.y5, zip.90240, med, days, sold, each with an optional @city."""
    x, _, o = x.partition('@'); c = o or c; key, _, y = x.partition('.')
    if key == 'zip': return ZC[c]['zips'][y]['now']
    if key in ('med', 'days', 'sold'): r = RF['cities'][c]; return r['median_sale_price'] if key == 'med' else r['median_days_on_market'] if key == 'days' else next(v for q, v in r.items() if q.startswith('homes_sold'))
    v = ZC[c][key][y or 'now']; assert v, (c, x); return v
def fill(t, c):
    def one(m):
        x = m[1]
        if x == 'month': return MONTH
        if x == 'period': return RF['period']
        if x == 'mon': return RF['period'].split()[-2]
        if '^' in x:
            a_, w = x.split('^'); y, _, want = w.partition('='); a_, _, o = a_.partition('@'); g = (val(a_, o or c) / val(f'{a_}.{y}', o or c) - 1) * 100
            got = 'flat' if abs(g) < .5 else 'up' if g > 0 else 'down'
            assert got == want, f'{c}: the copy says {want} but {x} is now {g:+.1f}%. Rewrite: {t[:160]}'
            return got if got == 'flat' else f'{got} {abs(g):.0f}%'
        if ':' in x:
            fn, a_ = x.split(':')
            if fn == 'loan': return money(round(float(a_) / _f, -3))
            if fn == 'less': return money(round(float(a_) * _f, -1))
            v = val(a_, c); v = round(v, -3) if a_.split('@')[0] in ('condo', 'house') else v; L = v * .965   # same rounding as the price table, so both show one number
            if fn == 'half': q = (RATE - .005) / 12; return money(round(L * (_f - q / (1 - (1 + q) ** -360)), -1))
            return money(round({'dp': v * .035, 'pay': L * _f, 'mo': L * _f + v * .001}[fn], -2 if fn == 'dp' else -1))
        q = re.fullmatch(r'([\w.]+(?:@[a-z-]+?)?)-((?:house|condo|all|bed\d|low|high|med|zip)[\w.]*(?:@[a-z-]+)?)', x)
        if q and q[1] not in ('long', 'la'):
            d = round(val(q[1], c), -3) - round(val(q[2], c), -3); assert d > 0, f'{c}: {x} is now {d:,}. Rewrite: {t[:160]}'; return money(d)
        v = val(x, c); return str(v) if x.split('@')[0] in ('days', 'sold') else money(v) if x.split('@')[0].split('.')[0] == 'rent' else k(v)
    return re.sub(r'\{([a-z][^{}]*)\}', one, t)
def deep(o, c): return fill(o, c) if isinstance(o, str) else {q: v if q.endswith('_url') else deep(v, c) for q, v in o.items()} if isinstance(o, dict) else type(o)(deep(v, c) for v in o) if isinstance(o, (list, tuple)) else o
def more_html(secs, c):
    out = ''
    for h_, tb, paras in secs:
        z = ZC[c]; pc = lambda v: f"{(v['now'] / v['y1'] - 1) * 100:+.1f}%" if v.get('y1') else 'n/a'; s1 = lambda v: k(v) if v < 1e6 else f'${v/1e6:.2f}M'
        if tb == 'trend': t = row('Typical value', 'House', 'Condo', tag='th') + ''.join(row(l, s1(z['house'][y]), s1(z['condo'][y])) for l, y in (('10 years ago', 'y10'), ('5 years ago', 'y5'), ('1 year ago', 'y1'), (MONTH, 'now')))
        elif tb == 'beds': t = row('Size', 'Typical value', 'One year', tag='th') + ''.join(row(f'{n} bedroom', s1(z[f'bed{n}']['now']), pc(z[f'bed{n}'])) for n in (2, 3, 4, 5) if z.get(f'bed{n}', {}).get('now'))
        elif tb == 'zips': t = row('ZIP code', 'Typical home', 'One year', tag='th') + ''.join(row(q, s1(v['now']), pc(v)) for q, v in sorted(z['zips'].items(), key=lambda i: -i[1]['now']))
        elif tb: t = row('City', 'Condo', '2 bed', 'House', tag='th') + ''.join(row(NAME(o), *((lambda v: s1(v) if v >= 999500 else f'${v/1e3:.0f}K')(ZC[o][q]['now']) for q in ('condo', 'bed2', 'house'))) for o in [c] + tb[1:])
        else: t = ''
        out += f'<h2>{esc(h_)}</h2>\n' + (f'<table>{t}</table>\n<p><small>Zillow home value index, {MONTH}.</small></p>\n' if t else '') + ''.join(f'<p>{esc(x)}</p>\n' for x in paras)
    return out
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
CASE_CITY = {'garcia': 'downey', 'maria': 'whittier', 'aaron': 'la-mirada', 'carlos': 'pico-rivera'}
CASE_SHORT = {'garcia': 'The Garcias sold in Downey for $32,000 over asking in 14 days.', 'maria': 'Maria sold in Whittier for $841,000, well past the Zillow estimate.',
              'aaron': 'Aaron won a La Mirada home on his fifth try, with an FHA loan.', 'carlos': 'Carlos bought in Pico Rivera with an ITIN loan.'}
def case_html(key, c, title):
    cu, cn, ct = CASE[key]
    if CASE_CITY[key] == c: return f'<h2>{title}</h2>\n<p><strong>{cn}.</strong> {ct} {a(cu, "Read how it went")}.</p>'
    return f'<p class="post-case">Nearby: {CASE_SHORT[key]} {a(cu, "Read the story")}.</p>'
def section(h, items): return f'<h2>{esc(h)}</h2>\n' + ''.join(f'<p><strong>{esc(x)}</strong> {esc(y)}</p>' for x, y in items)
ASSESSOR = ('https://portal.assessor.lacounty.gov/', 'LA County Assessor: 2026 roll, houses, condos, year built, lots and ADUs')
AUDITOR = ('https://auditor.lacounty.gov/faqs/', 'LA County Auditor-Controller: tax rates by area, 2026-27')
def row(*c, tag='td'): return '<tr>' + ''.join(f'<{tag}>{x}</{tag}>' for x in c) + '</tr>'
def a(u, t): return f'<a href="{u}">{t}</a>'
def sell(c):
    d, s, n = deep(SELL[c], c), SRC[c], NAME(c); m, days, period, url = med(c); beds, house, condo, rent = vals(c)
    com, es, tlo, thi, tx = m * .0508, 250 + m * .002, m * .00175, m * .0035, m * .0011; lo, hi = com + es + tlo + tx, com + es + thi + tx
    r = [row('Number', n, tag='th'), row('Median sale price', money(m) if m % 1000 else k(m)), row('Median days on market', days)]
    if s.get('over'): r.append(row('Sold over asking', f"{s['over']} <span>({s['when']})</span>"))
    if s.get('under'): r.append(row('Sold under asking', s['under']))
    if s.get('cut'): r.append(row('Had a price cut', s['cut']))
    if s.get('ratio'): r.append(row('Sale price vs asking, average', s['ratio']))
    r += [row('Typical house', k(house)), row('Typical condo or townhome', k(condo))]
    faq = list(d['faq']) + deep(SELL_FAQ.get(c, []), c)
    if s.get('over'):
        faq.insert(0, (f'How many {n} homes sell over asking?', f"{s['over']} in {s['when']}, " + (f"with {s['under']} under asking (Zillow)." if s.get('under') else f"while {s['cut']} had a price cut (Redfin).") + ' The rest sold at the asking price or close to it. The share moves with the season, so check the last 30 days before you list.'))
    faq.append((f'How much does it cost to sell a house in {n}?', f"About {money(round(lo, -2))} to {money(round(hi, -2))} on {an(m)} sale if you pay both agents at the California average. That covers commission, your side of escrow, the owner's title policy and the county transfer tax. Repairs and your mortgage payoff are separate."))
    body = f'''<p>{esc(d['over'])}</p>
<h2>{n} home prices right now</h2>
<table>{''.join(r)}</table>
<p>Median price and days on market are from Redfin for the {period}. House and condo values are the Zillow index for {MONTH}. For prices by bedroom, see the {a('/neighborhoods/' + c, n + ' city guide')}.</p>
<h2>{d['areas_h']}</h2>
{''.join(f'<p><strong>{esc(x)}</strong> {esc(y)}</p>' for x, y in d['areas'])}
<h2>What trips up {n} sellers</h2>
<ul>{''.join(f'<li><strong>{esc(x)}</strong> {esc(y)}</li>' for x, y in d['trip'])}</ul>
{section(*deep(PREP[c], c))}
{more_html(deep(SELL_MORE[c], c), c)}<h2>What selling costs on {an(m)} home</h2>
<table>{row('Cost', 'Amount', tag='th')}{row('Both agents, 5.08%', money(com))}{row('Escrow, your side', money(es))}{row('Title policy', f'{money(tlo)} to {money(thi)}')}{row('County transfer tax', money(tx))}{row('<strong>Total</strong>', f'<strong>{money(lo)} to {money(hi)}</strong>')}</table>
<p>{n} adds no city transfer tax. Your own numbers: the {a('/seller-net', 'net proceeds calculator')}.</p>
{case_html(d['case'], c, 'A real ' + n + ' sale')}'''
    more = d['more'] + [('/about', 'About Jesse'), ('/insights/property-tax-when-you-buy-sell-or-inherit-los-angeles-county', 'Property tax when you sell')]
    src = ([(s['url'], s['src'])] if s.get('url') else []) + ([(url, f'Redfin: {n} housing market, {RF["period"]}')] if s.get('url') != url else []) + [(f'https://www.zillow.com/research/data/', 'Zillow Research: home value index, ' + MONTH), ASSESSOR, AUDITOR, CLEVER, LAV, ESC, TIT]
    over = s.get('over')
    title = f'Sell Your {n} Home Over Asking: Real 2026 Numbers'
    desc = (f"{over} of {n} homes sold over asking in {s['when'].replace('the three months ending ', 'late ').replace('late November', 'fall')}. " if over else f'Do {n} homes sell over asking? The honest 2026 answer. ') + f'See the median price, days on market, what selling costs and what to fix first.'
    return dict(h1=f'Sell your {n} home over asking. Here is what it takes.', sub=f'Real {n} numbers, what selling costs, and what buyers here pay extra for.', title=title, desc=desc, answer=d['answer'], body=body, faq=faq, more=more, src=src, b1=('/valuation', 'Get my home value report →'), b2=('/seller-net', 'See what I keep →'), crumb=f'Sell your {n} home')
def buy(c):
    d, s, n = deep(BUY[c], c), SRC[c], NAME(c); m, days, period, url = med(c); beds, house, condo, rent = vals(c)
    def pay(p): L = p * .965; i = RATE / 12; return L * i / (1 - (1 + i) ** -360)
    lines = sorted([('Condo or townhome', condo), ('2 bedroom home', beds.get(2)), ('3 bedroom home', beds.get(3)), ('Single-family house', house)], key=lambda x: x[1])
    t = row('Home', 'Value', '3.5% down', 'Monthly', tag='th') + ''.join(row(SHORT[x], k(v) if v < 1e6 else f'${v/1e6:.2f}M', money(v * .035), money(round(pay(v) + v * .012 / 12, -1))) for x, v in lines)
    ck = 'carlos' if c in ('pico-rivera', 'montebello', 'santa-ana') else 'aaron'; low = lines[0]
    faq = list(d['faq']) + deep(BUY_FAQ[c], c) + [(f'How much money do I need to buy my first home in {n}?', f"At 3.5% down, about {money(round(low[1] * .035, -2))} on a typical {low[0].lower()} at {k(low[1])}. Closing costs come on top, so ask your lender for a written estimate early. A state loan can cover some or all of the down payment if you qualify.")]
    body = f'''<h2>What a first home costs in {n}</h2>
<table>{t}</table>
<p>Zillow values, {MONTH}. Monthly is a 30 year loan at {RATE*100:.2f}% (Freddie Mac, week of {RATE_WK}) plus about 1.2% property tax; insurance and HOA are extra. Typical rent in {n}: {money(rent)} a month. Your own numbers: the {a('/calculator', 'mortgage calculator')}.</p>
<h2>Where to start looking in {n}</h2>
{''.join(f'<p><strong>{esc(x)}</strong> {esc(y)}</p>' for x, y in d['where'])}
{section(*deep(HOMES[c], c))}
{more_html(deep(BUY_MORE[c], c), c)}<h2>Down payment help that works in {n}</h2>
<p><strong>From the city or county.</strong> {esc(d['city_help'])}</p>
<p><strong>From the state.</strong> CalHFA MyHome and GSFA Platinum work in {n} too{', and Orange County has a Mortgage Credit Certificate' if c in OC else ''}. Programs open and close all year, so the {a('/insights/down-payment-assistance-california', 'full list with what is funded now')} is the place to check.</p>
<h2>One thing to know before you shop here</h2>
<p>{esc(d['tip'])}</p>
{case_html(ck, c, 'A real first purchase in ' + n)}'''
    more = [(f'/neighborhoods/{c}', f'{n} city guide: prices, schools and parks'), ] + ([('/#service-map', 'See every city on the map')] if c not in OC else [(f'/first-time-buyer-{o}', f'First-time buyer help in {NAME(o)}') for o in OC if o != c]) + VS.get(c, []) + [('/insights/income-needed-to-buy-a-house-los-angeles-orange-county', f'Income needed to buy in {n}'), ('/insights/down-payment-assistance-california', 'All down payment programs, open and closed'), ('/rates', 'This week\'s mortgage rates')]
    src = ([ASSESSOR, AUDITOR] if c not in OC else []) + [(d['city_url'], d['city_src']), ('https://www.calhfa.ca.gov/homebuyer/programs/myhome.htm', 'CalHFA: MyHome assistance'), ('https://calhfa.ca.gov/dream/', 'CalHFA: Dream For All'), ('https://www.gsfahome.org/programs/dpa/platinum.shtml', 'Golden State Finance Authority: Platinum program'), *([('https://www.ocgov.com/residents/mortgage-credit-certificate-program', 'County of Orange: Mortgage Credit Certificate')] if c in OC else []), FRED, ('https://www.zillow.com/research/data/', 'Zillow Research: home value and rent index, ' + MONTH), (url, f'Redfin: {n} housing market')]
    return dict(h1=f'Buying your first home in {n}.', sub=f'What it costs, where to start looking, and which help is open today.', title=f'First-Time Home Buyer in {n}, CA: 2026 Guide', desc=f'First home in {n}, CA? See what a condo, 2 bedroom and house cost, the monthly payment at 3.5% down, and which down payment programs are open now.', answer=d['answer'], body=body, faq=faq, more=more, src=src, b1=('/zoom', 'Book my 15-min call'), b2=('/insights/income-needed-to-buy-a-house-los-angeles-orange-county', 'What income do I need? →'), crumb=f'First-time buyer in {n}')
def write(kind, c):
    d = (sell if kind == 'sell' else buy)(c); slug = ('sell-over-asking-' if kind == 'sell' else 'first-time-buyer-') + c; f = P + slug + '.html'; n = NAME(c); h = open(f).read(); U = 'https://jessetek.net/' + slug
    q = lambda s: html.escape(s, quote=True)
    h = re.sub(r'<title>.*?</title>', f"<title>{q(d['title'])}</title>", h, count=1, flags=re.S)
    for attr, v in (('name="description"', 'desc'), ('property="og:title"', 'title'), ('property="og:description"', 'desc'), ('name="twitter:title"', 'title'), ('name="twitter:description"', 'desc')):
        h, x = re.subn(rf'(<meta {attr} content=")[^"]*', lambda m: m[1] + q(d[v]), h); assert x == 1, (slug, attr)
    if '.post-body{' not in h: h = h.replace('<style id="navPally">', STYLE + '\n<style id="navPally">', 1)
    h = re.sub(r'<style[^>]*>\.post-body td span.*?</style>\n', '', h); h = h.replace('<style id="navPally">', '<style>.post-body td span{color:var(--text3);font-size:13px}.post-more a{display:inline-block;margin:0 14px 8px 0}@media(max-width:640px){.post-body table{font-size:13.5px}.post-body th,.post-body td{padding:12px 9px}.post-body td span{display:block;font-size:12px;white-space:normal}}</style>\n<style id="navPally">', 1)
    # tables fill their card on phones (the old display:block left a blank strip on the right of narrow ones)
    h = h.replace('.post-body table{display:block;overflow-x:auto;-webkit-overflow-scrolling:touch;white-space:nowrap;font-size:14px}', '.post-body table{font-size:14px;line-height:1.35}')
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
