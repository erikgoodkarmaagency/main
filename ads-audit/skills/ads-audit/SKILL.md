---
name: ads-audit
description: The paid ads audit for a prospect or client, covering Meta, Google Ads and TikTok. Use when someone asks for an "ads audit", "Meta audit", "Google Ads audit", "TikTok audit", "account audit", "account scan", "quickscan", "Meta and content audit" or "creative audit" for a lead, or when gk-proposal-deck pitches acquisition. Pulls each connected ad platform through the GK App, compares this year with the same period last year, puts the platforms against the store's own sales, and runs a fixed checklist per platform built from GoodKarma's past audits. Builds a full audit deck on the GoodKarma Design System, or a short version (one slide per platform plus a creative slide) for proposals.
---

# Paid ads audit: Meta, Google Ads, TikTok

This skill replaces `meta-audit`. It is built from every paid-media audit GoodKarma made in 2025 and 2026: Amely's Lola Club audit (the standard for depth), Zazi (the standard for ranking findings by money), No Label (the standard for comparing with last year and citing sources), Hidden Hills and the Filling Pieces conversion check (the standard for Google), plus the scans in the Palais, Gladskin, Grandorf, Confy, Bibi van der Velden, SolidNature and Essenza Home proposals.

Open these before you build:
- `references/patterns.md`: what past audits found again and again, and the mistakes that went out to clients. Read it first.
- `references/meta.md`, `references/google.md`, `references/tiktok.md`: the data pulls and checks for each platform. Read only the ones you run.
- Amely's Lola Club deck, https://claude.ai/artifact/24ksJUu18fGc7U8ivFcBUV, for slide markup.

**Which platforms.** Run every platform the lead has connected in the GK App, unless the person names some. In a proposal, run the platforms being pitched that have an account. A platform being pitched with no account gets no audit slide: say "no account yet" in the hand-back, never fill the slide with a plan.

**Two outputs, one analysis.** Always run Steps 1 to 5. Then:
- **Full audit deck** (the default): Step 6.
- **Short version** for a proposal, or when someone asks for it: Step 7. When gk-proposal-deck runs this skill, hand it the findings and words. Its template places them on its scan slides.

---

## Rules for every finding

1. **Every number comes from the GK App.** A call, an email, a screenshot or the prospect's brief is context, never an audit figure. The exceptions are the Meta Ad Library and the live website, named as the source. If the brief says one thing and the data another, the data wins and the gap is a finding.
2. **One window per slide, named on the slide.** The main comparison is this year to date against the same dates last year. The last 90 days show where the account is now. Use exactly those windows on every platform. A slide never mixes windows, and a label like "Aug to Nov" must match the dates you pulled (Palais said "Aug to Nov" over a "last 90 days" pull, Gladskin changed the label without changing the numbers).
3. **Name the source and the attribution on the slide or in the notes:** "Meta's own figures, 7-day click and 1-day view, not matched to Shopify". Never mix platform revenue with Shopify, Triple Whale or Billy Grace revenue in one table. Put them side by side and call the gap a finding.
4. **One currency.** Quote the app's converted figures. Never convert yourself. A deck that shows € on one slide and $ on the next (Confy, Gladskin) has a bug.
5. **Say which click you mean.** Use link CTR and cost per link click. Never quote all-clicks CTR, which counts likes and profile taps (Zazi's 8 to 16% "click rates" were mostly likes). If a source only has all-clicks, label it.
6. **Check what is switched off, and since when.** "Catalogue was the best format (6.61 ROAS) and has been off since 31 August" is the finding. "No catalogue ads" is half of it. Things that worked and were switched off turn up in almost every audit.
7. **Check settings, not names.** An ad set named "ADVplus" can have Advantage+ audience off. A campaign named "Purchase" can optimise for page views (Grandorf). Read the settings before you say what something does.
8. **Separate the flattering parts.** Retargeting and existing customers on Meta, and branded search on Google, show high ROAS because those people were buying anyway. Report them apart from cold prospecting and non-branded, and never benchmark against them.
9. **Say when a comparison isn't fair**, for example a setup that only ran in peak season, or a year with a site migration.
10. **Recompute ratios from sums.** Add up spend, revenue and conversions, then work out ROAS, CPA and CTR. Never average ratios or percentages. Then check every ratio on a slide against its own sums (Gladskin printed a €116 CPA and "€32 per purchase" on one slide).
11. **Thresholds.** Don't call an ad, ad set or keyword a winner or loser on less than about €300 spend, or a ROAS on fewer than about 10 purchases. Say how many it rests on when it is few (Bibi's 1.50 ROAS was one order).
12. **Every claim has its number.** "Most ad sets", "heavy reliance on branded", "static outperforms" are not findings until they say how many, how much, or what share.
13. **Every fix sits on a finding, ranked by money at stake.**
14. **Compare with the account, not the industry.** The reference files give rough cut-offs (frequency, hook and hold rate, funnel steps) to help you spot problems. On a slide, compare with the account's own history, other campaigns, or the store's break-even. Never quote an industry benchmark or a figure about Meta's algorithm unless the person gives you a source for it.

