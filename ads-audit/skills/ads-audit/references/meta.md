# Meta checks

The standard is Amely's Lola Club audit (https://claude.ai/artifact/24ksJUu18fGc7U8ivFcBUV). Slide ids below match her deck, with a `meta-` prefix when other platforms are in the same deck.

## Data pulls

| What | Call |
|---|---|
| Headline results, both years and the last 90 days | `get_meta_ads_performance` with `since`/`until` |
| Campaigns: objective, optimisation event, status, start and stop dates | `query_meta_ads`, resource `campaigns` |
| Ad set settings: targeting, ages, countries, custom audiences in and out, Advantage+ audience, optimisation event, attribution setting, budgets, status | `query_meta_ads`, resource `adsets` |
| Results per campaign, ad set and ad, with reach, frequency and the `actions` list (landing page views, adds to cart, checkouts, purchases, 3-second video views, ThruPlays where present) | `query_meta_ads`, resource `insights`, level `campaign`, `adset`, `ad`, each window |
| Monthly results | `insights` with `since`/`until` per month, or `timeIncrement: 1` summed by month |
| Daily results per ad, for wear-out | `insights`, level `ad`, `timeIncrement: 1` |
| Results per country | `insights` with `market`, or per-country ad sets |
| Ad formats, links, UTM tags | `query_meta_ads`, resource `ads` |
| What was switched on, off and changed, and when | `query_meta_ads`, resource `activities`, category `STATUS`, then `BUDGET` and `TARGETING` |

Reach can't be added up across ad sets or days. Take frequency from a pull at the level you report, never from summed reach.

If `insights` carries no 3-second views or ThruPlays, hook and hold rate come from Motion where the brand has a workspace there (`get_creative_insights`, SPEND first, then HOOK). Otherwise leave them out and say so.

If `ads` fails (it returned a Meta error twice on The Lola Club), take formats from ad names and ad-level insights, and check links and UTM tags on live ads in the Meta Ad Library. Say which you used.

## Checks, one slide each

**meta-yoy. Year on year.** Spend, revenue per Meta, ROAS, purchases, CPA, average order value, CPM, link CTR, cost per link click, landing page views per link click, and visit to purchase (purchases ÷ landing page views). Both years and the change. Then the steps between click and sale, both years:
- link click to landing page view
- landing page view to add to cart (add-to-cart rate), and cost per add to cart
- add to cart to checkout (checkout rate)
- checkout to purchase (purchase rate)

Name the step that dropped most, and what usually causes it: a drop before add to cart points at the page or the offer, between cart and checkout at shipping costs or trust, between checkout and purchase at payment or surprise costs. High CTR with few adds to cart is a landing page problem, not an ad problem. Lola Club: clicks rose, reach got pricier, fewer visitors bought. Zazi: CPM fell from €9.70 to €6.20, but the share of link clicks that reached the site fell from 60% to 43%, so cheaper reach was worse traffic.

**meta-campaigns. Campaigns.** The largest by spend this year: name, objective, optimisation event, dates, spend, ROAS, status (live, or stopped with the date). Count new campaigns this year. Flag any campaign whose optimisation event doesn't match its job: traffic or page views where sales are the goal (Bibi, Grandorf), awareness optimised for ad recall, lead campaigns with no follow-up. Give the top three campaigns' share of revenue. Also flag:
- campaigns spending less than half their budget (delivery or a bid cap holding them back)
- campaigns with spend and no conversions at all (tracking, or the wrong event)
- campaigns under 1 ROAS for most of the last 90 days, not just one bad week

**meta-focus. Where the money goes.** Classify every ad set:
- cold prospecting (new people, asked to buy)
- site visitors and carts
- visitors mixed with lookalikes
- existing customers
- lead or sign-up
- awareness (reach, traffic, engagement, video views)

Spend, share and ROAS (or cost per lead) per group, both years, and for the last four months. Flag a group that went to zero, and a group taking spend with almost no return. For lead campaigns, give cost per lead, how many leads, and whether one ran before the last peak.

**meta-trend. Cost per new customer by month.** Cold prospecting CPA and spend per month, this year against last, as a line chart with spend as grey bars. Name the months where spend and CPA rose together. Note campaigns whose exclusions make last year look better than pure prospecting.

