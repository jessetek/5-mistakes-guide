#!/usr/bin/env python3
"""The guide lists on /buyer, /seller, /sellers and the 11 city agent pages (2026-12-15). One place to edit them.
Safe to run again: python3 seo-engine/tools/guide_blocks.py. Style is .kb-guides in public/css/kb.css."""
import os, re, sys
PUB = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'public')
I = lambda s, t: (f'/insights/{s}', t)
COST = ('What it costs', [I('cost-to-sell-a-house-los-angeles-county', 'Cost to sell, by city'), I('transfer-tax-by-city-los-angeles-orange-county', 'Transfer tax in your city'), I('capital-gains-tax-selling-a-house-los-angeles-orange-county', 'Tax on your profit'), ('/seller-net', 'What you walk away with')])
READY = ('Getting ready', [I('city-inspection-before-selling-a-house-los-angeles-county', 'Does your city inspect first?'), I('selling-a-house-in-downey-timeline', 'How long it takes'), I('seller-pricing-strategy-socal', 'How to price it'), I('how-to-choose-a-real-estate-agent-in-downey', 'How to choose an agent')])
LIFE = ('When life changes', [I('selling-house-in-a-divorce-california', 'Selling in a divorce'), I('inherited-house-sale-la-county', 'Selling an inherited house'), I('selling-a-house-with-tenants-california', 'Selling with tenants'), I('buy-and-sell-at-the-same-time-socal', 'Buy and sell at once')])
MONEY = ('What you can afford', [I('income-needed-to-buy-a-house-los-angeles-orange-county', 'Income needed by city'), I('property-tax-rate-by-city-los-angeles-county', 'Property tax rate by city'), I('la-county-closing-costs-2026', 'Closing costs'), I('who-pays-buyers-agent-california', 'Who pays your agent'), I('rent-vs-buy-by-city-los-angeles-orange-county', 'Rent or buy')])
LOAN = ('Your loan', [I('fha-vs-conventional-los-angeles-orange-county', 'FHA or conventional'), I('down-payment-assistance-california', 'First-time buyer programs'), I('buyer-deep-dive-pre-approval-vs-pre-qual', 'Pre-approval or pre-qual'), I('2027-loan-limits-los-angeles-orange-county', '2027 loan limits'), I('itin-home-loan-los-angeles-orange-county', 'Buying with an ITIN')])
WHERE = ('Where to look', [I('home-prices-by-city-southeast-la-orange-county', 'Home prices by city'), I('home-values-by-zip-code-los-angeles-orange-county', 'Home values by ZIP code'), I('house-age-size-lot-size-pools-by-city-los-angeles-county', 'House size, lots and pools'), I('condo-vs-house-prices-los-angeles-orange-county', 'Condo or house'), I('california-fair-plan-home-insurance-buyers', 'Home insurance')])
def block(h, groups):
    g = ''.join(f'<div class="kb-g"><h3>{t}</h3><ul>' + ''.join(f'<li><a href="{u}">{x}</a></li>' for u, x in L) + '</ul></div>' for t, L in groups)
    for _, L in groups:
        for u, _x in L: assert os.path.exists(PUB + u + '.html'), u
    return f'<!-- guides:start -->\n<section class="kb-guides" aria-label="{h}"><h2>{h}</h2><div class="kb-gs">{g}</div></section>\n<!-- guides:end -->\n\n'
def put(page, b, before):
    f = f'{PUB}/{page}.html'; s = open(f, encoding='utf8').read(); t = re.sub(r'<!-- guides:start -->.*?<!-- guides:end -->\n\n', '', s, flags=re.S); assert before in t, (page, before)
    i = t.rindex(before) if page.startswith('real') else t.index(before); t = t[:i] + b + t[i:]
    if t != s: open(f, 'w', encoding='utf8').write(t); return 1
    return 0
n = put('buyer', block('Guides for buyers', [MONEY, LOAN, WHERE]), '<section class="reviews-strip-embed"')
HARD = ('Tricky sales', [I('cash-offer-vs-listing-your-house-los-angeles', 'Cash offer or list it'), I('selling-a-house-with-unpermitted-work-california', 'Unpermitted work'), I('selling-a-house-with-solar-panels-california', 'Selling with solar'), I('behind-on-mortgage-payments-california', 'Behind on payments')])
for p in ('seller', 'sellers'): n += put(p, block('Guides for sellers', [COST, READY, LIFE, HARD]), '<section class="reviews-strip-embed"')
for c in 'bellflower cerritos downey la-habra la-mirada lakewood long-beach montebello norwalk pico-rivera whittier'.split(): n += put('real-estate-agent-' + c, block('Good to know first', [('If you are selling', COST[1][:3] + READY[1][:1] + READY[1][3:]), ('If you are buying', MONEY[1][:2] + MONEY[1][3:4] + WHERE[1][:2]), LIFE]), '<section class="cta-section')
print(n, 'pages changed')
