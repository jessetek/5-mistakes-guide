#!/usr/bin/env python3
"""City guide corrections for places and names that came in wrong from OpenStreetMap and Wikidata (2026-12-15).
REMOVE: closed for good, private homes, or not a real place. Fixes the text, the list, the map data and servicemap/places.json.
Add to these tables and run again. Safe to run more than once."""
import re, json, html, glob
P = 'public/neighborhoods/%s.html'
REMOVE = {'irwindale': ['Toyota Speedway at Irwindale'],            # last race Dec 21, 2024, then demolished
          'westminster': ['Westminster Mall'],                      # closed Oct 29, 2025
          'altadena': ["Dilan's Home (Beverly Hills 90210)", 'Walsh Home (Beverly Hills 90210)'],  # private homes
          'temescal-valley': ['Cowboy Gunfighters Show', 'Live Music', 'Magic Show']}
RENAME = {'villa-park': [('Peforming Arts Center PAC', 'Performing Arts Center')],
          'westminster': [('Phước Lộc Thọ;Asian Garden Mall', 'Asian Garden Mall (Phước Lộc Thọ)')]}
TEXT = {'alhambra': [('The name comes from Alhambra.', 'The name comes from the Alhambra palace in Spain.')],
        'chino-hills': [('The name comes from Chino Hills.', '')], 'claremont': [('The name comes from Claremont.', '')],
        'ontario': [('The name comes from Ontario.', 'The name comes from Ontario, Canada.')],
        'pomona': [('The name comes from Pomona.', 'The name comes from Pomona, the Roman goddess of fruit.')],
        'industry': [('The name comes from secondary sector of the economy.', '')],
        'los-angeles': [('The name comes from Queen of Heaven.', 'The name is Spanish for “the angels.”')],
        'lennox': [('run by Lennox.', 'run by Lennox School District.')],
        'montclair': [('run by Ontario-Montclair.', 'run by Ontario-Montclair School District.')]}
def both(x): return {x, html.escape(x), html.escape(x, quote=False), x.replace("'", '&#39;'), x.replace("'", '&#x27;'), x.replace("'", '’')}
def drop_from_sentence(s, n):
    """Take one name out of 'Local draws include A, B and C.'"""
    def fix(m):
        parts = re.split(r', | and (?=[^,]*$)', m[2]); keep = [x for x in parts if x not in both(n)]
        if len(keep) == len(parts): return m[0]
        if not keep: return ''
        return m[1] + (keep[0] if len(keep) == 1 else ', '.join(keep[:-1]) + ' and ' + keep[-1]) + '.'
    return re.sub(r'(Local draws include |For a day out there is )([^<]*?)\.(?= [A-Z]|<)', fix, s)
pl = json.load(open('servicemap/places.json'))
for slug in sorted({*REMOVE, *RENAME, *TEXT}):
    f = P % slug; s = o = open(f).read()
    for a, b in TEXT.get(slug, []):
        if a not in s and (not b or b not in s) and b: print('MISS', slug, a)
        s = s.replace(' ' + a, ' ' + b if b else '').replace(a, b)
    for a, b in RENAME.get(slug, []):
        for x in both(a): s = s.replace(x, b)
        for g in pl.get(slug, {}).values():
            for x in g if isinstance(g, list) else []:
                if x.get('name') == a: x['name'] = b
    for n in REMOVE.get(slug, []):
        s = drop_from_sentence(s, n)
        for x in both(n):
            s = re.sub(r'<li data-spot="[^"]*"[^>]*>(?:<(?:b|span) role="button"[^>]*>)?' + re.escape(x) + r'(?:</(?:b|span)>)?(?:<(?:span|em|small)[^>]*>[^<]*</(?:span|em|small)>)?</li>', '', s)
        s = re.sub(r'<div class="hub-list"[^>]*><h3>(?:(?!</h3>).)*</h3><ul></ul></div>', '', s, flags=re.S)
        def data(m):
            return m[1] + json.dumps([r for r in json.loads(m[2]) if r[2] != n], ensure_ascii=False, separators=(',', ':')) + m[3]
        s = re.sub(r'(<script type="application/json" id="hubPlaces">)(.*?)(</script>)', data, s, flags=re.S)
        for k, g in pl.get(slug, {}).items():
            if isinstance(g, list): pl[slug][k] = [x for x in g if x.get('name') != n]
        left = [x for x in both(n) if x in s]
        if left: print('STILL THERE', slug, left[0], s.count(left[0]))
    s = re.sub(r'<p></p>', '', s)
    if s != o: open(f, 'w').write(s); print('fixed', slug)
json.dump(pl, open('servicemap/places.json', 'w'), separators=(',', ':'), ensure_ascii=False)
for f in glob.glob('public/neighborhoods/*.html'):
    s = open(f).read(); n = re.sub(r'\b([Aa]) unincorporated', r'\1n unincorporated', s)
    if n != s: open(f, 'w').write(n)
