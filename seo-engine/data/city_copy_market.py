"""City-only market sections for the 23 city pages (sell-over-asking-*, first-time-buyer-*). Added 2026-12-23.
Every number is a token, filled by build_city_pages.py from zillow-city-pages.json and redfin-city-stats.json, so a monthly
refresh cannot leave an old price behind. Tokens (add @city for another city, like {condo@norwalk}):
  {house} {condo} {all} {bed2}..{bed5} {low} {high} {rent}   value now, .y1 .y5 .y10 for 1, 5 or 10 years back
  {house^y1=up}   change as words ("up 2%"). The build STOPS if the direction is not the one after "=", because the sentence would be wrong
  {house-condo}   gap between two values      {zip.90240}  ZIP value      {med} {days} {sold}  Redfin median, days, homes sold last month
  {dp:condo} 3.5% down   {pay:condo} loan payment   {mo:condo} payment plus property tax   {half:condo} what half a point of rate changes
  {less:50000}  monthly payment on that much loan   {period} {mon}  Redfin's three months and its last month   {month}  Zillow month
Section = (heading, table, paragraphs). Tables: 'trend', 'beds', 'zips', ['near', city, city...], or None.
Rules: describe homes and numbers, never who lives in or suits a city. No dashes. A different angle for each city."""

