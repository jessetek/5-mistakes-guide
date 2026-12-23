#!/usr/bin/env python3
"""Build seo-engine/data/cities.json from the live city guides (public/neighborhoods/*.html).

The city guides are the site's source of truth for median price, days on market,
population, ZIPs and neighbors. (The guides stopped listing schools in the fair housing cleanup.) Articles must reuse these numbers so the
site never contradicts itself. Re-run after any city guide changes:

    python3 seo-engine/tools/build_cities.py
"""
import html, json, pathlib, re, sys, unicodedata

ROOT = pathlib.Path(__file__).resolve().parents[2]
PUB = ROOT / 'public'
OUT = ROOT / 'seo-engine' / 'data' / 'cities.json'
# Redfin median sale price / days on market behind the guide stats (see servicemap/apply_redfin.py)
REDFIN = ROOT / 'seo-engine' / 'data' / 'redfin-city-stats.json'

# Jesse's farm (CLAUDE.md). Farm cities get priority in topics and agent pages.
FARM = ['downey', 'whittier', 'pico-rivera', 'long-beach', 'cerritos', 'norwalk',
        'la-mirada', 'bellflower', 'la-habra', 'lakewood', 'montebello']


# The guide badge shows these as a range ("90601 - 90606"), so the page only holds the two ends. Full lists live here.
ZIPS = {
    'burbank': ['91501', '91502', '91504', '91505', '91506', '91510', '91521', '91526'],
    'long-beach': ['90802', '90803', '90804', '90805', '90806', '90807', '90808', '90810', '90813', '90814', '90815'],
    'orange': ['92856', '92857', '92859', '92862', '92865', '92866', '92867', '92868', '92869'],
    'pasadena': ['91101', '91103', '91104', '91105', '91106', '91107', '91110', '91182'],
    'whittier': ['90601', '90602', '90603', '90604', '90605', '90606'],
}


def slugify(t):
    t = unicodedata.normalize('NFKD', t).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', t).strip('-')


def clean(t):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', t)).strip()


def main():
    cities = {}
    rf = json.loads(REDFIN.read_text()) if REDFIN.exists() else {'cities': {}}
    for f in sorted((PUB / 'neighborhoods').glob('*.html')):
        s = f.read_text(encoding='utf-8')
        slug = f.stem
        title = clean(re.search(r'<title>(.*?)</title>', s, re.S).group(1))
        # Titles read "Whittier, CA Housing Market: ...". The old split on " Real Estate" broke when titles changed on
        # 2026-12-21 and put "Whittier, CA Housing Market:" into article schema (found 2026-12-23). The name must match the slug.
        name = html.unescape(title).split(', CA')[0].strip()
        if slugify(name) != slug:
            sys.exit(f'build_cities: read the name "{name}" from the title of {f.name}, which does not match its slug. Nothing written.')
        if slug not in rf['cities']:
            continue   # small cities have no median price or days on market, so articles have nothing to quote
        badge = re.search(r'<div class="hero-badge">(.*?)</div>', s, re.S)
        badge = clean(badge.group(1)) if badge else ''
        county = 'Orange County' if 'Orange County' in badge or 'OC' in badge.split('·') else ('LA County' if 'LA County' in badge else '')
        zips = ZIPS.get(slug) or re.findall(r'\b9\d{4}\b', badge)
        stats = {clean(l): clean(n) for n, l in re.findall(r'<div class="nbhd-stat-num">(.*?)</div>\s*<div class="nbhd-stat-label">(.*?)</div>', s, re.S)}
        neighbors = [h.split('/')[-1] for h in re.findall(r'href="(/neighborhoods/[a-z-]+)" class="related-city-card"', s)]
        pages = {
            'guide': f'/neighborhoods/{slug}',
            'first_time_buyer': f'/first-time-buyer-{slug}' if (PUB / f'first-time-buyer-{slug}.html').exists() else None,
            'sell_over_asking': f'/sell-over-asking-{slug}' if (PUB / f'sell-over-asking-{slug}.html').exists() else None,
        }
        cities[slug] = {
            'name': name, 'county': county, 'zips': zips, 'farm': slug in FARM,
            'median_price': stats.get('Median Home Price') or stats.get('Median Sale Price'), 'days_on_market': stats.get('Avg Days on Market') or stats.get('Median Days on Market'),
            'residents': stats.get('Residents'), 'neighbors': neighbors, 'pages': pages,
        }
        r = rf['cities'].get(slug)
        if r and cities[slug]['median_price']:
            cities[slug].update({
                'median_sale_price': r['median_sale_price'], 'median_days_on_market': r['median_days_on_market'],
                'median_source': f"Redfin median sale price and median days on market, {rf['period']} (fetched {rf['fetched']})",
                'median_as_of': '2026-11-30', 'median_source_url': r['url'],
            })
    holes = [f'{c}: {k}' for c, v in cities.items() for k in ('name', 'zips', 'median_price', 'days_on_market', 'residents', 'neighbors') if not v[k]]
    if holes:
        print('WARN empty fields:', ', '.join(holes))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({'_source': 'public/neighborhoods/*.html (site source of truth)', 'farm_order': FARM, 'cities': cities}, indent=1) + '\n')
    print(f'{len(cities)} cities -> {OUT.relative_to(ROOT)}')


if __name__ == '__main__':
    main()
