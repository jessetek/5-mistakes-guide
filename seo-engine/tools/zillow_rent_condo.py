#!/usr/bin/env python3
"""Make data/zillow-rent-condo.json from Zillow's three free city files (zillow.com/research/data). python3 zillow_rent_condo.py <condo.csv> <house.csv> <rent.csv>"""
import csv, json, os, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); out = {}
for key, p in zip(('condo', 'house', 'rent'), sys.argv[1:4]):
    for x in csv.DictReader(open(p, encoding='utf8')):
        if x['State'] != 'CA' or x['CountyName'] not in ('Los Angeles County', 'Orange County'): continue
        cols = [c for c in x if c[:2] == '20']; last = cols[-1]; g = lambda y: next((c for c in cols if c[:7] == f'{int(last[:4]) - y}{last[4:7]}'), None)
        v = {a: (float(x[c]) if c and x[c] else None) for a, c in (('now', last), ('y1', g(1)), ('y5', g(5)), ('y10', g(10)))}
        if v['now']: out.setdefault(x['RegionName'], {'county': x['CountyName']})[key] = v
json.dump({'month': last, 'source': 'Zillow Research: ZHVI condo and single family, ZORI all homes plus multifamily, smoothed', 'cities': out}, open(R + '/data/zillow-rent-condo.json', 'w'), indent=0)
print(last, len(out), {k: sum(k in v for v in out.values()) for k in ('condo', 'house', 'rent')})
