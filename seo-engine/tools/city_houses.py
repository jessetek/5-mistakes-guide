#!/usr/bin/env python3
"""City guides: "The houses in <city>" block (age, size, lot, pools) and the property tax rate, from data/la-county-houses.json (2026-12-15).
LA County cities only. Safe to run again after new data: python3 seo-engine/tools/city_houses.py"""
import glob, json, os, re
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PUB = os.path.join(os.path.dirname(R), 'public')
D = json.load(open(R + '/data/la-county-houses.json'))['cities']; Z = json.load(open(R + '/data/zillow-20-years.json'))['cities']
n0 = lambda v: f'{v:,.0f}'; z = {k.lower().replace('ñ', 'n').replace(' ', '-'): v for k, v in Z.items()}; done = []; skip = []
AGE = '/insights/house-age-size-lot-size-pools-by-city-los-angeles-county'; TAX = '/insights/property-tax-rate-by-city-los-angeles-county'
by = {c.lower().replace(' ', '-'): s for c, s in D.items()}
for f in sorted(glob.glob(PUB + '/neighborhoods/*.html')):
    k = os.path.basename(f)[:-5]; s = by.get(k); t = open(f, encoding='utf8').read()
    if not s: continue
    if not s.get('sqft') or s['houses'] < 300 or k not in z or '<!-- hub: rent vs own -->' not in t: skip.append(k); continue
    city = re.search(r'<h3>Renting in ([^<]+)</h3>', t); city = city[1] if city else k.replace('-', ' ').title(); p = z[k]['now']
    one = round(s['rate_lo'], 2) == round(s['rate_hi'], 2) or s['rate_share'] >= 99
    pool = f"{s['pool']:.0f}%" if s['pool'] >= 1 else 'Under 1%'
    rng = 'Nearly every home has the same rate.' if s['rate_share'] >= 95 or one else f"{s['rate_share']}% of homes pay that. Others run from {s['rate_lo']:.2f}% to {s['rate_hi']:.2f}%, so check the address."
    old = f"{s['pre60']}% were built before 1960." if s['pre60'] >= 5 else f"{s['new']}% were built in 2000 or later." if s['new'] >= 10 else 'Almost none were built before 1960.'
    b = f"""<!-- houses:start -->
<section class="hub-section hub-tight">
  <div class="hub-inner">
    <div class="hub-grid2"><div class="hub-card reveal">
        <h3>The typical house in {city}</h3>
        <div class="hub-duo"><div><span>Built</span><b>{s['year']}</b></div><div><span>Square feet</span><b>{n0(s['sqft'])}</b></div></div>
        <div class="hub-duo"><div><span>Lot, square feet</span><b>{n0(s['lot'])}</b></div><div><span>Have a pool</span><b>{pool}</b></div></div>
        <p class="hub-sub">The middle of {s['houses']:,} houses in county records, 2026. {old} <a href="{AGE}">Compare every city</a></p>
      </div><div class="hub-card reveal">
        <h3>Property tax in {city}</h3>
        <div class="hub-duo"><div><span>Most homes pay</span><b>{s['rate']:.2f}%</b></div><div><span>Typical year</span><b>${round(p * s['rate'] / 100, -2):,.0f}</b></div></div>
        <p class="hub-sub">{rng} This is the 2026 to 2027 county rate, before flat charges like sewer and trash. Your bill uses the price you pay, not the seller's old value. <a href="{TAX}">See every city's rate</a></p>
      </div></div>
  </div>
</section>
<!-- houses:end -->

"""
    t = re.sub(r'<!-- houses:start -->.*?<!-- houses:end -->\n\n', '', t, flags=re.S); t = t.replace('<!-- hub: rent vs own -->', b + '<!-- hub: rent vs own -->', 1)
    open(f, 'w', encoding='utf8').write(t); done.append(k)
print(len(done), 'guides updated; skipped', skip)
