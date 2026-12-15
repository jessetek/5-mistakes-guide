#!/usr/bin/env python3
"""City guides: describe the place and the homes, never who lives there, who it suits, or crime (fair housing, 2026-12-15).
Safe to run again. LEDE = first paragraph, CARD = (old heading, new heading, new text), H1 = the blue second line."""
import re, html, glob, sys
P = 'public/neighborhoods/%s.html'
LEDE = {
'anaheim': None,
'burbank': "Burbank is home to Disney and Warner Bros. studios. You'll find mid-century bungalows near walkable Magnolia Park, hillside homes with views, and an airport minutes away.",
'calabasas': "Calabasas is a hilltop city on the west side of the San Fernando Valley. Most of the market is single-family homes, with several gated communities like The Oaks, and prices change a lot from one tract to the next.",
'cerritos': "Cerritos is a planned city with wide streets, mostly 1970s single-family homes, and the ABC Unified School District. It sits between the 91, 605 and 5 freeways, so it's easy to get to both LA and Orange County.",
'culver-city': "Culver City has a walkable downtown, an E Line train station, and its own school district. Sony, Amazon and Apple have offices here. Homes run from Fox Hills condos to single-family streets near the parks.",
'cypress': "Cypress is a small north Orange County city with 1960s planned tracts, quiet residential streets, and quick access to the 405, 22 and 91 freeways.",
'el-monte': None,
'garden-grove': "Garden Grove sits in central Orange County, close to Disneyland, and includes part of Little Saigon. Most homes are mid-century single-family houses, with townhomes near the main corridors.",
'glendale': "Glendale sits between LA and Pasadena with the Verdugo Mountains to the north. You get hillside homes, older neighborhoods near Brand Park, and condos by the Americana at Brand.",
'hacienda-heights': "Hacienda Heights is the hillside neighbor to Whittier and Rowland Heights. It's mostly single-family homes, with hiking trails in the Puente Hills and the 60 freeway close by.",
'hermosa-beach': "Hermosa Beach packs a lot into 1.4 square miles. You can walk from the Strand to the pier, shops and restaurants, and homes range from condos to new builds near the sand.",
'irvine': "Irvine is a planned city made of villages, each with its own parks, pools and HOA. Homes range from condos near the Spectrum to custom houses in Turtle Rock, so the village you pick matters as much as the house.",
'la-mirada': "La Mirada is a quiet LA County city on the Orange County line, with curving residential streets, big parks and a golf course. Most homes are 1950s and 60s ranches.",
'la-puente': "La Puente is one of the more affordable places to buy a single-family home in LA County. It has older neighborhoods, a walkable center, and easy access to the 60 and 605 freeways.",
'mission-viejo': "Mission Viejo was planned from the start, beginning in the 1960s, with a lake, parks, trails and schools built in. Homes range from original tracts near the lake to larger hillside houses.",
'norwalk': "Norwalk is one of the more affordable ways into LA County. It has mostly single-family homes, the Metro C Line, a Metrolink station, and the 5, 605 and 105 freeways.",
'pico-rivera': "Pico Rivera is one of the more affordable cities in southeast LA County. Most homes are single-family houses with yards, close to the 605 freeway and the San Gabriel River trail.",
'rowland-heights': "Rowland Heights sits on the 60 freeway at the east edge of LA County. It has hillside homes, townhomes near Colima Road, and one of the best known restaurant rows in the San Gabriel Valley.",
'santa-ana': "Santa Ana has historic homes in Floral Park, lofts downtown, and mid-priced houses across the city. The median price is below most of Orange County, so your money goes further here.",
'torrance': "Torrance gives you South Bay living without the beachfront price. You'll find a walkable Old Torrance, its own school district, and mostly mid-century single-family homes.",
'west-covina': "West Covina is the center of the east San Gabriel Valley. South Hills has larger hillside homes, North Vincent has lower prices, and the 10 freeway runs through the middle.",
'yorba-linda': "Yorba Linda calls itself the “Land of Gracious Living.” It has larger lots, miles of horse trails, and some of the higher home prices in north Orange County.",
'downey': None}
H1 = {'santa-ana': ("OC's Most Diverse Real Estate Story.", 'Historic Homes and Downtown Lofts.'), 'west-covina': ('Diverse East SGV.', 'The Heart of the East SGV.'),
      'mission-viejo': ('Family-First Master-Planned Living.', 'Master-Planned Around a Lake.'), 'culver-city': ("Westside's Walkable Family City.", 'Walkable and on the E Line.'), 'rowland-heights': ('Cultural East LA.', 'Hillside Homes off the 60.')}
