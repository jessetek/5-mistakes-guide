#!/usr/bin/env python3
"""Rebuild every Zillow data file the articles and tools read, for the newest month in Zillow's free files (zillow.com/research/data).
Usage: python3 seo-engine/tools/zillow_month.py <folder with the csv files> [--check]
Same csv files as servicemap/fetch_zillow.py. Writes seo-engine/data/zillow-{cities,zips,20-years,rent-condo,buy-years}.json.
--check writes nothing: it recomputes the month already on file and prints how far the old numbers are from the recomputed ones.
Next step after writing: python3 seo-engine/tools/zillow_articles.py (moves the numbers inside the article drafts)."""
import csv, json, os, sys
DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data')
T = '_uc_sfrcondo_tier_0.33_0.67_sm_sa_month'; LAOC = ('Los Angeles County', 'Orange County')
def J(n): return json.load(open(f'{DATA}/{n}.json'))
def yb(m, n): return f'{int(m[:4]) - n}{m[4:7]}'
def load(folder, name, keep):
    """rows we need only: {(place, county): {'2026-11': value}}"""
    out = {}
    for r in csv.DictReader(open(f'{folder}/{name}.csv', encoding='utf8')):
        if r['State'] == 'CA' and keep(r): out[(r['RegionName'], r['CountyName'])] = {'_city': r.get('City'), '_rank': int(r['SizeRank']), **{c[:7]: float(v) for c, v in r.items() if c[:2] == '20' and v}, '_days': {c[:7]: c for c in r if c[:2] == '20'}}
    return out
def series(r, upto): return [(m, v) for m, v in sorted((k, v) for k, v in r.items() if k[:2] == '20') if m <= upto]
def back(r, m, rnd=None):
    f = (lambda v: None if v is None else round(v)) if rnd else (lambda v: v)
    return {'now': f(r.get(m)), 'y1': f(r.get(yb(m, 1))), 'y5': f(r.get(yb(m, 5))), 'y10': f(r.get(yb(m, 10)))}
