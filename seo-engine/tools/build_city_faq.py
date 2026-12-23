#!/usr/bin/env python3
"""Visible questions and answers for the 47 main city guides (loop 29, 2026-12-15).

Until now these pages had four questions in hidden page data only, so a visitor never saw them.
Numbers: seo-engine/data/redfin-city-stats.json. The rate comes from build_calc_answers.py, which
refresh_rates.py updates every week (it runs this file too). Safe to run again at any time."""
import json, re, statistics as st
from build_calc_answers import PUB, RATE, RATE_DAY, pay, usd, block, FM
from city_crash import answer as crash, zips as byzip
D = json.load(open(PUB.parent / 'seo-engine/data/redfin-city-stats.json')); C = D['cities']; PERIOD = D['period']
MID = round(st.median(v['median_days_on_market'] for v in C.values()))
FHA_TOP = 1249125 / .965   # the highest price an FHA loan with 3.5% down can reach in LA and Orange County, 2026
k1 = lambda n: usd(round(n, -3))
# FAIR Plan home policies by ZIP, its own quarterly file (data/fair-plan-zips.json). Only cities whose ZIP codes are clear-cut.
FP = json.load(open(PUB.parent / 'seo-engine/data/fair-plan-zips.json'))['zips']
ZIPS = {'downey': '90240 90241 90242', 'whittier': '90601 90602 90603 90604 90605 90606', 'pico-rivera': '90660', 'montebello': '90640', 'norwalk': '90650', 'bellflower': '90706', 'la-mirada': '90638', 'cerritos': '90703', 'la-habra': '90631', 'lakewood': '90712 90713 90715',
        'long-beach': '90802 90803 90804 90805 90806 90807 90808 90810 90813 90814 90815', 'cypress': '90630', 'seal-beach': '90740', 'huntington-beach': '92646 92647 92648 92649', 'costa-mesa': '92626 92627', 'fullerton': '92831 92832 92833 92835', 'brea': '92821 92823', 'placentia': '92870', 'yorba-linda': '92886 92887', 'laguna-beach': '92651', 'san-clemente': '92672 92673', 'mission-viejo': '92691 92692', 'fountain-valley': '92708', 'buena-park': '90620 90621', 'diamond-bar': '91765'}
def fair(slug, n):
    z = ZIPS[slug].split(); a, b, c = (sum(FP[x][i] for x in z) for i in (0, 1, 4)); g = round((a / b - 1) * 100)
    last = 'It barely changed in the last year' if abs(g) <= 1 else f'It went {"up" if g > 0 else "down"} {abs(g)}% in the last year'
    return (f'How hard is it to insure a home in {n}?', f'It depends on the house and its wildfire score, so get a quote in the first days of escrow. One sign to watch: in the {n} ZIP code{"s" if len(z) > 1 else ""} I counted, the state backup plan, called the FAIR Plan, had {a:,} home policies in September 2026, up from {c:,} in 2022. {last}.')
# Extra answers for one city only, for a search it already shows up for. Never copy one of these to another city.
LAW = ('California Civil Code 1102', 'https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=CIV&sectionNum=1102')
def extra(slug, d):
    if slug != 'santa-ana': return []
    return [('Can I sell my house as is in Santa Ana?', 'Yes. As is means you sell the house in the shape it is in and you do not plan to make repairs. You still have to tell the buyer what you know is wrong with it. California has a disclosure form for that, and a seller cannot skip it, even when the contract says as is. '
             'You can take one cash offer, or list the house as is and let more buyers see it. I can price both for you, so you see what each one leaves you. <a href="/insights/cash-offer-vs-listing-your-house-los-angeles">Compare a cash offer with listing</a>.'),
            ('How fast can I sell my house in Santa Ana?', f'A cash sale can close in a few weeks, since there is no loan to wait for. On the open market, plan on about {d} days to find a buyer and 30 to 45 days of escrow after that. If you have a date you need to be out by, tell me first and we work back from it. '
             '<a href="/seller-net">See what you would walk away with</a>.')]
def name(slug):
    s = (PUB / f'neighborhoods/{slug}.html').read_text()
    return C[slug]['redfin_name'].replace(', CA', '') if slug in C else re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S)[1]
