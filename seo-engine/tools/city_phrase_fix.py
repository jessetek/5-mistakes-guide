#!/usr/bin/env python3
"""City guides, last pass 2026-12-15. 1) One-off sentences that ranked schools, named who lives there, or promised a drive time.
2) The "Residents" number on top now matches the 2024 Census estimate shown further down. Safe to run again (misses are fine on a second run)."""
import re, glob, html
A = " Schools are assigned by address, so check with the district."
R = [
('anaheim', ' Buyers shop schools as carefully as homes.', A),
('bellflower', 'slight premium for proximity to Lakewood schools and amenities.', 'slight premium for being close to Lakewood shopping and parks.'),
('buena-park', 'You get Orange County school quality and OC freeway access at LA County prices.', 'You get Orange County schools and freeway access, often for less than the cities around it.'),
('buena-park', ' with OC school district feeders is genuinely rare.', ' is rare in Orange County.'),
('buena-park', 'slight premium for proximity to La Mirada schools.', 'slight premium near the La Mirada line.'),
('culver-city', ' Tree canopy, larger lots, CCHS feeder.', ' Tree canopy and larger lots.'),
('cypress', 'Underrated OC Gem.', 'Planned Tracts Near Three Freeways.'),
('diamond-bar', 'East LA Premium.', 'Hillside Homes off the 57 and 60.'),
('diamond-bar', ' Inland Empire, OC, downtown LA all within 30 minutes.', ' That gives you a direct route to the Inland Empire, Orange County and downtown LA, with heavy traffic at rush hour.'),
('diamond-bar', 'Premium pricing for top elementary school feeders. Tight inventory.', 'Homes here usually cost more than in the south end, and few come up at a time.'),
('diamond-bar', 'North Diamond Bar / Walnut Valley feeders', 'North Diamond Bar'),
('downey', "Downey is one of LA's most underrated cities, strong schools, walkable neighborhoods, and homes that hold their value. As a Downey local, I help families buy and sell here every month.", "Downey sits near the 5, 605, 710 and 105 freeways, with its own school district, a walkable downtown, and the oldest McDonald's still open. As a Downey local, I help people buy and sell here."),
('downey', ' Downtown LA is 20 minutes. LAX is 30. The OC line is 15.', ' Downtown LA, LAX and Orange County are all a direct drive, and rush hour adds time.'),
('downey', 'From weekend hangouts to family activities, here', 'Here'), ('long-beach', 'From weekend hangouts to family activities, here', 'Here'),
('pico-rivera', 'From weekend hangouts to family activities, here', 'Here'), ('whittier', 'From weekend hangouts to family activities, here', 'Here'),
('el-monte', ' Downtown LA in 20 minutes.', ' Metrolink also runs to Union Station.'),
('el-monte', 'slight premium for school feeders.', 'usually at a slight premium.'),
('fullerton', 'Premium hillside homes, top OC schools, Sunny Hills HS feeder.', 'Premium hillside homes near Sunny Hills High.'),
('garden-grove', 'Mid-Priced OC Family Market', 'Mid-Priced OC Homes'),
('hacienda-heights', 'HLPUSD has several solid elementary feeders. Buyers shop specific catchment areas.', 'Hacienda La Puente Unified runs the public schools here.' + A),
('hacienda-heights', 'Quieter, slightly more affordable, school-feeder advantage to Whittier.', 'Quieter and slightly more affordable, close to the Whittier line.'),
('hermosa-beach', 'HBCSD K-8 + Mira Costa Feeder', 'Hermosa Beach City Schools'),
('huntington-beach', "Huntington Beach is OC's beach city for people who actually live their life at the beach, surfers, runners, families.", "Huntington Beach has about ten miles of coastline, a long pier, and surf most of the year."),
('huntington-beach', 'inland family SFRs', 'inland single-family homes'),
('huntington-beach', 'HBUHSD high schools are well-rated. Marina, Edison, and HB High all draw move-up family buyers.', 'Huntington Beach Union runs the high schools, including Marina, Edison and Huntington Beach High.' + A),
('huntington-beach', 'Edinger / Inland Family', 'Edinger / Inland'),
('irvine', 'Resort-style amenities, top elementary feeders, late-2000s/2010s product.', 'Resort-style amenities and homes from the late 2000s and 2010s.'),
('irvine', "custom estates, top-tier, Irvine's", "custom estates, Irvine's"),
('la-canada-flintridge', 'Established mid-century neighborhoods near top elementaries. Popular zone.', 'Established mid-century neighborhoods close to the elementary schools.'),
('la-habra', "it gets the best of both. OC school quality, LA-priced homes, walkable old-town energy, and the famous Children's Museum that draws families from across SoCal.", "you get a bit of both: Orange County schools, prices below most of the county, a walkable old town, and the Children's Museum at La Habra."),
('lake-forest', "South OC's Family Sweet Spot.", 'Newer Homes by the Foothills.'),
('lake-forest', 'Strong public schools, especially in the newer feeders. Lake Forest Elementary and El Toro High are well-regarded.', 'Saddleback Valley Unified runs the public schools here, including El Toro High.' + A),
('lakewood', 'Forever Family.', 'The Original Planned Suburb.'),
('lakewood', 'Tight-knit neighborhoods, strong schools, walkable streets, and a community identity most LA cities have lost.', 'Streets are walkable, parks are close, and the shopping center sits in the middle of it all.'),
('lakewood', 'Lakewood spans LBUSD and ABC Unified, two top SoCal districts. Buyers can target specific elementary feeders for value.', 'Four districts share Lakewood: Long Beach, ABC, Bellflower and Paramount Unified.' + A),
('lakewood', 'Lakewood is a multi-generation hold market, homes pass between families. Inventory is consistently tight, which keeps values strong.', 'Many owners here hold on to their homes for decades, so few come up for sale at any one time.'),
('lakewood', 'Smaller homes, walkable streets, strongest community identity.', 'Smaller homes on walkable streets.'),
('long-beach', "Long Beach is LA's most underrated coastal city, beach access, walkable neighborhoods, and homes that span every budget.", "Long Beach is a coastal city with beach access, walkable neighborhoods, and everything from downtown condos to waterfront homes."),
('manhattan-beach', 'Better elementary feeders, larger yards,', 'Larger yards,'),
('montebello', 'Montebello is 10 minutes from Downtown LA, 15 from East LA culture corridors, and well-positioned for both 60 and 5 freeway access.', 'Montebello is about 8 miles east of Downtown LA, with the 60 on the north side, the 5 on the south side, and its own Metrolink station.'),
('newport-beach', 'Corona del Mar High and Newport Harbor High are well-regarded. Buyers in CdM zones pay a real premium for the school feeders.', 'Newport-Mesa Unified runs the public schools, including Corona del Mar High and Newport Harbor High.' + A),
('newport-beach', 'Family-friendly inland Newport. Strong schools, more reasonable mid-luxury entry point.', 'Inland Newport, with a lower entry price than the streets by the water.'),
('orange', 'Chapman drives a steady educated population. Orange Unified has solid feeders, especially East Orange schools.', 'Chapman University keeps rental demand steady near Old Towne. Orange Unified runs the public schools.'),
('pico-rivera', 'Affordable Family Homes', 'Affordable Homes'),
('redondo-beach', 'South Bay Coastal Living, Real-Family Edition.', 'South Bay Coastal Living.'),
('redondo-beach', ' Aviation HS feeder. Solid value entry to RB.', ' Solid value entry to Redondo.'),
('santa-monica', ' Top elementary feeders.', ''), ('santa-monica', 'Mix of condos and small SFRs, good elementary feeders.', 'Mix of condos and small single-family homes.'),
('sherman-oaks', 'Dixie Canyon + Roscomare', 'Part of Los Angeles Unified'),
('sherman-oaks', "Top elementary feeders. Sherman Oaks public schools are among the strongest in LAUSD's huge district.", 'Los Angeles Unified runs the public schools here, and some are charters or magnets you apply to.' + A),
('sherman-oaks', ', 15 minutes to Beverly Hills/Bel Air.', ', and canyon roads over the hill to Beverly Hills and Bel Air.'),
('sherman-oaks', 'ridge views, top elementaries.', 'ridge views.'), ('sherman-oaks', 'Family-friendly tree streets,', 'Tree-lined streets,'),
('torrance', '20 minutes to Manhattan Beach, 15 to Redondo. You get', 'Redondo Beach is next door and Manhattan Beach is a short drive. You get'),
('torrance', 'near West HS feeder. Larger lots, top elementary feeders.', 'near West High, with larger lots.'),
('tustin', 'Curving streets, top elementary feeders, mature landscaping.', 'Curving streets and mature landscaping.'),
('yorba-linda', 'ranch-style properties, exceptional elementary feeder.', 'ranch-style properties.'),
]
miss = 0
for c, a, b in R:
    f = f'public/neighborhoods/{c}.html'; s = o = open(f).read(); hit = 0
    for e in (lambda x: x, lambda x: html.escape(x, quote=False), lambda x: x.replace("'", '&#39;'), lambda x: x.replace("'", '’'), lambda x: x.replace("'", '&#x27;')):
        if e(a) in s: s = s.replace(e(a), html.escape(b, quote=False)); hit = 1
    if s != o: open(f, 'w').write(s)
    if not hit and (not b or html.escape(b.strip(), quote=False) not in s): print('MISS', c, '|', a[:70]); miss += 1
n = 0
for f in glob.glob('public/neighborhoods/*.html'):
    s = open(f).read()
    e = re.search(r'<[^>]*>([\d,]+)</[^>]*>\s*<[^>]*>\s*People, \d+ estimate', s)
    m = re.search(r'(<div[^>]*>)([^<]*)(</div>\s*<div[^>]*>\s*(?:Residents|Population)\s*</div>)', s, re.I)
    if not (e and m): continue
    v = int(e[1].replace(',', '')); new = f'{v/1e6:.1f}M' if v >= 1e6 else f'{round(v/1000)}K' if v >= 1e4 else f'{v:,}'
    if m[2] != new: s = s[:m.start(2)] + new + s[m.end(2):]; open(f, 'w').write(s); n += 1
print('misses', miss, '| residents matched', n)
