#!/usr/bin/env python3
"""Links each city guide to the articles that use that city's numbers. Safe to run again: it replaces its own line.
Run from landing-page: python3 seo-engine/tools/link_cities.py"""
import json,re
from pathlib import Path
R=Path(__file__).resolve().parents[2]; D=json.load(open(R/'seo-engine/data/zillow-oct-2026.json')); Z,X=D['cities'],D['more']
INC=['Pico Rivera','Norwalk','Bellflower','Whittier','Montebello','Long Beach','Santa Ana','Lakewood','Downey','La Mirada','La Habra','Anaheim','Garden Grove','Fullerton','Cerritos']
VS={'bellflower':[('bellflower-vs-lakewood','Bellflower vs Lakewood')],'lakewood':[('bellflower-vs-lakewood','Bellflower vs Lakewood')],'pico-rivera':[('pico-rivera-vs-montebello','Pico Rivera vs Montebello')],'montebello':[('pico-rivera-vs-montebello','Pico Rivera vs Montebello')]}
a=lambda u,t:f'<a href="{u}" style="color:var(--blue);font-weight:500">{t}</a>'
n=0
for c,z in {**Z,**X}.items():
    s=c.lower().replace(' ','-'); f=R/f'public/neighborhoods/{s}.html'
    if not f.exists(): continue
    if c in Z: t=f'See {c} next to 33 other cities in my '+a('/insights/home-prices-by-city-southeast-la-orange-county','home price table')+'.'
    else: t=f'Comparing {c} with other places? I picked '+a('/insights/best-socal-cities-to-buy-2026','the best SoCal cities to buy in by what you need')+'.'
    if c in INC: t+=' Then check '+a('/insights/income-needed-to-buy-a-house-los-angeles-orange-county',f'the income it takes to buy in {c}')+'.'
    for u,l in VS.get(s,[]): t+=' Torn between two? Read '+a(f'/insights/{u}-where-to-buy',l)+'.'
    if z['county'][0]=='L': t+=' Already own here? Here is '+a('/insights/property-tax-when-you-buy-sell-or-inherit-los-angeles-county','what happens to the property tax when a home sells or is inherited')+'.'
    p=f'<p class="city-data-links" style="font-size:15px;color:var(--text2);line-height:1.65;margin:0 0 14px">{t}</p>'
    h=o=f.read_text(); h=re.sub(r'\n *<!-- data-links -->.*?<!-- /data-links -->','',h,flags=re.S)
    if 'class="city-next-links"' in h: h=re.sub(r'(<p class="city-next-links".*?</p>)',lambda m:m[1]+f'\n    <!-- data-links -->{p}<!-- /data-links -->',h,count=1,flags=re.S)
    else:
        i=h.rfind('<section class="cta-section')
        if i<0: i=h.rfind('<footer')   # 13 older guides have no closing call block
        assert i>0,s
        h=h[:i].rstrip('\n')+f'\n<!-- data-links --><section style="background:var(--bg);padding:40px 22px 0;text-align:center"><div style="max-width:780px;margin:0 auto">{p}</div></section><!-- /data-links -->\n'+h[i:]
    if h!=o: f.write_text(h); n+=1
print(n,'city guides linked')