CARD = [
('burbank','Burbank USD Top-Tier','Burbank Unified Schools','Burbank has its own school district. Which school a home is assigned to depends on the address, so check it before you write an offer.'),
('calabasas','Studio + Tech Buyers','Higher Price Range','Many sales here are above $2 million, so expect larger down payments, jumbo loans and more private showings.'),
('calabasas','Hidden Hills (technically not Calabasas but adjacent)',None,'A separate gated city next door, with horse property and large lots. $5M-$30M typical.'),
('cerritos','Among the Safest in LA County','Easy Freeway Access','The 91, 605 and 5 freeways are all close, so you can get to LA, Long Beach and Orange County without crossing the basin.'),
('cerritos','World-Class Food Scene','Lots of Places to Eat','You can eat somewhere different every week here, from Korean barbecue to regional Indian.'),
('cerritos','Cerritos Park East',None,'Tree-lined streets close to Cerritos Park East and the senior center.'),
('culver-city','CCUSD Schools: Strong Westside Public','Its Own School District','Culver City Unified covers kindergarten through high school. Confirm the assigned school by address.'),
('cypress','Low Crime, Walkable Neighborhoods','Planned 1960s Streets','Most of Cypress was planned in the 1960s, so streets are quiet and lots are generous.'),
('cypress','Cypress Village',None,'1960s planned tracts near the center of town. Well priced homes often get more than one offer.'),
('el-monte','Strong Working-Class Community','Homes People Hold Onto','Many homes here have had the same owner for years, so condition varies. Budget for a careful inspection.'),
('garden-grove','Little Saigon Culinary Capital','Little Saigon','The Bolsa Avenue area is a regional food destination, known for Vietnamese restaurants, bakeries and markets.'),
('glendale','Strong Armenian-American Community','Shops and Restaurants','Brand Boulevard and Kenneth Village have local bakeries, cafes and shops within a short walk of many homes.'),
('hermosa-beach','Pier Plaza Nightlife','Pier Plaza','Restaurants and bars a short walk from the sand. Streets close to the pier are livelier at night, so visit on a weekend before you buy.'),
('hermosa-beach','Hill Section',None,'Inland blocks east of Hermosa Ave. Bigger lots and ocean glimpses.'),
('irvine','Safety + Stability','HOA Rules and Fees','Most villages have an HOA, and many newer ones have Mello-Roos taxes too. Add both to your monthly payment before you compare homes.'),
('irvine','Quail Hill',None,'Hilltop village near the I-405. Newer construction, closer to Irvine Spectrum.'),
('la-habra','Family-First City','Parks and Events','Parks, recreation programs and community events all year.'),
('la-puente','Strong Family Community','Established Neighborhoods','Most blocks are older single-family homes, and many have had the same owner for years.'),
('manhattan-beach','Tech + Aerospace Money','Near South Bay Employers','SpaceX, Northrop Grumman and the El Segundo offices are a short drive away.'),
('norwalk','South Norwalk / La Mirada border',None,'Quieter streets near the La Mirada line, usually at a slight premium.'),
('pasadena','Madison Heights / South Pas border',None,'Quieter residential streets with larger older homes, close to South Lake Avenue.'),
('pico-rivera','Family-First Vibe','Parks and Trails','Smith Park, the Rio Hondo trail and the San Gabriel River trail are all in town.'),
('pico-rivera','Cultura Rica','Local Food and Markets','The swap meet, the taquerias and the bakeries are a big part of a weekend here.'),
('santa-ana','Real Cultural Hub','A Real Downtown','Restaurants, galleries and the Artists Village are all within a few walkable blocks.'),
('santa-ana','Downtown Santa Ana / The Lofts',None,'Loft conversions in historic buildings, close to restaurants and the train station.'),
('torrance','Best Asian Food in LA','Great Places to Eat','Torrance is known for its Japanese restaurants and markets, with plenty more along Hawthorne and Western.'),
('costa-mesa','Best Food Scene in OC',None,'OC Mix, The Camp and 17th Street give you a long list of independent restaurants.'),
('cypress','Solid Long-Term Appreciation','Short Supply','Cypress is small, so only a handful of homes are for sale at a time. Have your pre-approval ready before you tour.'),
('rowland-heights','Steady Long-Term Appreciation','Homes and Townhomes','You can choose between hillside houses, flat single-family streets and newer townhomes near the 60.'),
('irvine','#1 Schools in California','Irvine Unified Schools','Most of Irvine is in Irvine Unified, and some areas are in Tustin Unified. Check the assigned school by address before you pick a village.'),
('long-beach','Distinct Neighborhoods',None,'Each Long Beach neighborhood has its own feel. Bixby Knolls has larger lots, Belmont Shore is walkable to the beach, and Downtown is mostly condos.')]
PHR = [(r"(?<![Ss]ingle-)(?<![Mm]ulti-)(?<![Ss]ingle )(?<![Mm]ulti )\b[Ff]amily (neighborhoods?|homes?|streets|entry|enclave|market)\b", r'\1'), (r'\bFamily-favorite\b', 'Popular'), (r'\bfamily-favorite\b', 'popular'),
       (r', family-oriented, ', ', '), (r', family-oriented\.', '.'), (r'Established 90s-2000s family community', 'Established 1990s and 2000s homes'), (r'strong schools, family neighborhoods, and', 'a walkable old town and'),
       (r', and one of its most diverse markets\.', ', with everything from condos to hillside homes.'), (r'OC\'s biggest city, and one of its most diverse markets', 'OC\'s biggest city, with everything from condos to hillside homes'),
       (r'bring a steady mix of professors, students, and young professionals to the city', 'are both close by'), (r'the most family-attainable of', 'the most affordable of'), (r', mid-luxury entry, family-first\.', '.')]
