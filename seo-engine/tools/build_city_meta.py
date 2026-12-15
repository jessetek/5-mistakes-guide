#!/usr/bin/env python3
"""Search description for the 47 main city guides, built from the Redfin number (2026-12-15).
Replaces the meta, og and twitter text and the same text in the page data. Safe to run again after the Redfin file changes."""
import json, re, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]; D = json.load(open(ROOT / 'seo-engine/data/redfin-city-stats.json')); MON = D['period'].split('ending ')[-1]
def k(n): return f'${n/1e6:.2f}M' if n >= 999500 else f'${round(n/1000)}K'
def run():
    for slug, v in D['cities'].items():
        f = ROOT / f'public/neighborhoods/{slug}.html'; s = o = f.read_text(); n = v['redfin_name'].replace(', CA', '')
        new = f"{n}, CA homes sell for a median of {k(v['median_sale_price'])} in about {v['median_days_on_market']} days (Redfin, {MON}). Compare nearby cities and payments with Realtor Jesse Onate."
        old = set(re.findall(r'<meta (?:name|property)="(?:og:|twitter:)?description" content="([^"]*)"', s))
        s = re.sub(r'(<meta (?:name|property)="(?:og:|twitter:)?description" content=")[^"]*', lambda m: m[1] + new, s)
        for x in old:
            for y in {x, x.replace('ñ', '\\u00f1'), x.replace('&#39;', "'"), x.replace('&#39;', "'").replace('ñ', '\\u00f1'), x.replace('&amp;', '&')}: s = s.replace(f'"description": "{y}"', f'"description": "{new}"')
        s = re.sub(r'"description": ?"[^"]*(?:realtor|Realtor) Jesse O(?:ñ|\\u00f1)ate[^"]*"|"description": ?"[^"]*Jesse O(?:ñ|\\u00f1)ate is (?:a|your) local[^"]*"', lambda m: f'"description": "{new}"', s)
        if s != o: f.write_text(s)
        left = re.findall(r'"description": ?"([^"]*)"', s); bad = [x for x in left if x != new]
        if bad: print(slug, len(new), 'other:', [b[:150] for b in bad][:2])
if __name__ == '__main__': run()
