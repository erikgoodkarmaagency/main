# TikTok checks

No past GoodKarma deck audited a live TikTok account. These checks come from what the GK App can pull, the TikTok Shop pilot playbook (2026), and the Meta checks that carry over. Add what the first real run teaches to the fine-tuning notes in `SKILL.md`.

## Data pulls

| What | Call |
|---|---|
| Headline: spend, ROAS, CPA, link CTR, CPC, CPM, top creatives | `get_tiktok_ads_performance` with `since`/`until`, both years and the last 90 days |
| Account, campaigns, ad groups, ads | `query_tiktok_ads`, resources `account`, `campaigns`, `adgroups`, `ads`, each window and each month |
| Creatives | `query_tiktok_ads`, resource `creatives` |
| Per-ad spend, clicks, CTR, purchases, ROAS, ranked by spend | `get_tiktok_creative_insights` with `since`/`until`, `limit` 200 |
| Landing page of every switched-on ad | `query_tiktok_ads`, resource `destinations` (current snapshot, ignores dates, takes 15 to 50 seconds) |

**What the GK App doesn't give you.** No market parameter, so per-country results only come from campaign or ad group names. No video covers (TikTok permission pending), so no thumbnails. No hook rate, hold rate or watch time. No TikTok Shop or GMV Max sales, affiliate or creator data, live hours, Spark Ads flag, pixel event match quality, or shop rating. Say "not verified" for any of these, and list them in the hand-back.

## Checks, one slide each

**tiktok-yoy. Year on year.** Spend, revenue per TikTok, ROAS, purchases, CPA, link CTR, CPC, CPM, both years. If TikTok started this year, compare the first three months with the last three. Put TikTok's ROAS and CPA beside Meta's for the same window, and say TikTok's attribution differs.

**tiktok-campaigns. Campaigns and structure.** Every campaign with objective, optimisation event, Smart+ or manual, spend, ROAS, CPA and status. Flag:
- ad groups far below about 50 conversions a week
- budgets under about €100 a day per market (the floor in the TikTok Shop playbook), spread across many ad groups
- traffic or video-view objectives where sales are the goal
- Smart+ against manual results, and whether the comparison is fair

**tiktok-creative. Creative volume and wear-out.** From creative insights:
- ads live against ads with real spend
- new ads per month (the playbook aims for many per product per week, TikTok tires faster than Meta)
- link CTR and cost per click by the ad's week of running, week 1 = 100, for ads with €300+ spend
- spend on ads that passed €100 with no sale
- top ads by ROAS with €300+ spend, and top spenders
- from names or the Ad Library: creator content against brand-made content, and whether ads look made for TikTok (9:16, sound on, product in use, hook in the first two seconds) or are reused Meta ads

**tiktok-landing. Landing pages.** From `destinations`: the distinct URLs per ad group, ads pointing at the home page, ads pointing at different pages within one ad group, and `adsWithoutUrl` reported on its own (usually catalogue ads). Open the main URLs on mobile with the same checks as Meta.

**tiktok-tracking. Tracking.** TikTok purchases and revenue against the store for the same window. Purchases with no value. UTM tags on destination URLs. Whether the Events API (server-side tracking) runs beside the pixel is a check for onboarding.

**tiktok-shop. TikTok Shop,** only if the brand runs one or is pitching it. The app can't read Shop data, so list what to check in onboarding: two or three hero products priced about €20 to €100, GMV Max or video shopping ads, open affiliate commission (15% or more, with samples), share of sales from affiliates, fulfilment speed and shop rating.

## Layouts

| Id | Layout |
|---|---|
| tiktok-yoy | KPI table with a Meta column, "What it means" panel |
| tiktok-campaigns | campaign table with status pills, three bullets |
| tiktok-creative | index table, three stat cards |
| tiktok-landing | numbered items |
| tiktok-tracking | numbered items |
| tiktok-shop | numbered items |
