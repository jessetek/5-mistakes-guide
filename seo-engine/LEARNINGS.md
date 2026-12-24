# Learnings (read first, write last)

Newest entry at the top. Six lines max per entry. When a lesson keeps coming back, move it into SKILL.md
and delete it here, so this file stays short.

## Standing lessons (from building the engine, 2026-11-12)
- The old SEO brain died because it waited on data. Always ship the article and the site task, even with no Search Console data.
- Articles were orphaned: most had 0 or 1 inbound links, and 3 never made the sitemap or the index. `wire` plus the 2 manual links fix this every week.
- Three April posts were pre-dated with future months and noindexed. Never write future-dated content or numbers for a month that has not happened.
- Old articles say "Bilingual SoCal Realtor" in the author box. New articles use the template author box. Site task `author-box-bilingual` cleans up the old ones.
- 10 of 11 farm cities had no "Real Estate Agent in <City>" page. Those are the money queries, so site tasks build them one per week.

## Log
### 2026-12-23 (fix pass on the automated run)
- cities.json came out with names like "Whittier, CA Housing Market:" and no schools, because build_cities.py still parsed the old page titles. Fixed; it now stops if a name does not match its slug, and QC fails a bad schema city name.
- The stat blocks moved to November but the articles did not. Montebello was still "slowest" (now Pico Rivera, 65 days). Run tools/stale_stats.py after every stats move.
- The 14 seller and buyer pages were refreshed to November by hand. They are still under 1,000 words (task city-pages-wordcount). Numbers going stale is worse than a short page that is already live.
### 2026-12-23 (automated)
- Article: best-neighborhoods-in-whittier (topic 7). 1,425 body words, 8 sources; linked from the Whittier guide and living-in-whittier-ca. The queue still listed living-in-whittier-ca as queued, so I marked it published.
- Site task city-stats-november: all 47 cities moved to Redfin November 2026 (curl with a browser user agent works for redfin.com, WebFetch gets 405). 10 city pages were left at October because they already fail QC under 1,000 words; new task city-pages-wordcount added.
- Hard: cityofwhittier.org returns 403, so district facts came from search snippets; I did not map neighborhoods to ZIPs because no fetched source does. engine.py wire crashed on titles with no site suffix, fixed.
- Next: city-pages-wordcount, then queue (living-in-pico-rivera-ca). January rate watch is due in the first week of January.
### 2026-12-16 (automated)
- Article: living-in-whittier-ca (topic 6, Whittier head target). 1,578 body words, 8 sources; linked from the Whittier guide and downey-vs-whittier-where-to-buy.
- Site task refresh-oldest: socal-refinance-guide-2026 moved from the Nov 12 rate (7.11%) to Dec 10 (7.23%), break-even table recomputed.
- Hard: cityofwhittier.org returns 403 and a few Wikipedia subpages 404, so history and schools came from the Whittier article, the 1987 quake page and the Habitat Authority site. refresh_rates and sync_faq touched 2 other pages; a lot of non-engine work landed on main since Dec 9, so check git log first.
- Next: best-neighborhoods-in-whittier (queued), then refresh the rate watch pages or check best-socal-cities and down-payment-assistance drafts for unsourced stats.
### 2026-12-09 (automated)
- Article: selling-a-house-in-downey-timeline (topic 5, seller intent). About 1,040 body words, 4 sources (Civ. Code 1102.3, 1103, C.A.R. RPA, Redfin); linked from the Downey guide and cost-of-owning.
- Site task refresh-oldest: socal-spring-buying-season-may-2026 had an invented 6.42% rate and made-up inventory figures; rewritten with real PMMS April and May 2026 numbers.
- Hard: C.A.R. forms and ICE reports would not fetch, so I left out escrow length and the ICE closing-time figure. Fixed template kb.css v=33 to v=34 (QC failed on new builds).
- Next: the other 2026 drafts from April (seller-pricing-strategy, down-payment-assistance, best-socal-cities) likely hold similar unsourced stats. Aim for 1,200 words; this one came in short.
### 2026-12-02 (automated)
- Article: socal-rate-watch-november-2026 (monthly rate watch, first week of month). 681 body words, real PMMS data; history page and October recap updated and linked.
- Site task refresh-oldest: mello-roos-explained-socal-buyers rewritten with only sourced claims (Civil Code 1102.6b, notice rules); the old $3K-$8K, 0.5-1.5% and 20-40 year figures had no source.
- Hard: rate watches are short (QC passes at about 680 words, so keep them tight); downeyca-style sites and sdarcc.gov time out on fetch, baylegal.com worked.
- Next: topic queue resumes with selling-a-house-in-downey-timeline; refresh socal-spring-buying-season-may-2026 (next oldest, check for stale claims). December rate watch is due in the first week of January.
### 2026-11-25 (automated)
- Article: cost-of-owning-a-home-in-downey (topic 4, costs). About 1,550 body words, 6 sources; linked from the Downey guide and living-in-downey-ca.
- Site task refresh-oldest: living-in-downey-ca now matches cities.json ($874K, 38 days); dropped the 1.25% total rate claim because no fetched county page states it.
- Hard: LA County pages give the 1% levy and 2% cap but no citywide Downey rate; per-ZIP rates only on third-party sites, so I left them out.
- Next: the old faq in other drafts may repeat the 1.25% claim (grep it). Then selling-a-house-in-downey-timeline.
### 2026-11-18 (automated)
- Article: best-neighborhoods-in-downey (topic 3). 1,145 body words, 5 sources; linked from the Downey guide and living-in-downey-ca.
- Site task sitemap-lastmod done: 230 URLs now carry lastmod from git history.
- Hard: city sites (downeyca.org) return 403 to fetch, so park facts came from search snippets; per-ZIP prices are not sourced, so I used the bedroom/type prices from the Downey guide instead.
- Found: living-in-downey-ca still says $926K and 45 days, which contradicts cities.json ($874K, 38). Fix that draft next run, then refresh-oldest.
### 2026-11-12 (sitewide improvements, by hand, Jesse approved the list)
- All 10 farm-city agent pages are live, linked from their city guides and a new Service Areas directory; their bilingual redirects were repointed.
- Bilingual and dashes are gone sitewide (copy and schema). QC should stay green on any page you touch; if an old page fails, fix it as part of the run.
- New /insights/socal-mortgage-rate-history holds every monthly PMMS average. When you write a monthly rate watch, ALSO add that month's row to the history table, rebuild it, and link it from the new watch.
- April and June 2026 rate watches now redirect to the history page. Next site task: sitemap-lastmod, then refresh-oldest.

