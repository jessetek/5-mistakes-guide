"""City-only sections for the seller (PREP) and first-time buyer (HOMES) pages. Added 2026-12-20.
Why: Google left most /sell-over-asking-<city> and /first-time-buyer-<city> pages out of its index. Whole
paragraphs were the same on every city. These sections are built from each city's own county record, so no
two pages say the same thing.
Facts: LA County Assessor 2026 roll and LA County Auditor tax rates, as pulled into seo-engine/data/la-county-houses.json
(2026-12-15). OC cities: Zillow ZHVI and rent index, October 2026 (seo-engine/data/zillow-rent-condo.json).
Rules: describe the homes and the numbers, never who lives in a city or who it suits (fair housing). No dashes.
Each heading is different on purpose."""

# Seller pages: one section each, between "What trips up sellers" and the cost table.
PREP = {
 'downey': ('Before you list a Downey house', [
  ('It is probably older than you think.', 'The middle Downey house was built in 1951, and 86% were built before 1960, going by the county roll. Inspectors expect galvanized pipes, an older panel or a sewer line with roots. Get a sewer camera and a panel check first, and price the fix in before a buyer asks.'),
  ('A permitted ADU earns its own line.', 'The county shows 221 Downey houses with an ADU, a higher share than any city around it. If yours has its final sign-off, lead with it. If it does not, call it a bonus room and price it that way.'),
  ('Look at your gain before you pick a price.', 'Half the houses in Downey last had their tax value reset in 2007 or earlier. If you bought before then, your gain could be past the $250,000 a single owner can keep tax free, or $500,000 for a married couple. Ask a tax pro now, not in escrow.')]),
 'whittier': ('Three Whittier details that move the price', [
  ('Your lot is the asset.', 'The middle Whittier house sits on about 7,050 square feet, the biggest lots of any city I work. If yours is bigger than the street around it, say so in the first photo and the first line. Online estimates rarely catch it.'),
  ('The tax rate is not one number.', 'Only 57% of Whittier houses pay the main rate of about 1.16%. Some pay up to about 1.34%, depending on the tax area. Put your real yearly bill in the listing, so the buyer\'s lender does not guess high.'),
  ('Pools are common, so condition decides.', 'About 1 in 5 Whittier houses has a pool. Buyers will compare yours with the others they toured that weekend. A recent pool inspection and working equipment answer the question before it becomes a credit.')]),
 'pico-rivera': ('What to line up before you sell in Pico Rivera', [
  ('Small houses sell on layout.', 'The middle Pico Rivera house is about 1,270 square feet, one of the smallest on my list. Take out extra furniture and shoot every room wide. A buyer has to see where the beds and the table go.'),
  ('Long ownership changes the math.', '14% of Pico Rivera houses are still on their 1975 tax value, and 43% were last reset before 2000. If that is you, your gain may be past the $250,000 single or $500,000 married exclusion. If you are 55 or older, Prop 19 can let you carry some or all of your low tax value to your next home.'),
  ('A permitted ADU helps the buyer qualify.', 'The county shows 139 Pico Rivera houses with an ADU. Some loans let a buyer count part of the rent. Bring the permit and any lease to our first meeting.')]),
 'norwalk': ('Getting a Norwalk house ready', [
  ('Nine in ten were built before 1960.', '91% of Norwalk houses are from before 1960, the highest share on my list. Inspectors will look hard at the roof, the panel and the sewer line. Fix what is cheap now and get bids for the rest, so buyers see a number instead of a question.'),
  ('The square footage has to match the record.', 'The middle house is about 1,230 square feet, and many have a back room or garage that was converted later. If that space is not on the county record, show it as bonus space. The appraiser will only count what is recorded.'),
  ('A pool stands out here.', 'Only about 5% of Norwalk houses have a pool. One in good shape is something most nearby listings cannot match. If it needs work, get a pool inspection first so it does not turn into a credit.')]),
 'bellflower': ('What sets a Bellflower listing apart', [
  ('More condos than the cities around it.', 'The county counts 1,293 condos next to 8,675 houses, a bigger share than Downey or Lakewood. If you are selling a condo, your competition is the other units in your complex. Know the HOA dues, the reserves and any special assessment before you set a price.'),
  ('Newer homes are their own market.', 'About 4% of Bellflower houses were built in 2000 or later, more than most cities nearby. A newer small-lot home should be priced from other newer homes, not from a 1950s house down the street.'),
  ('The tax bill is a selling point.', 'Most Bellflower houses pay about 1.12% a year, lower than Lakewood or Norwalk. On the same price that means a smaller monthly payment for your buyer. Put the real yearly amount in the listing.')]),
 'lakewood': ('Selling in a city of look-alike houses', [
  ('Your buyers already know the floor plan.', 'Lakewood has 22,339 houses and only 490 condos, and most were built around 1952 from a short list of plans. Buyers compare your roof, kitchen and windows with the same model a few streets over. Updates show clearly here, and so does the lack of them.'),
  ('Small lots make the yard count.', 'The middle lot is about 5,250 square feet, the smallest on my list. A clean yard, a patio and good back photos do more than one more interior shot.'),
  ('Check which tax rate you pay.', 'Only 55% of Lakewood houses pay the main rate of about 1.26%. Pull your own bill so buyers and their lenders work from your real number.')]),
 'la-mirada': ('Before a La Mirada house goes on the market', [
  ('ADUs are rare here.', 'The county shows only 29 La Mirada houses with an ADU, against 221 in Downey. If yours has one with permits, it is close to one of a kind. Lead with it and put the permit in the listing.'),
  ('Pools and bigger lots go together.', 'About 17% of La Mirada houses have a pool, and the middle lot is about 6,650 square feet. If yours has both, the yard belongs in the second photo, not the tenth.'),
  ('Long-time owners, check the tax side.', 'Half the houses here last had their tax value reset in 2004 or earlier. If your gain is past $250,000 single or $500,000 married, part of it may be taxed. Ask a CPA before you list.')]),
 'cerritos': ('What makes a Cerritos sale different', [
  ('Newer and bigger than its neighbors.', 'The middle Cerritos house is from 1971, with four bedrooms and about 1,850 square feet. No city around it comes close. That is why your comps have to come from inside Cerritos, not Norwalk or Artesia.'),
  ('Few homes come up at once.', 'Only 13% of Cerritos houses changed hands since 2020, the lowest share on my list. With few listings out at any time, a well-prepared house gets seen fast. The first two weekends matter most.'),
  ('Do not build an ADU just to sell.', 'The county shows 6 Cerritos houses with an ADU. Buyers here are paying for the house, the lot and the location. Spend on paint, floors and lighting instead.')]),
 'montebello': ('Montebello numbers sellers should know', [
  ('The highest tax rate in this group.', 'Every Montebello house pays about 1.33% a year, the highest rate in the cities I work. That is a real monthly cost for your buyer. Show the yearly amount in the listing so their lender does not guess.'),
  ('Many owners have held for decades.', 'About 14% of Montebello houses are still on their 1975 tax value, and 44% were last reset before 2000. If you are 55 or older, Prop 19 may let you carry some or all of that low value to your next home in California.'),
  ('Not every house is from the 1950s.', '62% of Montebello houses were built before 1960, fewer than Pico Rivera (88%) or Norwalk (91%). A newer house should be priced from newer houses, not from the city median.')]),
 'long-beach': ('Selling in a city this size', [
  ('The oldest houses on my list.', 'The middle Long Beach house was built in 1948, and 87% before 1960. Expect questions about the foundation, the wiring and the sewer line. Have the reports ready before the first showing.'),
  ('ADUs are common, and buyers know their value.', 'The county shows 617 Long Beach houses with an ADU, more than any other city I work. Have the permit, the final sign-off and any lease ready, because buyers here will ask.'),
  ('About 1 in 7 is a condo.', 'The county counts 9,749 condos next to 60,490 houses. If yours is a condo, the building\'s reserves, insurance and rental rules matter as much as your unit.')]),
}