SELL_MORE = {
'downey': [
 ('Downey prices, ten years to now', 'trend', [
  'A typical Downey house has gone from about {house.y10} to about {house} in ten years. More of that climb came in the first five years than in the last five. Over the last year it was {house^y1=up}, so waiting for one more big jump is a bet the recent numbers do not support.',
  'Condos went the other way, {condo^y1=down} in the same year. If you own a unit, price it from sales in your building this fall, and not from what a neighbor got in 2025.']),
 ('How far apart the three ZIP codes are', 'zips', [
  'The gap between 90240 and 90242 is about {zip.90240-zip.90242}. Pull one comp from the wrong side of town and your list price can be off by that much. The first two ZIP codes sit closer together than most owners expect, so lot size and condition decide more there than the ZIP does.'])],
'whittier': [
 ('Six ZIP codes, six price levels', 'zips', [
  'There is about {zip.90603-zip.90606} between the top and the bottom of that list. Several of these ZIP codes also reach past the city line, so a home with a Whittier address may not be in the City of Whittier at all. Buyers and appraisers check, and so do I before I pull comps.']),
 ('A slow year after a strong five', 'trend', [
  'Whittier houses are {house^y5=up} over five years and only {house^y1=up} over the last one. In a year like that the market will not rescue a high list price. The price has to be right when it goes live.'])],
'pico-rivera': [
 ('Pico Rivera values by size', 'beds', [
  'One more bedroom is worth less here than people expect. Going from two to three adds about {bed3-bed2}, and going from three to four adds about {bed4-bed3}. Building a bedroom just to sell rarely pays you back at those numbers. Making the bedrooms you have look good usually does.',
  'Five bedroom homes are the exception, at about {bed5}. There are few of them, so expect fewer comps and a longer talk about price.']),
 ('Why homes sit longer here right now', 'trend', [
  'The median Pico Rivera home took {days} days to sell in the {period}, the longest of the ten cities on my list. Norwalk took {days@norwalk}. Prices did not fall to match, since houses are {house^y1=up} on the year. That mix tells me sellers are asking a little too much on day one and meeting the buyer later.',
  'My fix is simple. Price from the last 90 days, plan for about two months, and agree with me before you list on the date we will look at the price again.'])],
'long-beach': [
 ('Long Beach by ZIP code', 'zips', [
  'No city I work has a wider spread. A typical home in 90803 is worth about {zip.90803}, and one in 90802 about {zip.90802}. Part of that is location and part is the kind of home, because 90802 has so many condos. A citywide average tells you almost nothing about your own street.',
  'Direction differs too. Values in 90815 and 90808 rose over the last year while 90802 slipped. Ask me for your ZIP and your home type, not for "Long Beach".']),
 ('Houses up, condos down', 'trend', [
  'A typical Long Beach house is {house^y1=up} from a year ago. A typical condo is {condo^y1=down}. If you are selling a condo, buyers have the upper hand this winter, so clean HOA papers and a realistic first price do more than new counters.'])],
'cerritos': [
 ('Cerritos prices, then and now', 'trend', [
  'Houses here are {house^y5=up} in five years, more than any other city on my farm list. Condos did not keep pace and are {condo^y1=down} over the last year. The distance between the two is now about {house-condo}.',
  'That gap matters if you are selling a condo to buy a house in the same city. The step up has been getting taller each year, so work out both sides before you list the first one.']),
 ('What each bedroom adds', 'beds', [
  'Three to four bedrooms is worth about {bed4-bed3} in Cerritos, one of the biggest steps near here. A true four bedroom should never be priced from three bedroom sales plus a guess. If yours began as a three with a den, check the county record first, because the appraiser will.',
  '{sold} homes sold here in {mon}. That is enough to find real matches, so nobody should be guessing at your price.'])],
'norwalk': [
 ('Norwalk values by size', 'beds', [
  'The steps are small. A three bedroom is worth about {bed3-bed2} more than a two, and a four adds about {bed4-bed3} on top. Buyers here are often choosing between a small home that is finished and a bigger one that needs work. Know which one you are selling and price it against both.']),
 ('Ten years of Norwalk prices', 'trend', [
  'A typical house was worth about {house.y10} ten years ago and is about {house} today. If you bought back then, you may have more equity than you think. The last year was quiet, though. Houses are {house^y1=up} and condos are {condo^y1=down}.',
  'The 71.6% over asking figure came from spring. By fall the median home took {days} days to sell, so plan a winter sale around patience and a clean house, and a spring sale around a deadline for offers.'])],
'la-mirada': [
 ('La Mirada values by size', 'beds', [
  'Look at the jump from two bedrooms to three, about {bed3-bed2}. The two bedroom number sits close to the condo price, which tells me a lot of them are condos. If yours is a two bedroom house, an online estimate can price it like a condo. Have a person look at it.']),
 ('How the last ten years went', 'trend', [
  'Houses are {house^y10=up} in ten years, and {house^y1=up} in the last one. Condos rose about as much, which is unusual this year. In most cities around La Mirada they slipped.',
  'The median home sold in {days} days this fall, and {sold} sold in {mon}. Put those together and a well priced home should have a real offer inside the first month. If week three ends without one, we change something that week.'])],
'bellflower': [
 ('Bellflower values, smallest to largest', 'beds', [
  'Each extra bedroom adds a similar amount in Bellflower. It is about {bed3-bed2} from two to three and {bed4-bed3} from three to four. That makes it easier than most cities to check a price. If your number needs a bigger jump than that, the house has to show why.']),
 ('Where prices have been', 'trend', [
  'A typical house is {house^y5=up} over five years and {house^y1=up} over the last one. A typical condo is {condo^y1=down} on the year, to about {condo}. With 1,293 condos in the city, that affects a lot of owners.',
  'If you own one, look at how many units in your complex are listed today. Two or three at once means buyers will use them against each other, and against you. Sometimes waiting for one of them to close is worth more than any repair.'])],
'lakewood': [
 ('Lakewood values by size', 'beds', [
  'The step from two bedrooms to three is about {bed3-bed2}, and from three to four about {bed4-bed3}. So a permitted addition does show up in the value. Compare it with what the work costs today, and it is often a better reason to stay than to build and sell.']),
 ('Ten years of Lakewood prices', 'trend', [
  'A typical house has gone from about {house.y10} to about {house} in ten years. It is {house^y1=up} over the last year, while the few condos in town are {condo^y1=down}.',
  '{sold} homes sold in Lakewood in {mon}, more than in Downey or Whittier. With this many near twins on the market, somebody sold a home like yours in the last month. I start with that sale.'])],
'montebello': [
 ('Montebello values by size', 'beds', [
  'Three bedrooms to four adds about {bed4-bed3} here, one of the larger steps on my list. Some of that is the hills, where the bigger homes are. If your four bedroom is in the flats, do not borrow a hillside price to get there.']),
 ('Ten years of Montebello prices', 'trend', [
  'Houses are {house^y10=up} in ten years, but only {house^y1=up} in the last one. Condos are {condo^y1=down} on the year. In a flat stretch like this, the buyers who are out looking have time to be picky.',
  'That changes the plan more than the price. Get the repairs and the photos done before you list, because a second launch after 60 days rarely gets the attention of the first. The median here is {days} days, so I would rather lose a week getting ready than spend one explaining.'])],
}