def build(folder, month=None):
    old = {n: J(n) for n in ('zillow-cities', 'zillow-zips', 'zillow-20-years', 'zillow-rent-condo', 'zillow-buy-years')}
    more20 = set(old['zillow-20-years']['more']); near = lambda r: r['CountyName'] in LAOC
    allh = load(folder, 'City_zhvi' + T, lambda r: near(r) or r['RegionName'] in more20)
    S = {k: load(folder, n, near) for k, n in (('house', 'City_zhvi_uc_sfr_tier_0.33_0.67_sm_sa_month'), ('condo', 'City_zhvi_uc_condo_tier_0.33_0.67_sm_sa_month'),
         ('rent', 'City_zori_uc_sfrcondomfr_sm_month'), ('b2', 'City_zhvi_bdrmcnt_2' + T), ('b3', 'City_zhvi_bdrmcnt_3' + T), ('b4', 'City_zhvi_bdrmcnt_4' + T))}
    Z, ZH = load(folder, 'Zip_zhvi' + T, near), load(folder, 'Zip_zhvi_uc_sfr_tier_0.33_0.67_sm_sa_month', near)
    m = month or max(k for r in allh.values() for k in r if k[:2] == '20'); day = next(iter(allh.values()))['_days'][m]
    def R(v): return None if v is None else round(v)
    # 1. cities: value and a year ago, by size
    out = {}
    cities = {g: {} for g in ('cities', 'more')}
    for g in cities:
        for c, o in old['zillow-cities'][g].items():
            k = (c, o['county']); a = allh[k]; n = {'county': o['county'], 'all': R(a[m]), 'all_yr': R(a[yb(m, 1)])}
            for t in ('house', 'b2', 'b3', 'b4'):
                r = S[t].get(k, {}); n[t] = R(r.get(m)); n[t + '_yr'] = R(r.get(yb(m, 1)))
            if 'all_2016' in o: n['all_2016'] = R(a[yb(m, 10)]); n['all_2021'] = R(a[yb(m, 5)])
            cities[g][c] = n
    name = ('January February March April May June July August September October November December').split()[int(m[5:7]) - 1] + ' ' + m[:4]
    out['zillow-cities'] = {'month': name, 'source': old['zillow-cities']['source'], **cities}
    # 2. ZIPs
    z = {}
    for k in old['zillow-zips']['zips']:
        r = next((v for (p, c), v in Z.items() if p == k), {}); h = next((v for (p, c), v in ZH.items() if p == k), {})
        o = old['zillow-zips']['zips'][k]; z[k] = {'city': o['city'], 'county': o['county'], **back(r, m, 1), **({'house': R(h[m])} if m in h else {})}
    d = allh[('Downey', 'Los Angeles County')]
    out['zillow-zips'] = {'source': old['zillow-zips']['source'], 'month': day, 'zips': z, 'downey_months': {k: R(v) for k, v in series(d, m)[-25:]}}
    # 3. since 2006: the peak before the crash, the low after it, and the month the peak came back
    def crash(k, full):
        r = allh[k]; s = series(r, m); days = r['_days']; n = {'county': k[1], **back(r, m)}
        if full: n['y00'] = r.get('2000-' + m[5:7])
        pk = max((v, p) for p, v in s if '2005-01' <= p <= '2008-12') if any('2005-01' <= p <= '2008-12' for p, _ in s) else None
        if pk:
            lo = min((v, p) for p, v in s if pk[1] < p <= '2013-12'); bk = next((p for p, v in s if p > lo[1] and v >= pk[0]), None)
            n.update(pk=[days[pk[1]], pk[0]], lo=[days[lo[1]], lo[0]], back=days[bk] if bk else None)
        else: n.update(pk=None, lo=None, back=None)
        if full: hi = max((v, p) for p, v in s); n['hi'] = [hi[0], days[hi[1]]]
        return n
    o = old['zillow-20-years']
    out['zillow-20-years'] = {'source': o['source'], 'month': day, 'cities': {c: crash((c, v['county']), 1) for c, v in o['cities'].items()},
                              'more': {c: crash((c, v['county']), 0) for c, v in o['more'].items()}}
    # 4. condo, house and rent
    o = old['zillow-rent-condo']; rc = {}
    for c, v in o['cities'].items():
        rc[c] = {'county': v['county'], **{t: back(S[t][(c, v['county'])], m) for t in ('condo', 'house', 'rent') if m in S[t].get((c, v['county']), {})}}
    out['zillow-rent-condo'] = {'month': day, 'source': o['source'], 'cities': rc}
    # 5. what it was worth in set years
    o = old['zillow-buy-years']
    out['zillow-buy-years'] = {'source': f'Zillow Home Value Index, all homes, middle tier, smoothed; city file for {name}', 'month': day,
        'cities': {c: {'county': v['county'], 'now': R(allh[(c, v['county'])].get(m)), **{y: R(allh[(c, v['county'])].get(y)) for y in v if y[:2] in ('19', '20')}} for c, v in o['cities'].items()}}
    return old, out, m
def diff(a, b, path=''):
    if isinstance(a, dict) and isinstance(b, dict):
        for k in sorted(set(a) | set(b)): yield from diff(a.get(k, 'MISSING'), b.get(k, 'MISSING'), f'{path}/{k}')
    elif isinstance(a, list) and isinstance(b, list):
        for i, (x, y) in enumerate(zip(a, b)): yield from diff(x, y, f'{path}[{i}]')
    elif isinstance(a, (int, float)) and isinstance(b, (int, float)):
        if abs(a - b) > .03 * abs(a): yield path, a, b
    elif a != b: yield path, a, b
if __name__ == '__main__':
    if '--check' in sys.argv:
        m = J('zillow-zips')['month'][:7]; old, new, _ = build(sys.argv[1], m)
        for n in old:
            d = list(diff(old[n], new[n])); print(n, len(d), 'fields off by more than 3% or changed'); [print('   ', *x) for x in d[:6]]
    else:
        old, new, m = build(sys.argv[1]); assert m > old['zillow-zips']['month'][:7], 'no newer month'
        for n, d in new.items(): json.dump(d, open(f'{DATA}/{n}.json', 'w'), indent=0 if n == 'zillow-rent-condo' else None)
        print('wrote', len(new), 'files for', m)