---

## Step 1: Check the lead is set up

Call `list_clients`. Find the prospect in the leads or clients list, take its exact slug (for example `LOLA_CLUB`), and see which platforms show as connected.

- **A platform you need isn't connected:** stop for that platform. It needs adding in the GK App: an entry in `src/config/leads.ts` in GoodKarmaAms/gk-app (merged), the Railway variable for the account id (`META_<SLUG>_AD_ACCOUNT_ID`, and the matching Google and TikTok variables in the same file), and access for GoodKarma's business or manager account to the ad account. Railway redeploys after a variable is set, which takes a few minutes, so a first "not connected" right after setup usually means wait and retry.
- **Connected:** say which platforms in one line and carry on.

Never ask for an access token, and never accept one in the chat.

## Step 2: Get the context

Read what the prospect wants: the Productive deal and its notes, Fathom calls, Gmail threads. Note:
- the target (revenue, orders, CPA or ROAS) and the online margin, if given
- markets they sell in and markets they want
- anything that makes a year unusual: a site migration, a new market, a sale moved, an agency change
- who runs which channel today (several agencies means nobody owns the total, which Oilily's audit found)

If a source can't be read, say so in the hand-back. Check whether a teammate already has an audit open for this lead (Productive tasks, Slack). If so, tell the person before you start.

## Step 3: Pull the data

Set the windows first and use them on every platform:
- **This year:** 1 January to yesterday. **Last year:** the same dates a year earlier.
- **Now:** the last 90 days.
- **By month:** each calendar month of both years.

Pull the store first, then each platform:

| What | Call |
|---|---|
| Store sales, orders, AOV, new and returning, per market | `get_shopify_revenue` with `since`/`until`, both years. Respect `sourceCaveat`. |
| Store sessions and conversion rate per market | `get_shopify_funnel`, both years |
| Blended attribution, where connected | `get_triple_whale_attribution` with `yoySince`/`yoyUntil` |
| Each platform | the tables in `references/meta.md`, `google.md`, `tiktok.md` |

**Not connected yet, but the prospect sent an Ads Manager export?** Use it for Meta, name it as the source with its date range and currency, and run `scripts/meta_export.py <file> ad_set` (with `python3 -I`). It works out every ratio from sums, flags tracking problems, and counts ads per ad set. Exports can't show what was switched off or when, so say those checks weren't done.

Results are long. Save every pull to a file in the scratchpad and work through them with a short script, never by eye. Keep the script's tables: the slides are built from them. If a call fails, try once more, then use the fallback in the platform file and say which you used.

## Step 4: Run the checks

**First, the whole picture (one or two slides, before any platform):**
- Ad spend per platform against store sales and orders, both years, and the share of store revenue each platform claims. If platforms together claim more revenue than the store took, say so.
- The month where spend grew fastest against the change in store sales (No Label's November: spend +102%, revenue +8%).
- Sales and conversion per market. Flag markets with sessions but almost no orders (Hidden Hills had 37,000 sessions from China at close to zero conversion) and markets ads spend in that the store can't ship to.
- **Break-even ROAS**, when the margin is known: 1 ÷ margin (a 66% margin breaks even near 1.5). Put every platform and campaign type against it.
- New against returning customers, from Shopify or Triple Whale. Without either, write "not verified".

**Then each platform:** run every check in its reference file. Keep the findings that matter, and rank them by money at stake: wasted spend, revenue left on the table, or spend going to a part of the account that can't pay back.

Use the `gk-account-lead-knowledge-base` skill to interpret the numbers.

## Step 5: Write the words

Load `gk-copy` (`brand_voice.md` and `formats.md`) before writing.

- **Titles are findings,** in one sentence: "Spend nearly tripled, but each euro now earns less". Never a topic word like "Campaigns".
- **Every content slide has an "In plain words" box** under the title: the finding in two or three sentences a founder would follow.
- **Name metrics in plain words the first time:** "Revenue per €1 (ROAS)", "Cost per sale (CPA)", "Share who click (CTR)", "Cost per 1,000 views (CPM)", "Share of searches where your ad showed (impression share)".
- **Proof under the box:** a table, chart or stat cards, plus two or three bullets with exact numbers.
- **Credit what works.** Each platform section names one or two things going well, with their numbers, before the problems.
- **Caveats go in the speaker notes:** source, attribution, exact dates, what wasn't verified, why a comparison may be off.
- **The closing slide ranks the fixes,** most impact first, numbered, each tied to a finding and its platform, with when: this week (tracking, money being wasted now), the next two weeks (creative and budget), or the first month (structure and new tests).
- **For the three biggest fixes, add a test in the speaker notes:** what we expect and why, the one thing we change, how we'll know it worked, and which existing ad or campaign it starts from.

Then load `bans.md` and check every line. No em dashes, no semicolons, no "→" in text, no hype. Then run the pre-publish checks in `references/patterns.md`.

## Step 6: Build the full audit deck

Use the org's design system: `https://claude.ai/artifact/N2Lx5DBUpqigT2BhbVtBdq` (slug `aa3ff330-c396-458d-90c1-484b3ea09ab8`).

1. **Create the deck** from the Slides artifact type (`describe_type` first), titled `[Lead] — Ads audit — [Month YYYY]`, or `[Lead] — Meta audit — [Month YYYY]` when only one platform is audited (name that platform). Client name as in the GK App.
2. **Slides, in this order:**

| Id | Slide |
|---|---|
| cover | Dark cover: logo, lead name, "Ads audit: [this year] vs [last year]", platforms, dates |
| summary | Four stat cards (spend, store revenue, blended ROAS or cost per new customer, the headline problem), "In plain words", five bullets |
| picture | The whole picture: spend per platform against store sales, markets, break-even |
| meta-* | Meta section, ids and layouts in `references/meta.md` |
| google-* | Google section, `references/google.md` |
| tiktok-* | TikTok section, `references/tiktok.md` |
| close | Dark: the fixes, most impact first, numbered, platform named on each |

   Leave out a slide whose check found nothing worth saying, and say which in the hand-back. A full three-platform deck runs about 20 to 25 slides. Keep it under 30.
3. **Write the files** in a new scratchpad folder, `<root>/project/`:
   - `deck.css`: copy `templates/full/deck.css` as it is.
   - `slides/<id>.html`: one `<section id>` at 1920×1080 per file. For markup, read a matching slide in Amely's deck (`read_file`, one path a call) and rebuild it. Google and TikTok slides reuse the same layouts (stat cards `.stats4`, tables `.tbl`, numbered items `.pr`, panels, `.chart`, the yellow `.bottom` box). **Every word and number must be replaced.**
   - `deck.json`: `v` 5, `createdOnFiles` now, `lists` `"css"`, `format` `{"v":1,"shared":["project/deck.css"]}`, the title, `order`, sections (one per platform), `cover` `"cover"`, the two Moderat faces (`project/ds/gk/fonts/Moderat-Regular.otf` as "Moderat", `project/ds/gk/fonts/Moderat-Medium.otf` as "Moderat Medium"), and one `designSystems` record: title "GoodKarma Design System", namespace `gk`, the address above, the version `list_files` reports, `copiedAt` now.
4. **Run the pre-publish checks** in `references/patterns.md`.
5. **Publish** with `publish_files` (mode `patch`), at most 15 files a call, `deck.json` in the last call.
6. **Install the design system** with one `copy_file` call: `project/tokens.json` as `project/ds/gk/tokens.json`, `project/fonts/Moderat-Regular.otf` and `project/fonts/Moderat-Medium.otf` under `project/ds/gk/fonts/`, and `project/templates/monthly-report/assets/logo-white.png` as `project/ds/gk/logo-white.png`.

Design rules the templates follow: no lines, no box outlines, dark only for the cover and the closing slide, no page numbers, logo on the cover only, smallest text 24px (tables, chart labels and notes 20px). Charts: this year black, last year grey (#9A9A9A), spend as grey bars (#CFCFCF) on a right axis, legend at the top of the card.

## Step 7: The short version

One slide per audited platform plus one creative slide, in the Palais format: five findings beside three headline numbers (spend, ROAS, cost per purchase or per conversion), and a creative slide (format mix line, "What's going well", "What we recommend", format counts).

- Take the five findings per platform with the most money at stake. Each is two or three sentences: what we saw, the number, and "We would" plus the fix. Keep each under about 230 characters.
- Put the window and source in the kicker: "Last 90 days, 9 Sep to 7 Dec 2026, Meta's own figures".
- **For a proposal:** hand the findings and words to gk-proposal-deck and stop.
- **On its own:** create a Slides deck titled `[Lead] — Proposal — Ads audit — [Mon YYYY]`, copy `templates/short/deck.css` and `templates/short/slides/`. Use `meta-audit.html` as the layout for each platform slide (rename it `google-audit.html`, `tiktok-audit.html`), replace every `[bracket]`, run the pre-publish checks, then publish and install the design system as in Step 6 (no logo needed).

## Step 8: Hand back

A few lines:
- the deck link
- the platforms audited, the windows, and the account ids
- the three findings with the most money at stake
- platforms not audited and why (not connected, no account, pitched only)
- slides left out, and why
- what wasn't verified (new against returning without Shopify, Google conversion settings, TikTok Shop, landing pages without a browser)
- any source that couldn't be read

---

## Fine-tuning notes

Add what goes wrong on real runs here, so the next run avoids it.

- **The Lola Club, Dec 2026, first run (Meta only, two slides, last 90 days):** the lead wasn't in the GK App and had to be added. The `ads` resource returned a Meta error twice. The Productive notes couldn't be read. The 90-day window missed the story: catalogue ads were off since 31 August, not absent, ad sets named "ADVplus" had Advantage+ audience off, and spend had nearly tripled against 2025 while each euro earned less.
- **The Lola Club, Amely's audit (13 slides, year to date against 2025):** the reference for the Meta checks. See `references/meta.md`.
- **Dec 2026, review of all past audits:** see `references/patterns.md`. The Meta video, funnel, frequency, concept and data-flag checks, and the export script, come from the `meta-ads-auditor` plugin, adapted for client decks: its industry benchmarks and Meta algorithm figures had no source, so they are guides here, never slide content. The Google checks come mostly from Hidden Hills, Filling Pieces, Palais, Grandorf and No Label. No past deck audited a live TikTok account, so `references/tiktok.md` is built from the GK App's TikTok data and the TikTok Shop playbook, and the first real TikTok run should add notes here.