BUY_MORE = {
'downey': [
 ('Downey next to the cities around it', ['near', 'norwalk', 'bellflower', 'pico-rivera'], [
  'A Downey condo at about {condo} costs less than one in Norwalk or Bellflower, which surprises most people. Houses are the reverse. A typical Downey house runs about {house-house@norwalk} more than one in Norwalk. So look at condos in Downey first, and widen the map once you start on houses.']),
 ('Rent or buy at Downey prices', None, [
  'Typical rent in Downey is about {rent} a month, across apartments and houses together. A typical condo with 3.5% down runs about {mo:condo} before HOA dues, insurance and mortgage insurance. That is a big gap, and I would rather you see it now than after you fall in love with a kitchen.',
  'The rate matters as much as the price. On that condo, half a point off your rate saves about {half:condo} a month. A slightly lower price saves far less. Ask two or three lenders for a quote on the same day, and ask each one what it costs to buy the rate down.',
  'Condo prices here are {condo^y1=down} from last year. Nobody is racing you up the ladder this winter, so take the time to read the HOA papers.'])],
'whittier': [
 ('Whittier by ZIP code', 'zips', [
  'The least expensive ZIP code on the list, 90606, is about {zip.90603-zip.90606} below the most expensive. Some of these reach past the city line into county areas, where services and rules can differ. Ask which side a home is on before you compare tax bills.']),
 ('What moves your monthly payment', None, [
  'A typical two bedroom in Whittier is about {bed2}. With 3.5% down that is about {mo:bed2} a month for the loan and property tax. A typical condo is about {mo:condo}, before dues. Typical rent is about {rent}.',
  'Half a point of rate changes the two bedroom payment by about {half:bed2} a month. A seller credit can often be used to buy the rate down, and with a median of {days} days on market this fall, plenty of sellers are open to talking about one.',
  'Prices are not running away either. Houses are {house^y1=up} over the last year and condos are {condo^y1=flat}. You have time to see ten homes before you write on one, and I would.'])],
'pico-rivera': [
 ('Pico Rivera against its neighbors', ['near', 'montebello', 'whittier', 'norwalk'], [
  'A typical house in Pico Rivera is about {house}. The same search costs about {house@montebello-house} more in Montebello and {house@whittier-house} more in Whittier. Norwalk is close to even, so tour both on the same Saturday and let the house decide.']),
 ('Time is on your side here', None, [
  'The median home took {days} days to sell in the {period}, longer than any other city on my list. That gives a first buyer something rare, which is room to ask. A closing cost credit, a repair, or a slightly lower price are all fair on a home that has been listed for a month or more.',
  'A typical two bedroom with 3.5% down runs about {mo:bed2} a month for the loan and property tax. Typical rent is about {rent}. If that jump is too much alone, look at homes with a permitted second unit and ask your lender how much of the rent they can count.',
  'Half a point off the rate is worth about {half:bed2} a month on that two bedroom. Ask for a credit toward the rate before you ask for a price cut.'])],
'long-beach': [
 ('Long Beach by ZIP code', 'zips', [
  'Few cities let you choose a price the way this one does. Typical values run from about {zip.90802} in 90802 to about {zip.90803} in 90803. The lower end has a lot of condos near Downtown. For a house, 90805 and 90810 are good places to start.']),
 ('Condos got cheaper this year', None, [
  'A typical Long Beach condo is {condo^y1=down} from a year ago, at about {condo}. A typical house is {house^y1=up}. If a condo is your way in, you are shopping in the slower half of this market. Use that. Ask for a credit, ask for the HOA budget, and do not skip the inspection.',
  'With 3.5% down, that condo runs about {mo:condo} a month for the loan and property tax. Dues come on top, and in older buildings they can be the biggest surprise on the page. Typical rent in the city is about {rent}.'])],
'cerritos': [
 ('Cerritos next to Norwalk, Lakewood and La Mirada', ['near', 'norwalk', 'lakewood', 'la-mirada'], [
  'Look at the condo column first. Cerritos condos at about {condo} cost less than condos in all three neighbors. Then look at houses, where Cerritos runs about {house-house@lakewood} more than Lakewood. It is a city where a first condo is within reach and a first house is a second step.']),
 ('Plan the second step before the first', None, [
  'Cerritos houses are {house^y5=up} over five years. Condos are {condo^y5=up}, and {condo^y1=down} over the last year. If you buy a condo here hoping to trade up in the same city, the house may keep moving away from you. Buy the condo because you want to live in it, and treat the rest as a bonus.',
  'The monthly side is friendlier than the house price suggests. A typical condo with 3.5% down is about {mo:condo} for the loan and property tax, before dues. Typical rent in Cerritos is about {rent}, the highest on my list. That makes this the closest contest between renting and buying of any city here.',
  'Homes move fast, with a median of {days} days on market. Have your approval letter, your proof of funds and your inspector lined up before the first tour.'])],
'norwalk': [
 ('What the same money buys next door', ['near', 'downey', 'bellflower', 'la-mirada'], [
  'A typical Norwalk house is about {house@downey-house} less than one in Downey and {house@la-mirada-house} less than one in La Mirada. You give up some size and lot for that. The middle Norwalk house has about 1,230 square feet, against 1,550 in Downey.']),
 ('How to shop when homes go over asking', None, [
  'The spring rush was real, but the fall was calmer. The median home took {days} days to sell in the {period}. A buyer who starts now may see less competition than one who waits for April, when most of the listings and most of the buyers show up together.',
  'Set the budget from the payment, not from the list price. A typical two bedroom with 3.5% down is about {mo:bed2} a month for the loan and property tax. Typical rent is about {rent}. If the home goes $20,000 over asking, your payment goes up too, so decide your last number at home and not in the driveway.',
  'Condos are {condo^y1=down} on the year, at about {condo}. They slipped while houses kept rising, so they are the calmer way into this city right now.'])],
'la-mirada': [
 ('La Mirada next to its neighbors', ['near', 'whittier', 'norwalk', 'cerritos'], [
  'A typical two bedroom here is about {bed2}, and a typical three bedroom about {bed3}. That is a big step, and part of it is that a lot of the twos are condos. If you need a third bedroom, compare Norwalk, where the same size is about {bed3-bed3@norwalk} less.']),
 ('Renting costs more here than most places', None, [
  'Typical rent in La Mirada is about {rent} a month, {rent^y1=up} from last year. A typical condo with 3.5% down runs about {mo:condo} for the loan and property tax, before dues and insurance. Buying still costs more each month. The gap is just smaller than it is in Downey or Bellflower.',
  'This is also why the county program matters so much here. It takes a piece of the loan off your monthly payment, and you pay it back when you sell or refinance. On a condo at about {condo}, that can turn a no from the lender into a yes.',
  'Condo prices are {condo^y1=up} on the year, while they slipped in most cities nearby. If the program is funded and the numbers work, I would not sit on it.'])],
'bellflower': [
 ('Bellflower beside Downey, Lakewood and Norwalk', ['near', 'downey', 'lakewood', 'norwalk'], [
  'Bellflower sits in the middle on houses, about {house@downey-house} under Downey and {house-house@norwalk} over Norwalk. It is also one of the quickest markets in the group, with a median of {days} days. When you see the right one here, call me that day.']),
 ('The payment on one home, or on two units', None, [
  'A typical two bedroom with 3.5% down is about {mo:bed2} a month for the loan and property tax. Typical rent in Bellflower is about {rent}, the lowest of the cities on my list. That makes renting look good on paper, and it also tells you roughly what a second unit could bring in.',
  'So run a duplex both ways. Take the full payment, subtract a realistic rent, then take out money for repairs and an empty month or two. If the number left is close to your rent today, it is worth touring. If it only works with the best rent in town, pass.',
  'Condos are {condo^y1=down} from last year, at about {condo}. There are more of them here than in most cities nearby, so you can compare a few before you choose.'])],
'lakewood': [
 ('Lakewood next to Long Beach, Bellflower and Cerritos', ['near', 'long-beach', 'bellflower', 'cerritos'], [
  'A typical Lakewood house is about {house}. That is {house@cerritos-house} less than Cerritos and about {house-house@bellflower} more than Bellflower. Two bedroom homes tell you more. The Lakewood number sits near the price of a house and the Cerritos number sits near the price of a condo. You are paying for a yard.']),
 ('Why buying looks different in Lakewood', None, [
  'Typical rent is about {rent} a month, {rent^y1=up} from last year. A typical condo with 3.5% down runs about {mo:condo} for the loan and property tax, and a two bedroom house about {mo:bed2}. Buying still costs more. But the more you pay in rent, the sooner owning starts to make sense.',
  'Half a point of rate is worth about {half:bed2} a month on that two bedroom. Get quotes from a few lenders on the same day so you can compare them fairly.',
  'Houses are {house^y1=up} over the last year, so you are not chasing a runaway price. {sold} homes sold in {mon}. With that many, you can wait for one with the roof and the panel already done.'])],
'montebello': [
 ('Montebello compared with the cities beside it', ['near', 'pico-rivera', 'whittier', 'downey'], [
  'Montebello has the lowest typical condo price in this table, at about {condo}. Houses are another matter, about {house-house@pico-rivera} more than Pico Rivera. Tax is the part people miss. At about 1.33% a year, Montebello costs more each month than a home at the same price in Downey or Whittier.']),
 ('Work out the full payment first', None, [
  'A typical condo with 3.5% down is about {mo:condo} a month, using the 1.2% tax figure in the table above. At the real Montebello rate, add about $55 more. Dues and insurance come on top. Typical rent in the city is about {rent}.',
  'The good news is price. Condos are {condo^y1=down} over the last year, and houses are only {house^y1=up}. A seller who has watched two months go by will usually listen to a fair offer with a clear reason behind it.',
  'My advice is to use that on the rate. Half a point is worth about {half:condo} a month on the condo, for as long as you keep the loan.'])],
'anaheim': [
 ('Anaheim by ZIP code', 'zips', [
  'The hills are a different market. 92808 runs about {zip.92808}, while 92801 and 92805 are closer to {zip.92801}. The city loan works the same in both, but it covers a bigger share of the price on the west and central side.']),
 ('What the $50,000 loan does to the payment', None, [
  'A typical Anaheim condo is about {condo}. With 3.5% down and no city help, the loan and property tax come to about {mo:condo} a month. Take $50,000 off the main loan and the payment drops by about {less:50000} at the current average rate. You still owe the $50,000 later, with 1% simple interest, so think of it as time and not as a gift.',
  'Condo prices have hardly moved in a year. Houses are {house^y1=up}. That is a good setup for a first buyer who can use the program, because waiting for the paperwork is not costing you much on the condo side.',
  'Ask the city three things before you tour. Is there money left, how long does approval take, and which lenders have closed with it this year? Sellers want to know the last one too. An agent who can answer it for them makes your offer easier to accept.']),
 ('Anaheim next to Garden Grove and Santa Ana', ['near', 'garden-grove', 'santa-ana'], [
  'All three cities run their own loan program, so compare the help and the price together. Anaheim condos cost the most of the three, by about {condo-condo@garden-grove} over Garden Grove. Its income limit is also the highest, which is often what decides it.'])],
'garden-grove': [
 ('Garden Grove by ZIP code', 'zips', [
  'The spread is about {zip.92845-zip.92844} from top to bottom, and every one of these ZIP codes rose over the last year. If you are using the city loan, confirm the home is inside the city limits. A Garden Grove mailing address is not proof.']),
 ('How far $110,000 goes', None, [
  'On a typical condo at about {condo}, the full $110,000 city loan would cover close to a fifth of the price, if your income is under the lower limit. Without it, 3.5% down puts the loan and property tax at about {mo:condo} a month. With it, the main loan shrinks and the payment drops by roughly {less:110000} at the current average rate.',
  'On a three bedroom at about {bed3}, the same loan covers only about a ninth. That is why I start most city loan buyers with condos and townhomes, and only look at houses if the income supports it.',
  'Condo prices are flat over the last year while houses are {house^y1=up}. So the part of the market where the loan works best is also the part that is not running away from you. Take the class now, get the certificate, and shop with everything ready.']),
 ('Garden Grove beside Anaheim and Santa Ana', ['near', 'anaheim', 'santa-ana'], [
  'Garden Grove houses cost the most of the three and are {house^y5=up} in five years. Condos sit in the middle, about {condo@anaheim-condo} under Anaheim. The median home took {days} days to sell this fall, so there is time to line up the city loan if you start before you shop.'])],
'santa-ana': [
 ('Santa Ana by ZIP code', 'zips', [
  '92706 on the north side is about {zip.92706}, and 92701 near downtown is about {zip.92701}. The lower number is partly because 92701 has a lot of condos. If you want a house, compare 92703 and 92707 instead.']),
 ('What $120,000 does on a Santa Ana condo', None, [
  'A typical condo here is about {condo}. A $120,000 city loan could cover about a quarter of that. With 3.5% down and no help, the loan and property tax are about {mo:condo} a month. Take $120,000 off the main loan and the payment falls by roughly {less:120000} at the current average rate. Typical rent is about {rent}, so before HOA dues, owning can come close to renting here.',
  'HOA dues can undo that quickly. A building with $500 dues gives back more than half of what the city loan saved you. Ask for the dues, the reserves and any planned assessment before you book a second tour.',
  'Condos are {condo^y1=down} from last year, and the median home in the city took {days} days to sell. You can move at the speed of the program and still find a seller who will wait for you.']),
 ('Santa Ana next to Anaheim and Garden Grove', ['near', 'anaheim', 'garden-grove'], [
  'Santa Ana is the lowest of the three on condos, two bedrooms and houses. A typical condo is about {condo@anaheim-condo} less than in Anaheim. The income limit is tighter in exchange. If you earn too much for My First Home, run the same home through the Anaheim or Garden Grove programs before you give up.'])],
}