**meta-budget. Budget spread and the learning phase.** Per month: ad sets live, average daily budget per ad set, purchases per ad set per week, against about 50 a week. Ads per ad set (two or fewer means too little to test, as on Confy). The biggest campaign's reach and frequency over the year. As a guide, frequency above about 2.5 over a month on cold audiences, or above 5 to 6 on retargeting, comes with falling CTR. Show the CTR drop next to it, because frequency alone proves nothing. Ad sets aimed at a country the store doesn't sell well in (Zazi's Australia ad sets).

**meta-targeting. Who chose the audience.** Spend by Meta's choice (Advantage+ audience on), set by hand without interests, set by hand with interests. Ad sets, spend, share, ROAS, CPA per group, both years. Note when each ran and whether the comparison is fair.

**meta-issues. Settings that waste budget or blur results.** List what doesn't add up:
- age ranges that differ across campaigns, and who they leave out (Palais: almost every ad set women 25 to 55)
- names that don't match the settings
- retargeting or catalogue ad sets inside prospecting campaigns
- customers sitting in a sale campaign and a retention campaign at once
- campaigns each excluding a different group
- frequency on past-buyer and retargeting audiences, per person and per week, against the guide above
- the attribution setting against how long people take to buy. For expensive products (Bibi's jewellery), a 7-day click window misses sales: say so, and suggest offline conversions or a measurement tool.

**meta-markets. Results per country,** when the account runs in more than one: spend share, ROAS, CPA, CPC per country, against the store's sales share per country. Flag a country taking a large share at far worse results (Essenza Home: DE 44% of budget at 2.14 against NL at 4.12).

**meta-fatigue. Creative wear-out.** A CTR drop of 20% or more from an ad's own best week is wear-out. For ads with €300+ spend, index link CTR and cost per link click by the ad's own week of running (week 1 = 100), both years. New ads per month. Share of spend on ads running four or more months. Count ads named as copies ("Copy"), because each copy starts with no learning. Count ads live against ads with real spend (No Label: 320 to 440 live, 9 to 14 with real spend). Total spend on ads that passed €100 with no sale, and its share of budget (Zazi: €3,824, 31%).

**meta-ads. Formats and tracking.** Share of spend, ROAS and link CTR per format (image, video, catalogue, carousel, partnership, unclear) both years. Formats that worked then stopped. For video, how many run over 15 seconds.

Video attention, for videos with €300+ spend where the data exists:
- **hook rate:** 3-second views ÷ impressions. Under about 20% the opening isn't stopping people, 25% or more is working.
- **hold rate:** ThruPlays ÷ 3-second views. Under about 40% the video loses people after the opening, 50% or more is holding them.

Put each video in one of four groups and give the fix:

| Hook | Hold | What it means | Fix |
|---|---|---|---|
| low | low | neither the opening nor the video works | new video |
| low | high | good video, weak opening | new first three seconds, same body |
| high | low | the opening promises something the video doesn't deliver | tighter pacing after the hook |
| high | high | working | more versions of this angle |

These cut-offs are rules of thumb for sorting, not industry benchmarks. On a slide, compare videos with each other and with the account's own average.

Tracking:
- live ad links carry UTM tags
- purchases carry a value (SolidNature: 287 purchases, €0)
- no other event carries an order value (Zazi's registration event did)
- custom conversions belong to this shop
- no rows with spend and no purchases where purchases are the goal, revenue with no purchase count, more purchases than checkouts (the checkout event isn't firing), or purchases above about 15% of link clicks (double counting, or mostly past buyers)
- if a Shopify or Triple Whale source is connected, Meta purchases and revenue against it for the same window

**meta-landing. Landing pages.** Visit to purchase, both years. Then open the links of live ads (Meta Ad Library) on mobile and check that:
- the offer in the ad is the first thing on the page
- products and sizes in the ad are in stock
- new arrivals don't open on pre-orders
- set or bundle discounts are explained
- product pages show reviews near the top, and proof (before and after, study results, video) where the product needs it
- sale pages don't lead with sold-out products
- cart cross-sells fit the product, and the discount code field doesn't send people off to hunt for a code

Say the date and how much you checked. With no browser, skip this slide and say so.

**meta-creative. Creative angles** (for the short version, and as context). Format counts, how often new creative launches, top ads by ROAS with €300+ spend, top spenders, and the angles in use (product, UGC, creator, founder, reviews, offer, comparison) with a count of each. Which creators' ads got spend and which didn't (Confy: two creators above 2.2 ROAS, the rest's ads barely spent). Credit what works with its number.

Judge creative by **concept** (the idea, such as gifting, founder story, a product problem) and **angle** (the ways that idea is shown: UGC, founder to camera, problem and solution, review). Group ads by concept from their names or the Ad Library, then:
- **Concept before ad.** A weak ad inside a strong concept needs a new angle, not a kill. Give each concept a verdict: scale, try new angles, or stop.
- **Real variety.** Count distinct concepts and angles, not ads. Ten ads that differ only in colour or a line of text count as one: Meta groups near-identical ads and treats them as one. If most ad sets hold two or three near-identical ads, that is the finding.
- **The mix of new work.** Share of new ads that refresh a proven concept, stretch a winning concept into a new angle, or try something new. If almost nothing new has been tried in three months, say so.

## Layouts

| Id | Layout |
|---|---|
| meta-yoy | KPI table (`.tbl`), "What it means" panel |
| meta-campaigns | campaign table with status pills (`.pill.on` = live), three bullets |
| meta-focus | stage table with a yellow total row (`.tr.hi`), three stat cards |
| meta-trend | inline SVG line chart in a `.chart` card, "The numbers" panel |
| meta-budget | four stat cards, two bullets |
| meta-targeting | table, then three small panels |
| meta-issues | six numbered items (`.pr`, `.pn`, `.pt`, `.pd`) in two columns |
| meta-markets | country table, two stat cards |
| meta-fatigue | index table, two stat cards |
| meta-ads | format table, three panels (copies, best format, tracking), hook and hold grid when there is video data |
| meta-landing | six numbered items |