def join(x): return x[0] if len(x) == 1 else ', '.join(x[:-1]) + ' and ' + x[-1]
for slug, v in C.items():
    f = PUB / f'neighborhoods/{slug}.html'; s = f.read_text(); n = name(slug); p = v['median_sale_price']; d = v['median_days_on_market']
    rel = s[s.index('<section class="related-cities"'):]
    rel = rel[:rel.index('</section>')]   # stop here: the footer city links (added 12-16) are not nearby cities
    near = [x for x in dict.fromkeys(re.findall(r'href="/neighborhoods/([a-z-]+)"', rel)) if x in C and x != slug][:5]
    less = [x for x in near if C[x]['median_sale_price'] < p]; more = [x for x in near if C[x]['median_sale_price'] > p]
    sh = lambda xs: join([f"{name(x)} ({k1(C[x]['median_sale_price'])})" for x in sorted(xs, key=lambda x: C[x]['median_sale_price'])])
    cmpq = f'The median in {n} is {k1(p)}. ' + (f'Homes cost less in {sh(less)}. ' if less else 'It is the lowest priced city in the table above. ') + (f'Homes cost more in {sh(more)}.' if more else 'It is the highest priced city in the table above.')
    pace = 'That is faster than most cities I track' if d <= MID - 5 else 'That is slower than most cities I track' if d >= MID + 5 else 'That is close to normal for the cities I track'
    if p <= FHA_TOP:
        cash = (f'At the median price of {k1(p)}, 3.5% down is about {k1(p * .035)}. Add 2% to 3% for closing costs and you need about {k1(p * .055)} to {k1(p * .065)} in cash. '
                f'The loan payment would be about {usd(pay(p * .965))} a month at {RATE:.2f}%, before property tax, insurance and mortgage insurance.')
    else:
        cash = (f'At the median price of {k1(p)}, 20% down is about {k1(p * .2)}, plus 2% to 3% for closing costs. This price is over the FHA limit, so plan on a conventional or jumbo loan. '
                f'The loan payment would be about {usd(pay(p * .8))} a month at {RATE:.2f}%, before property tax and insurance.')
    page = dict(h=f'{n} home prices, answered',
        lead=f'The median home in {n} sold for {usd(p)} and took {d} days to find a buyer, in the {PERIOD}.',
        table=(['City', 'Median sale', 'Days to sell'], [[name(x), usd(C[x]['median_sale_price']), str(C[x]['median_days_on_market'])] for x in [slug] + near]),
        note=f'Redfin, all home types, {PERIOD}. A median mixes condos and houses, so a three bedroom house can cost more.',
        faq=[(f'How much does a home cost in {n}?', f'The median sale price is {usd(p)} for all home types, in the {PERIOD}. {v["homes_sold_november"]} homes sold there in November.'),
             (f'How do {n} home prices compare with other cities?', cmpq),
             (f'How long does it take to sell a home in {n}?', f'About {d} days to find a buyer, going by the median. {pace}. Then plan on 30 to 45 days of escrow if the buyer has a loan.'),
             *extra(slug, d),
             (f'How much money do I need to buy in {n}?', cash),
             *[x for x in (byzip(slug), crash(slug)) if x],
             *([fair(slug, n)] if slug in ZIPS else []),
             (f'What is my home in {n} worth?', 'Send me the address. I compare it by hand with homes that sold near you and send you a price range within 24 hours. An online estimate has not seen the inside of your home.')],
        more=[(u, t) for u, t in ((f'/first-time-buyer-{slug}', f'First-time buyer guide'), (f'/sell-over-asking-{slug}', 'Selling guide'), ('/about', 'About Jesse')) if (PUB / (u[1:] + '.html')).exists()] + ([('/insights/downey-housing-market', 'Downey housing market')] if slug == 'downey' else []) + [('/valuation', 'Get my home value'), ('/calculator', 'Mortgage calculator')],
        src=[(f'Redfin: {n}', v['url'])] + ([LAW] if extra(slug, d) else []) + ([('Zillow home value index', 'https://www.zillow.com/research/data/')] if crash(slug) else []) + [FM] + ([('California FAIR Plan policies by ZIP code', 'https://www.cfpnet.com/key-statistics-data/')] if slug in ZIPS else []))
    b = block(page).replace('calc-answers:start (seo-engine/tools/build_calc_answers.py)', 'city-faq:start (seo-engine/tools/build_city_faq.py)').replace('calc-answers:end', 'city-faq:end')
    s = re.sub(r'<!-- city-faq:start.*?<!-- city-faq:end -->\n', '', s, flags=re.S)
    # the old hidden-only questions
    s = re.sub(r'<script type="application/ld\+json">\s*\{\s*"@context": "https://schema.org",\s*"@type": "FAQPage",(?:(?!</script>).)*?home valuation in(?:(?!</script>).)*?</script>\n*', '', s, flags=re.S)
    at = min([x for x in (s.find(m) for m in ('<!-- ===================== CTA', '<section class="city-cta"', '<section class="cta-section', '<section class="related-cities"')) if x > 0])
    s = s[:at] + b + s[at:]; assert s.count('"FAQPage"') == 1, (slug, s.count('"FAQPage"')); f.write_text(s)
print(len(C), 'city guides, middle', MID, 'days')
import build_city_meta; build_city_meta.run()
