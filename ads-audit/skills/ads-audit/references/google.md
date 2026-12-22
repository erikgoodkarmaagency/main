# Google Ads checks

Built from Hidden Hills (Google Ads, Q2 2026), the Filling Pieces conversion check (Oct 2026), and the Google scans in Palais, Grandorf, Gladskin and No Label.

## Data pulls

| What | Call |
|---|---|
| Headline: spend, ROAS, CPA, conversions, link CTR, CPC, CPM, branded and non-branded impression share | `get_google_ads_performance` with `since`/`until`, both years and the last 90 days |
| Campaigns: type, status, budget, spend, conversions, value | `query_google_ads`, resource `campaigns`, each window and each month |
| Impression share per campaign | `query_google_ads`, resource `impression_share` |
| Ad groups, ads, keywords | resources `ad_groups`, `ads`, `keywords` |
| Search terms | resource `search_terms`, last 90 days |
| What changed and when | resource `change_history` |
| Audiences | resource `audiences` |

For a client with one Google account per market, each market comes back on its own. Never add markets together. Quote `converted` figures.

**Impression share across campaigns:** add up `impressions`, and each campaign's eligible impressions (`impressions ÷ search_impression_share`), then divide the totals. Never average the percentages.

**What the GK App doesn't give you.** Check what `campaigns` returns. If bid strategy, target ROAS or CPA, impression share lost to budget or to rank, or device and country splits aren't in it, say "not verified" on the slide. The app can't read conversion action settings (primary or secondary), Merchant Center feed status, or consent mode. Those go in the hand-back as checks for onboarding week, unless the person can show you the screens.

## Classify every campaign

- **Branded search:** campaign or keywords contain the brand name. Brand-name terms in Performance Max or Shopping count too where the campaign name says so.
- **Non-branded search**, ideally split by category.
- **Performance Max** and **Shopping**, branded and non-branded where the name says so.
- **Demand Gen** and **YouTube**.
- **Remarketing.**

## Checks, one slide each

**google-yoy. Year on year.** Spend, conversion value, ROAS, conversions, CPA, link CTR, CPC, CPM, branded and non-branded impression share. Both years and the change. Hidden Hills had no year before GoodKarma started, so it compared quarter on quarter. Say so when you do the same.

**google-brand. Branded against non-branded.** Spend, share of spend, ROAS, CPA and impression share for branded and for everything else, both years. Branded ROAS is never the benchmark (Hidden Hills branded: 197, "not the number to manage by"). Give the total ROAS without branded. Flag:
- branded taking a large share of spend or conversions (No Label: 41% of Google spend)
- branded impression share under about 85%, which leaves the brand open to competitors
- non-branded far below the account average (Grandorf: account 5.4, non-branded Performance Max 0.6 to 1.8 per country)
- no non-branded search at all (Palais found Palais only through Performance Max)

If branded share is high, suggest a holdout test before cutting it, as No Label's audit did.

**google-campaigns. Campaigns.** Every campaign with type, spend, ROAS, CPA and a verdict: scale, keep, merge or cut. Flag:
- two Performance Max campaigns for one market (Hidden Hills DE v1 at 1.9 and v2 at 2.7, to merge)
- Demand Gen under 1 ROAS for several months running (Hidden Hills: 0.8, three quarters in a row)
- one Search or Shopping campaign covering every category (No Label, Gladskin's skin concerns sharing campaigns)
- campaigns that overlap on the same products or terms (Grandorf)

**google-budget. Held back by its own targets.** For each campaign with a target ROAS or CPA: target against actual, daily budget against average daily spend. Palais: both Performance Max campaigns spent about half their budget because the ROAS targets (5.1 and 5.3) sat above what they delivered. Also flag campaigns limited by budget while beating the account's ROAS. If bid data isn't in the pull, compare budget with spend and say targets weren't verified.

**google-terms. Search terms and keywords.** From the last 90 days of search terms: spend on terms with no conversion, the largest of them, and generic terms that don't match what the store sells (Grandorf: "pets place", "huisdieren"). Keywords built on product, ingredient or material against generic ones. Count negative keywords if the pull shows them.

**google-markets. Results per country.** Spend, ROAS, CPA per market, branded and non-branded per market (Palais: branded 4.9 ROAS in NL, 1.6 in DE). Against the store's sales and conversion per market. Markets in the store's plans with no campaigns. Copy language per market (Hidden Hills: English beat Dutch in a test, German copy opened DE).

**google-tracking. Conversion tracking.** Conversions and value per Google against the store for the same window. If Google claims far more or far less than the store, it's a finding. Ask, or flag for onboarding:
- which purchase action is primary, and that only one is (Filling Pieces: the Triple Whale import was primary and missed 23% of purchases and 28% of value the Google tag saw)
- legacy actions still set to primary
- enhanced conversions and consent mode v2 status
- view-through share of conversions

**google-feed. Feed and Shopping.** What you can see from the account and the site: products in Shopping and Performance Max, top products by spend, products with spend and no sales, slow sellers worth excluding (Grandorf's XXL packs). From onboarding, flag: a comparison shopping service partner (Hidden Hills credited Channable's with non-branded impression share rising from 37% to 49%), feed refresh rate, sold-out products in the feed, titles built on what people search (material, ingredient, colour), labels to split best sellers from the rest, a feed per language.

**google-gaps. What isn't running.** YouTube or Demand Gen absent, or running without a clear job. Placement exclusions on Demand Gen and Performance Max (Grandorf: low-quality domains). Stock-aware pausing for drops that sell out.

## Layouts

Reuse the Meta layouts in `templates/full/deck.css`:

| Id | Layout |
|---|---|
| google-yoy | KPI table, "What it means" panel |
| google-brand | two-row table (branded, non-branded) with impression share, three stat cards |
| google-campaigns | campaign table with verdict pills |
| google-budget | table (target, actual, budget, spend), two bullets |
| google-terms | top wasted terms table, two stat cards |
| google-markets | market table, two stat cards |
| google-tracking | numbered items |
| google-feed | numbered items |
