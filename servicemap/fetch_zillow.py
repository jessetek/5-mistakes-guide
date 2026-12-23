#!/usr/bin/env python3
"""Update zillow_zhvi.json and zillow_extra.json (the numbers behind the city guides) from Zillow's free files.
    python3 servicemap/fetch_zillow.py /path/to/folder-of-zillow-csvs
Files (zillow.com/research/data, city level): typical value all homes, houses, condos, lower and upper third, 1 to 5 bedrooms, rent.
Also writes seo-engine/data/zillow-city-pages.json (history and ZIP values for the 23 city pages; needs the two ZIP files too).
Already up to date and only need that file? Add --city-pages.
Then run servicemap/refresh_guides.py, which moves only the changed numbers into the live guides. Do NOT run build_guides.py for a
number refresh: it would wipe the sections other tools added later (typical house, property tax, ZIP values, links)."""
import csv, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); D = sys.argv[1]
T = '_uc_sfrcondo_tier_0.33_0.67_sm_sa_month'
F = {'house': 'City_zhvi_uc_sfr_tier_0.33_0.67_sm_sa_month', 'condo': 'City_zhvi_uc_condo_tier_0.33_0.67_sm_sa_month',
     'low': 'City_zhvi_uc_sfrcondo_tier_0.0_0.33_sm_sa_month', 'high': 'City_zhvi_uc_sfrcondo_tier_0.67_1.0_sm_sa_month',
     'rent': 'City_zori_uc_sfrcondomfr_sm_month', **{f'bed{n}': f'City_zhvi_bdrmcnt_{n}{T}' for n in range(1, 6)}}
def rows(name):
    for r in csv.DictReader(open(os.path.join(D, name + '.csv'), encoding='utf8')):
        if r['State'] == 'CA': yield r['RegionName'] + '|' + r['CountyName'], {c: float(v) for c, v in r.items() if c[:2] == '20' and v}
def city_pages():
    """now, 1, 5 and 10 years back for all homes, houses, condos and sizes, plus every ZIP, for the cities that have their own pages."""
    C = {'downey', 'whittier', 'pico rivera', 'long beach', 'cerritos', 'norwalk', 'la mirada', 'bellflower', 'lakewood', 'montebello', 'anaheim', 'garden grove', 'santa ana'}
    def pick(r):
        m = max(c for c in r if c[:2] == '20'); return {t: round(float(r[f'{int(m[:4]) - n}{m[4:]}'])) if r.get(f'{int(m[:4]) - n}{m[4:]}') else None for t, n in (('now', 0), ('y1', 1), ('y5', 5), ('y10', 10))}, m
    out = {}; month = ''
    for key, name in {'all': 'City_zhvi' + T, **F}.items():
        for r in csv.DictReader(open(os.path.join(D, name + '.csv'), encoding='utf8')):
            if r['State'] == 'CA' and r['CountyName'] in ('Los Angeles County', 'Orange County') and r['RegionName'].lower() in C:
                v, month = pick(r); out.setdefault(r['RegionName'].lower().replace(' ', '-'), {'zips': {}})[key] = v
    for r in csv.DictReader(open(os.path.join(D, 'Zip_zhvi' + T + '.csv'), encoding='utf8')):
        if r['State'] == 'CA' and r['CountyName'] in ('Los Angeles County', 'Orange County') and r['City'].lower() in C:
            v, _ = pick(r)
            if v['now']: out[r['City'].lower().replace(' ', '-')]['zips'][r['RegionName']] = v
    json.dump({'source': 'Zillow Research: home value index (ZHVI) and rent index (ZORI), smoothed', 'month': month, 'cities': out}, open(os.path.join(HERE, '..', 'seo-engine', 'data', 'zillow-city-pages.json'), 'w'), indent=1)
    print('city pages file:', len(out), 'cities', month)
city_pages()
if '--city-pages' in sys.argv: sys.exit()
old = json.load(open(os.path.join(HERE, 'zillow_zhvi.json'))); keep = set(old['cities']); out = {}
for k, s in rows('City_zhvi' + T):
    if k in keep and s: out[k] = {d: round(v) for d, v in sorted(s.items())[-122:]}
latest = max(max(v) for v in out.values())
assert latest > old['latest'], f'no newer month than {old["latest"]}'
out = {k: v for k, v in out.items() if max(v) == latest}
ox = json.load(open(os.path.join(HERE, 'zillow_extra.json'))); nx = {}
y1 = f'{int(latest[:4]) - 1}{latest[4:]}'
for key, name in F.items():
    ks = set(ox[key]['cities']); c = {}
    for k, s in rows(name):
        if k not in ks or latest not in s: continue
        c[k] = {'now': round(s[latest]), 'date': latest}
        if key == 'rent': c[k]['y1'] = round(s[y1]) if y1 in s else None
    nx[key] = {'latest': latest, 'cities': c}
    gone = sorted(ks - set(c)); print(key, len(c), 'no new number, kept the older dated one:' if gone else '', gone)
    for k in gone: c[k] = ox[key]['cities'][k]
print('value', len(out), 'dropped:', sorted(keep - set(out))[:6], latest)
json.dump({'latest': latest, 'cities': out}, open(os.path.join(HERE, 'zillow_zhvi.json'), 'w'))
json.dump(nx, open(os.path.join(HERE, 'zillow_extra.json'), 'w'))