# Rankings with no source (schools, safety, "biggest in the US"), taken out 2026-12-15. Name the district, send people to the state's own scores.
ASK = "Schools are assigned by address, so check with the district before you buy. The state posts each school's results on the California School Dashboard."
LEDE.update({
'beverly-hills': "Beverly Hills has its own school district, world-known shopping on Rodeo Drive, and a wide range of homes, from condos south of Wilshire to estates in the Flats and the hills. Some homes here sell privately, so it helps to ask about more than what's on the MLS.",
'brea': "Brea is a small north Orange County city with a walkable downtown, its own school district, and hillside neighborhoods next to the open land around Carbon Canyon.",
'costa-mesa': "Costa Mesa covers about 16 square miles next to Newport Beach. You get South Coast Plaza, a strong local food scene, walkable Eastside cottages, and the SoCo design district, usually for less than Newport prices.",
'diamond-bar': "Diamond Bar is a hillside city on the east edge of LA County, where the 57 and 60 freeways meet. Most homes are single-family houses in planned tracts, with a gated estate community, The Country, at the top of the market.",
'la-canada-flintridge': "La Cañada Flintridge, usually just 'La Cañada', is a small foothill city next to the Angeles National Forest. Expect large lots, mature trees, quiet residential streets, and very few homes for sale at any one time.",
'lake-forest': "Lake Forest sits in south Orange County near the foothills. Foothill Ranch, Portola Hills and Baker Ranch have the newer homes and trail access. The older tracts sit closer to the lakes the city is named for.",
'manhattan-beach': "Manhattan Beach has the pier, two miles of sand, a walkable downtown, and its own school district. It's one of the most expensive beach cities in LA County, and prices change block by block as you get closer to the water.",
'orange': "Orange has one of the most distinctive walkable downtowns in OC. Old Towne's historic plaza is a National Register district with century-old homes and antique shops. Chapman University is next door, and the 5, 22, 55 and 57 freeways are all close.",
'sherman-oaks': "Sherman Oaks is a San Fernando Valley neighborhood in the City of LA, right where the 101 and 405 meet. Ventura Boulevard has the shops and restaurants. Homes south of the boulevard usually cost more than homes north of it.",
'tustin': "Tustin sits in central Orange County next to Irvine. It has planned neighborhoods like Tustin Ranch, newer homes at Tustin Legacy on the old air base, and a walkable historic Old Town.",
})
H1.update({'irvine': ("OC's Top-Ranked Master-Planned City.", "OC's Big Master-Planned City."), 'la-canada-flintridge': ("California's Top-Ranked Public Schools.", 'Foothill Homes on Big Lots.'), 'yorba-linda': ('Hillside Family Living, Top-Tier OC.', 'Hillside Homes and Horse Trails.')})
CARD += [
('downey', 'Strong School District', 'Downey Unified', "Downey Unified runs the public schools here, including Downey High and Warren High. " + ASK),
('beverly-hills', 'Beverly Hills USD', None, "The city has its own district, Beverly Hills Unified, with one high school. " + ASK),
('beverly-hills', 'Off-Market Liquidity', 'Private Sales', "Some high-end homes sell without ever going on the MLS. Ask me what's being shown quietly before you decide nothing fits."),
('brea', 'Brea Olinda Unified: Top OC District', 'Brea Olinda Unified', "Brea has its own district, with one main high school, Brea Olinda High. " + ASK),
('calabasas', 'LVUSD Top Schools', 'Las Virgenes Unified', "Las Virgenes Unified runs the public schools here, including Calabasas High. " + ASK),
('cerritos', 'Top-Tier ABC School District', 'ABC Unified School District', "ABC Unified runs the public schools here, including Cerritos High and Whitney High, where students apply to get in. " + ASK),
('costa-mesa', 'South Coast Plaza Adjacency', 'South Coast Plaza', "South Coast Plaza is inside the city, with Segerstrom Center for the Arts across the street."),
('cypress', 'Top OC Schools', 'Cypress High and Oxford Academy', "Both are in the Anaheim Union High School District. Students apply to get into Oxford, so living in Cypress doesn't secure a seat. " + ASK),
('diamond-bar', 'Walnut Valley Unified: Top-Tier District', 'Two School Districts', "Walnut Valley Unified covers part of the city and Pomona Unified covers the rest, so two nearby homes can have different schools. " + ASK),
('diamond-bar', 'Among the Safest in LA County', 'Planned From the Start', "Diamond Bar was laid out as a planned community starting in the 1960s, with homes on the hills and shops along the main roads."),
('fullerton', 'Strong Schools + Cal State Fullerton', 'Schools and Cal State Fullerton', "Fullerton Joint Union runs the high schools. Cal State Fullerton keeps rental demand steady near campus."),
('irvine', 'Job Magnet', None, "Irvine Spectrum, the Irvine Business Complex, the Sand Canyon medical and biotech offices, and UC Irvine are all in the city, so many buyers are trying to cut a commute."),
('la-canada-flintridge', '#1 School District in California', 'La Cañada Unified', "La Cañada Unified runs the public schools here, with one high school, La Cañada High. " + ASK),
('la-habra', 'OC School District Quality', 'School Districts', "Fullerton Joint Union runs the high schools. Younger grades depend on the address, with La Habra City and Lowell Joint among the districts. " + ASK),
('lakewood', "America's Original Master-Planned Suburb", 'A Planned Postwar City', "About 17,500 homes went up here in roughly three years, starting in 1950. The street grids, parks and shopping centers from that plan are still in use."),
('manhattan-beach', 'MBUSD Schools: Top in LA County', 'Manhattan Beach Unified', "The city has its own district, with one high school, Mira Costa. " + ASK),
('manhattan-beach', 'Volleyball + Surf Capital', 'Volleyball and Surf', "The Manhattan Beach Open has been played next to the pier since 1960, and there are courts and surf breaks up and down the sand."),
('pasadena', 'Pasadena Unified + Private School Density', 'Public and Private Schools', "Pasadena Unified runs the public schools. The city also has many private ones, like Polytechnic, Mayfield and Westridge."),
('pasadena', 'Architectural Crown Jewel of LA', 'Historic Architecture', "Craftsman homes fill whole blocks, like Bungalow Heaven. Spanish Revival, Tudor, mid-century and contemporary homes are here too."),
('rowland-heights', 'Rowland Unified School District', None, "Rowland Unified runs most of the public schools here. " + ASK),
('santa-ana', 'Best Value in OC', 'Lower Prices Than Its Neighbors', "The median sale price was about $829K in the three months ending October 2026 (Redfin). That's below Tustin, Orange, Garden Grove and Anaheim."),
('torrance', 'Top-Tier Schools (TUSD)', 'Torrance Unified', "The city has its own district, with four main high schools: Torrance, West, North and South. " + ASK),
('tustin', 'Tustin Unified School District', None, "Tustin Unified runs the public schools here, including Tustin High, Foothill High and Beckman High. " + ASK),
('yorba-linda', 'Placentia-Yorba Linda USD', None, "Placentia-Yorba Linda Unified runs the public schools, including Yorba Linda High and Esperanza High. " + ASK),
('newport-beach', 'Liquidity at the Top', 'A Deep High-End Market', "Homes over $5M sell here all year, many of them second homes. Some change hands without going on the MLS, so ask what's being shown quietly."),
]
PHR += [(r', top[- ](?:tier |rated )?schools\b', ''), (r'\btop schools, ', '')]
T = lambda x: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', x))).strip()
miss = 0
for slug in sorted(set(LEDE) | set(H1) | {c[0] for c in CARD}):
    s = o = open(P % slug).read()
    if LEDE.get(slug):
        i = s.index('<h1'); m = re.compile(r'(<p\b[^>]*>)(.*?)(</p>)', re.S).search(s, i)
        s = s[:m.start(2)] + html.escape(LEDE[slug], quote=False) + s[m.end(2):]
    if slug in H1:
        a, b = H1[slug]
        if a in s or html.escape(a) in s or a.replace("'", '’') in s: s = s.replace(a, b).replace(html.escape(a), b).replace(a.replace("'", '’'), b)
        elif b not in s: print('MISS h1', slug); miss += 1
    for c, h, nh, x in [c for c in CARD if c[0] == slug]:
        hit = 0
        for m in re.finditer(r'<h3([^>]*)>([^<]*)</h3>(\s*)<p([^>]*)>(.*?)</p>', s, re.S):
            if T(m[2]) in (h, nh):
                s = s[:m.start()] + f'<h3{m[1]}>{html.escape(nh or T(m[2]), quote=False)}</h3>{m[3]}<p{m[4]}>{html.escape(x, quote=False)}</p>' + s[m.end():]; hit = 1; break
        if not hit: print('MISS card', slug, h); miss += 1
    if slug == 'el-monte': s = re.sub(r'a central San Gabriel Valley location, and a strong working-class Latino community\.', 'a central San Gabriel Valley location, and the 10 and 605 freeways close by.', s)
    if s != o: open(P % slug, 'w').write(s)
for f in glob.glob('public/neighborhoods/*.html'):
    s = o = open(f).read()
    for a, b in PHR: s = re.sub(a, b, s)
    s = re.sub(r'(>)(neighborhoods?|homes?|streets|enclave)\b(?=[^<]*[a-z])', lambda m: m[1] + m[2].capitalize(), s) if s != o else s
    if s != o: open(f, 'w').write(s)
print('misses', miss)