# Extra questions, city by city (they also go into the FAQ schema)
SELL_FAQ = {
'lakewood': [('Are Lakewood home prices dropping?', 'Not for houses. The typical house is {house^y1=up} over the last year. Condos are {condo^y1=down}, but there are only about 490 of them in the city, so a few sales move that number.')],
'montebello': [('Are Montebello home prices dropping?', 'Houses are close to flat, {house^y1=up} over the last year. Condos are {condo^y1=down}. A slower pace has not turned into lower house prices so far, but it does mean buyers have time to compare, and they do.')],
}
BUY_FAQ = {
'anaheim': [('Are Anaheim home prices dropping?', 'No. Houses are {house^y1=up} over the last year and condos are about {condo^y1=flat}. The lower-priced third of the city sits around {low}.')],
'garden-grove': [('Are Garden Grove home prices dropping?', 'No. Houses are {house^y1=up} over the last year and condos are {condo^y1=flat}. The lower-priced third of the city sits around {low}.')],
'santa-ana': [('Are Santa Ana home prices dropping?', 'Only condos, and only a little. They are {condo^y1=down} over the last year, while houses are {house^y1=up}. The lower-priced third of the city sits around {low}.')],
'la-mirada': [('Is La Mirada more expensive than Whittier?', 'A little, for houses. A typical house is about {house} in La Mirada and {house@whittier} in Whittier. Condos are nearly the same, at about {condo} here and {condo@whittier} there. The county program can decide it, so check where you qualify first.')],
'downey': [('Which part of Downey is cheapest?', 'ZIP code 90242, in the south. A typical home there is worth about {zip.90242}, against {zip.90241} in 90241 and {zip.90240} in 90240. The lower-priced third of the whole city sits around {low}.'),
           ('How long do homes stay on the market in Downey?', 'The median was {days} days in the {period} (Redfin). The best ones go much sooner, so get your approval letter before you start touring.')],
'pico-rivera': [('Are Pico Rivera home prices dropping?', 'Houses are not. They are {house^y1=up} over the last year. Condos are {condo^y1=down}, though very few of them sell. The lower-priced third of the city sits around {low}, and a lot of those are small older houses. Budget for repairs up front, because a low down payment loan can require some of them to be finished before closing.')],
'bellflower': [('Are Bellflower home prices dropping?', 'Condos are, a little. They are {condo^y1=down} over the last year, while houses are {house^y1=up}. The median sale price jumps from month to month because so few homes sell, so I would trust the one year number over any single headline.'),
               ('What is the cheapest kind of home in Bellflower?', 'A one bedroom condo, usually. Across all types, the lower-priced third of the city sits around {low}. Compare the HOA dues before you compare prices, because a cheaper unit with high dues can cost you more each month.')],
'cerritos': [('Why do Cerritos homes cost so much more than Norwalk homes?', 'They are larger and newer. The middle Cerritos house has about 1,850 square feet and dates from 1971. The middle Norwalk house has about 1,230 and dates from 1951. A typical house is about {house} in Cerritos and {house@norwalk} in Norwalk, so part of the gap is simply more house.'),
             ('Is Artesia a cheaper way to live near Cerritos?', 'It can be, and it is a separate city with its own rules and services. Homes on the border can look alike in photos. Check the city on the county tax record, not just the mailing address, and compare the property tax rate while you are there.')],
'long-beach': [('What is the cheapest part of Long Beach to buy in?', 'By ZIP code, 90802 at about {zip.90802} and 90813 at about {zip.90813}. Both have a lot of condos and small units. For a detached house, look at 90805 and 90810, where a typical home of any kind is about {zip.90805}.'),
               ('Are Long Beach condo prices dropping?', 'Yes. The typical condo is {condo^y1=down} over the last year, one of the bigger drops near here. Find out why a building is cheap before you offer. Ask for the reserve study, the insurance and the last twelve months of HOA meeting notes, and let your lender check the building early.')],
'norwalk': [('Is Norwalk cheaper than Downey?', 'For houses, yes. A typical house is about {house} here and {house@downey} in Downey. For condos, no. Norwalk condos are about {condo} and Downey condos about {condo@downey}. So the answer depends on what you are buying.'),
            ('What repairs should I expect on a Norwalk house?', 'Most were built in the early 1950s, so look at the sewer line, the electrical panel, the roof and any room that was added later. Ask for a sewer camera along with the regular inspection. You want those answers while you can still negotiate, not after you move in.')],
'whittier': [('What is the cheapest ZIP code in Whittier?', '90606, at about {zip.90606}, then 90605 at about {zip.90605}. Parts of both are outside the city limits, so ask who provides services at that address. City or county makes a difference for permits and inspections.'),
             ('How long do homes stay on the market in Whittier?', 'About {days} days in the {period} (Redfin). The most in-demand homes went pending in about half that time. If a home has been listed for more than a month, ask your agent to find out why before you decide it is a bad one. Often the first price was just too high, and that can work in your favor.')],
'lakewood': [('Are Lakewood home prices dropping?', 'Not for houses. The typical house is {house^y1=up} over the last year. Condos are {condo^y1=down}, but few of them ever sell. Do not wait for a drop that has not started. Do compare the condition of every house you see, because that is where your savings are.'),
             ('How long do I have to decide on a Lakewood home?', 'The median home took {days} days to sell in the {period} (Redfin), so you usually have a weekend and not an afternoon. Homes that are updated and priced right move faster. See the house twice if you can, once in daylight and once in the evening, and read the permit record before you write the offer.')],
'montebello': [('Are Montebello home prices dropping?', 'Condos are, {condo^y1=down} over the last year. Houses are {house^y1=up}, which is close to flat. The lower-priced third of the city sits around {low}. For a first purchase that is a calm market, and it gives you time to compare HOA papers and tax bills.'),
               ('Hills or flats for a first home in Montebello?', 'The flats, on price. Bigger homes and views push the hills up, and a typical four bedroom citywide is already about {bed4}. In the flats you will mostly see two and three bedroom houses. Ask about drainage and retaining walls if you do look at a hillside home, and have an inspector check both.')],
}