### 2026-11-12 (second run, automated)
- Article: downey-vs-whittier-where-to-buy (topic 2, compare intent). About 1,050 body words, 6 sources; linked from the Whittier guide and the living-in-downey article.
- Site task predated-drafts done. The old drafts invented a rate cut and 6.3% rates; real PMMS rose to 7.40% in October. The official history CSV at freddiemac.com/pmms/docs/PMMS_history.csv works with curl and gives every weekly number.
- Hard: QC wants 1,000+ words, so rewrites with only real data needed extra sourced-math sections (payments, 15 vs 30, break-even).
- Whittier guide had a bilingual FAQ in its schema; removed. Pages april, june and may rate pages still FAIL QC for bilingual and dashes, so fix them via author-box-bilingual.
- Next: author-box-bilingual (include those 3 rate pages), then best-neighborhoods-in-downey. Aim for 1,200 words.

### 2026-11-12 (built by hand, Jesse approved weekly auto-publish)
- Article: living-in-downey-ca (topic 1, Downey head target). 1,082 body words, 6 sources, linked from /neighborhoods/downey and the Mello-Roos article.
- Linking from old pages surfaced old copy violations (bilingual in schema FAQ and og tags, en dashes). Fix them in any page you touch, so every run leaves the site cleaner.
- (Resolved 2026-11-12) Jesse retired the bilingual-realtor-downey article. It 301s to /real-estate-agent-downey. Never recreate a bilingual article or topic.
- (2026-11-12) Jesse also retired the 15 best-bilingual-realtor-<city> pages. Downey 301s to /real-estate-agent-downey, the rest to /neighborhoods/<city>. After building a city's agent page, run `engine.py repoint <city>`.
- Next: site task predated-drafts, then the topic downey-vs-whittier-where-to-buy.
- (2026-12-16) Jesse retired all 11 /real-estate-agent-<city> pages as boring and redundant. They forward to /neighborhoods/<city>; files are in archive/agent-pages-2026-12-16/. This replaces every older note here about agent pages. Never rebuild or link one.
- (2026-12-20) Full site QC (Jessetek/runs/site-qc-2026-12-20.md). Search Console: 37 of 90 city and article pages were not indexed, including every /sell-over-asking-<city>. Whole paragraphs were the same on every city page. Fixed in build_city_pages.py: the generic "How I would sell yours", "Your first four steps" and statewide program list are gone, the case story shows in full only on its own city, and each city gets its own section from seo-engine/data/city_copy_extra.py (county roll numbers). Never add a paragraph that repeats word for word across city pages; put shared advice in one guide and link to it.
- (2026-12-20) Titles: keep the whole <title> at 60 characters or less. The engine now adds " | Jesse Oñate" only when it fits. Schema `name` is always "Jesse Onate" (no ñ, matches citations); visible text keeps the ñ.
- (2026-12-20) Vercel Web Analytics is not enabled on the project, so VERCEL_ANALYTICS is false in public/js/analytics.js. GA4 still runs. The footer now has a legal row (Privacy, Terms, Accessibility, Working with Jesse); new posts get it from templates/post.html.
- (2026-12-23) Jesse: hover animations that move things feel cheap. `calm_motion.py` stripped them from 259 files. Keep scroll reveals, never add a moving hover.
- (2026-12-23) The 23 city pages have city-only market sections (`seo-engine/data/city_copy_market.py`) and every price is a token, so a refresh cannot leave an old number. All 23 pass the 1,000 word gate.
- (2026-12-23) "Sell my house fast Downey" had the most impressions near page 1 (positions 7 to 13). `selling-a-house-in-downey-timeline` now answers it first. Check its position around 2027-01-20 before changing it again.
- (2026-12-23) gsc_snapshot.py failed on the Macs because Python had no certificate list. Fixed in the script. QC no longer flags pages with their own design or the error and tool pages (lists at the top of `qc()` in engine.py).
- (2026-12-23) 46 city guides showed raw link code (`<a href=`) as text, because the FAQ builder escaped answers that hold links. Fixed in `links()` in build_calc_answers.py. QC now fails on raw code and on garbled numbers ("91006 is at November million").
- (2026-12-23) A number refresh must also rebuild what repeats the number: ranks, cards, the RSS feed, FAQ, calculators. 98 guides had November rents with October ranks. The full order is in SKILL.md step 2.
- (2026-12-23) Zillow stopped publishing rent for La Puente and Maywood, so those two guides keep October 2026 rent with its date. That is correct.
- (2026-12-23) Change a title only in the draft, then run `engine.py build`. The build now puts it on the /insights card, the feed and published.json too.
- 2026-12-23 design system: spacing lives at the end of kb.css in three numbers. `--sp` is half the gap between plain sections, `--band` is the space inside a colored band, `--gx` is the side margin (40px, 18px on phones). A new section class goes in those lists; never set its padding on the page. Card rows fill themselves by card count, so do not set columns per page. The header button is two words ("Let's talk") and sits at the right.
- 2026-12-23: check a layout change at 390, 820 and 1366 wide. The tablet size is where rows broke (one card left over, a screen-tall gap on home).
- **2026-12-23, phones:** about 44% of Google views are on phones, more from Instagram. `js/header.js` folds long lists on phones and tablets (cities, articles, reviews, /learn), turns `.ca-card` answers into tap-to-open, and shows a calculator bar while the answer is off screen. All text stays in the HTML. Write answers the normal way; do not add your own accordions or "show more".
- **2026-12-23, page jumps:** the booking and form script moves its iframe off the page while it loads. Any new embed needs a wrapper with a min-height (or `data-booking` and `/js/booking.js`), or the page jumps.