# First-time buyer pages: one section each, after "Where to start looking".
HOMES = {
 'downey': ('What a Downey house usually is', [
  ('Postwar, three bedrooms, about 1,550 square feet.', 'That is the middle Downey house on the county roll, built in 1951 on a 6,550 square foot lot. Plan for a roof, a panel or a sewer line in your first few years.'),
  ('Condos are scarce.', 'There are 1,284 condos next to 18,547 houses. When a good one comes up it does not sit, so have your approval letter before you tour.'),
  ('Look for a permitted ADU.', 'The county shows 221 Downey houses with an ADU. Some loans let you count part of the rent, which can stretch a first budget.')]),
 'whittier': ('The Whittier housing stock, in numbers', [
  ('Big lots for the price.', 'The middle Whittier house sits on about 7,050 square feet, the biggest lots of any city I work. That room is where a future ADU or a bigger kitchen comes from.'),
  ('Mostly houses.', 'There are 17,520 houses and 930 condos on the county roll. If a condo is your way in, you will have few to choose from, so look at the cities next door too.'),
  ('Ask for the actual tax bill.', 'Only 57% of Whittier houses pay the main rate of about 1.16%. Some pay up to about 1.34%. On an $800,000 home that gap is about $1,400 a year.')]),
 'pico-rivera': ('What you will find in Pico Rivera', [
  ('Small houses, smaller prices.', 'The middle house has about 1,270 square feet and three bedrooms, built in 1950. Small rooms are normal here, so measure for your furniture before you fall for a listing.'),
  ('Very few condos.', 'The county counts 488 condos in all of Pico Rivera, against 12,447 houses. Most first purchases here are a small house.'),
  ('Plan for the tax bill.', 'Most Pico Rivera houses pay about 1.23% a year, higher than Downey or Whittier. On a $700,000 purchase that is about $8,600 a year, or about $720 a month.')]),
 'long-beach': ('Long Beach homes by type', [
  ('The oldest houses around.', 'The middle Long Beach house was built in 1948 and has about 1,410 square feet. Character is easy to find. So are old pipes and wiring, so budget for a full inspection and a sewer camera.'),
  ('More condos than anywhere near here.', 'The county counts 9,749 condos in Long Beach. That gives you real choice, and more HOA papers to read. Look at the reserves and rental rules before you write an offer.'),
  ('The most ADUs to choose from.', '617 Long Beach houses have an ADU on the county record. If you want rent to help with the payment, no city around here has more of them.')]),
 'cerritos': ('What the Cerritos price buys', [
  ('A newer, bigger house.', 'The middle Cerritos house is from 1971, with four bedrooms and about 1,850 square feet. That is roughly 300 to 600 square feet more than the cities around it.'),
  ('Few homes come up.', 'Only 13% of Cerritos houses changed hands since 2020, the lowest share on my list. Set up alerts and be ready to move when the right one lists.'),
  ('A condo is the realistic first step.', 'There are 1,347 condos on the roll. With houses near $1 million, a condo is how most first budgets get into Cerritos.')]),
 'norwalk': ('Norwalk houses, in plain numbers', [
  ('Postwar and compact.', 'The middle Norwalk house has about 1,230 square feet and was built in 1951. 91% were built before 1960, so assume some systems are original until an inspector says otherwise.'),
  ('Simple yards.', 'About 5,350 square feet is the typical lot, and only 5% of houses have a pool. That keeps upkeep and insurance simple.'),
  ('Bring the permit question to every tour.', 'Converted garages and back rooms are common in older Norwalk homes. Ask whether the space is on the county record, because the appraiser only counts what is.')]),
 'la-mirada': ('What La Mirada homes look like', [
  ('A bit newer, a bit bigger.', 'The middle house is from 1957 with about 1,510 square feet, on a 6,650 square foot lot. That is newer and larger than Norwalk or Pico Rivera, and the price reflects it.'),
  ('Pools are common.', 'About 17% of La Mirada houses have a pool. Ask for a pool inspection and count the upkeep in your monthly budget.'),
  ('Few ADUs.', 'Only 29 houses have an ADU on the county record. If you want rent from a back unit, look at Downey or Long Beach too.')]),
 'bellflower': ("Bellflower's mix of homes", [
  ('More condos than its neighbors.', 'Bellflower has 1,293 condos next to 8,675 houses, about 1 in 8 properties. That gives you more choice below the house price than Lakewood or Downey.'),
  ('Some newer homes.', 'About 4% of houses were built in 2000 or later, more than most cities around it. A newer small-lot home can mean fewer repairs in your first years.'),
  ('A lower tax rate.', 'Most Bellflower homes pay about 1.12% a year. On a $600,000 purchase that is about $6,700 a year, a little less than the same price in Norwalk or Lakewood.')]),
 'lakewood': ("Buying in Lakewood's tracts", [
  ('Same plans, different condition.', 'Most of Lakewood\'s 22,339 houses were built around 1952 from a short list of floor plans, about 1,330 square feet. Comparing two is easy. Pay for the newer roof, panel and windows, not the nicer paint.'),
  ('Hardly any condos.', 'Only 490 condos are on the roll. Your first home here is almost always a house, so get approved at a house price before you start.'),
  ('Ask which tax rate it pays.', 'Only 55% of Lakewood houses pay the main rate of about 1.26%. Ask for the actual bill on any house you like.')]),
 'montebello': ('Montebello homes, by the record', [
  ('The highest tax rate around.', 'Every Montebello house pays about 1.33% a year. On a $700,000 purchase that is about $9,300 a year, or $776 a month. Put it in your budget before you compare cities.'),
  ('Many homes have not sold in decades.', '44% of houses here last had their tax value reset before 2000. A house held that long often needs updating, which can be a way to buy below the top price.'),
  ('More condos than you would guess.', 'The county counts 1,062 condos next to 8,641 houses, about 1 in 9. A condo is a real option here.')]),
 'anaheim': ('What Anaheim homes cost by type', [
  ('Houses climbed faster than condos.', 'A typical Anaheim house is about $978,000, up from about $775,000 five years ago. Condos went from about $539,000 to about $646,000. The gap between them is now about $330,000.'),
  ('Rent is the comparison.', 'Typical rent here is about $2,700 a month. Put it next to the monthly cost of a condo in the table above before you decide.')]),
 'garden-grove': ('Garden Grove by home type', [
  ('A wide gap between condos and houses.', 'A typical house is about $1,026,000 and a typical condo about $575,000. That $450,000 gap is why the city loan goes furthest on a condo.'),
  ('Ten years of growth.', 'The typical house went from about $498,000 ten years ago to about $1,026,000 now. Condos went from about $311,000 to about $575,000.')]),
 'santa-ana': ("Santa Ana's price ladder", [
  ('The lowest condo prices in this group.', 'A typical Santa Ana condo is about $475,000, less than Anaheim at about $646,000 or Garden Grove at about $575,000. With the city loan, it is one of the lowest cost ways into Orange County.'),
  ('Houses sit near $920,000.', 'A typical house is about $921,000, up from about $723,000 five years ago. Typical rent is about $2,790 a month.')]),
}
