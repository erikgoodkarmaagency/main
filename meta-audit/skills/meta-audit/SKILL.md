---
name: meta-audit
description: The Meta ads audit for a prospect or client. Use when someone asks for a "Meta audit", "Meta account audit", "Meta and content audit", "creative audit" or "ads audit" for a lead, or when gk-proposal-deck pitches acquisition with Meta. Pulls the Meta ad account through the GK App and compares this year with the same period last year, the way Amely's Lola Club audit does. It covers results, campaigns, where the money goes, cost per new customer by month, budget spread and the learning phase, targeting, settings, creative wear-out, formats, tracking and landing pages, then ranks the fixes. Builds a full audit deck on the GoodKarma Design System, or a two-slide short version for proposals.
---

# Meta ads audit

The model for this skill is Amely's audit of The Lola Club, Dec 2026: https://claude.ai/artifact/24ksJUu18fGc7U8ivFcBUV. Open it before you build. It is the standard for depth, structure and tone. Every slide has a finding as its title, a yellow "In plain words" box, the proof, and the source in the speaker notes.

**Two outputs, one analysis.** Always run the full analysis (Steps 1 to 5). Then:
- **Full audit deck** (default when someone asks for a Meta audit): Step 6.
- **Short version**, two slides in the Palais layout (Meta audit and creative audit), when someone asks for "the short version", or for a proposal: Step 7. When gk-proposal-deck runs this skill, hand it the findings and the short-version words. Its own template places them on the Meta scan and creative scan slides.

---

## Rules for every finding

1. **Every number comes from the GK App.** A call, an email, Slack, a screenshot or the prospect's brief is context, never an audit figure. The exceptions are the Meta Ad Library and the live website, checked in Step 4 and named as the source.
2. **Compare like with like.** The main comparison is this year to date against the same dates last year (for example 1 Jan to 8 Dec, both years). The last 90 days show where the account is now. Label every number with its window.
3. **Check what is switched off, and since when.** Before writing "no catalogue ads" or "no retargeting", check whether it ran earlier and when it stopped. "Catalogue ads were the best format in 2026 (6.61 ROAS) and have been off since 31 August" is the finding. "No catalogue ads run" is half of it.
4. **Check settings, not names.** An ad set named "ADVplus" can have Advantage+ audience switched off. Read the targeting before you say what an ad set does.
5. **ROAS is what Meta reports.** Say so. Never mix in Shopify or Triple Whale revenue. Without Shopify access, new against returning customers is "not verified".
6. **Separate cold prospecting from retargeting.** Retargeting and existing-customer ad sets show high ROAS because those people buy anyway. Work out cold prospecting cost per purchase from ad sets with no visitor or customer audiences. Flag any retargeting ad set sitting inside a prospecting campaign, because it makes prospecting look better than it is.
7. **Say when a comparison isn't fair.** If one setup only ran in an expensive season (Advantage+ only during Sep to Dec, for example), say so on the slide.
8. **Recompute ratios from sums.** Add up spend, revenue and purchases, then work out ROAS, CPA and CTR. Never average ratios.
9. **Spend thresholds.** Don't call an ad a winner or a loser on less than about €300 spend. Say how many ads a figure rests on when it is few.
10. **Never convert currency yourself.** Quote the app's `converted` figures.
11. **Every fix sits on a finding.** Rank the fixes by how much money is at stake.

---

## Step 1: Check the lead is set up

Call `list_clients`. Find the prospect in the leads list (or the clients list) and take its exact slug, for example `LOLA_CLUB`. Check Meta shows as connected.

- **Not there, or Meta not connected:** stop. The lead needs adding in the GK App with its ad account id. That means an entry in `src/config/leads.ts` in GoodKarmaAms/gk-app (merged), plus the Railway variable `META_<SLUG>_AD_ACCOUNT_ID` on the gk-app service. GoodKarma's Meta business also needs access to the ad account. Railway redeploys after the variable is set, which takes a few minutes, so a first "not connected" right after setup usually means wait and retry.
- **Connected:** say so in one line and carry on.

Never ask for an access token, and never accept one in the chat.

## Step 2: Get the context

Read what the prospect wants before writing a finding: the Productive deal and its notes, Fathom calls, and Gmail threads. If a source can't be read, say so in the hand-back.

Check whether a teammate already has an audit open for this lead (Productive tasks, Slack). If they do, tell the person before you start, so the work isn't done twice.

## Step 3: Pull the data

Use the lead slug. Set the windows first:
- **This year:** 1 January to yesterday. **Last year:** the same dates a year earlier.
- **Now:** the last 90 days.
- **By month:** each calendar month of both years, for the trend slides.

| What | Call |
|---|---|
| Headline results, both years and the last 90 days | `get_meta_ads_performance` with `since`/`until` |
| Campaigns: objective, status, start and stop dates | `query_meta_ads`, resource `campaigns` |
| Ad set settings: targeting, ages, countries, custom audiences included and excluded, Advantage+ audience, budgets, status | `query_meta_ads`, resource `adsets` |
| Results per campaign, ad set and ad, with reach and frequency | `query_meta_ads`, resource `insights`, level `campaign`, `adset`, `ad`, for each window |
| Monthly results | `insights` with `since`/`until` per month (or `timeIncrement: 1` and sum by month) |
| Daily results per ad, for wear-out | `insights`, level `ad`, `timeIncrement: 1` |
| Ad formats, links, UTM tags | `query_meta_ads`, resource `ads` |
| What people switched on, off and changed, and when | `query_meta_ads`, resource `activities`, category `STATUS`, then `BUDGET` and `TARGETING` |

The results are long. Save every pull to a file and work through them with a short script, never by eye. Keep the script's tables: the slides are built from them.

If the `ads` resource fails (it returned a Meta error twice on The Lola Club), take formats from ad names and ad-level insights, and check links and UTM tags on live ads in the Meta Ad Library instead. Say which you used.

## Step 4: Run the checks

Each check below is one slide in the full deck. Work through all of them, then keep the findings that matter.

**1. Year on year.** Spend, revenue (per Meta), ROAS, purchases, CPA, average order value, CPM, link CTR, cost per link click, and visit to purchase (purchases divided by landing page views). Both years and the change. Work out which part of the funnel caused the change. On Lola Club: clicks rose, but reach got pricier and fewer visitors bought.

**2. Campaigns.** The largest campaigns by spend this year: name, dates run, spend, ROAS, and status (live or stopped, with the stop date). Count how many campaigns are new this year. Note what share of spend the biggest campaign took, and across how many ad sets.

**3. Where the money goes.** Classify every ad set by audience and objective:
- new people asked to buy (cold prospecting)
- recent site visitors and carts
- visitors mixed with lookalikes
- existing customers
- awareness (reach, traffic, engagement, video views)

Give spend, share and ROAS per group for both years, and repeat for the last four months. Flag a group that has gone to zero.

**4. Cost per new customer by month.** Cold prospecting CPA and spend per month, this year against last year, as a line chart with spend as grey bars. Name the months where spend went up and CPA went up with it. Note any campaign whose exclusions make last year's prospecting look better than pure prospecting.

**5. Budget spread and the learning phase.** Per month: ad sets live, average daily budget per ad set, and purchases per ad set per week. Meta needs about 50 purchases a week per ad set to leave the learning phase. Add the biggest campaign's reach and frequency over the year.

**6. Targeting.** Group spend by who chose the audience: Meta (Advantage+ audience on), set by hand without interests, set by hand with interests. Give ad sets, spend, share, ROAS and CPA per group for both years. Note when each setup ran, and whether the comparison is fair.

**7. Settings that waste budget or blur results.** Go through every live and recent ad set and list what doesn't add up:
- different age ranges across campaigns, and who they leave out
- names that don't match the settings
- retargeting or catalogue ad sets inside prospecting campaigns
- customers who sit in a sale campaign and a retention campaign at the same time
- campaigns that each exclude a different group
- frequency on past-buyer audiences (reach, impressions, views per person, and how often that is per week)

**8. Creative wear-out.** For ads with €300+ spend, index CTR and cost per click by the ad's own week of running (week 1 = 100), for both years. Count new ads per month. Give the share of spend on ads that ran in four or more calendar months. Count ads named as copies ("Copy"), because each copy restarts with no learning or social proof.

**9. Formats.** Share of spend, ROAS and CTR per format (image, video, catalogue, carousel, partnership, unclear from the name) for both years. Name formats that worked and then stopped. Check that live ad links carry UTM tags.

**10. Landing pages.** Visit to purchase for both years. Then open the links of live ads (from the Meta Ad Library) on mobile and check that:
- the offer in the ad is the first thing on the page
- the sizes and products in the ad are in stock
- new arrivals don't open on pre-orders
- set or bundle discounts are explained
- product pages show reviews
- sale pages don't lead with sold-out products

Say the date you checked and how much you checked. If no browser is available, skip this slide and say so in the hand-back.

**11. Creative (for the short version, and as context).** Format counts, how often new creative launches, top ads by ROAS with €300+ spend, top spenders, and the angles in use (product, UGC, founder, reviews, offer), with a count of each.

Use the `gk-account-lead-knowledge-base` skill to interpret the numbers.

## Step 5: Write the words

Load `gk-copy` (`brand_voice.md` and `formats.md`) before writing.

- **Titles are findings,** in one sentence: "Spend nearly tripled, but each euro now earns less". Never a topic word like "Campaigns".
- **Every content slide has an "In plain words" box** under the title. It gives the finding in two or three sentences a founder would follow without knowing Meta.
- **Name metrics in plain words the first time:** "Revenue per €1 (ROAS)", "Cost per sale (CPA)", "Share who click (CTR)", "Cost per 1,000 views (CPM)".
- **Proof under the box:** a table, a chart or stat cards, plus two or three bullets with the exact numbers.
- **Caveats go in the speaker notes:** source, exact dates, what wasn't verified, and why a comparison may be off.
- **The closing slide ranks the fixes:** "Six fixes, most impact first", numbered, each tied to a finding.

Then load `bans.md` and check every line. No em dashes, no semicolons (Amely's draft had two in titles), no "→" in text (write "to"), no hype.

## Step 6: Build the full audit deck

Use the org's design system, the GoodKarma Design System: `https://claude.ai/artifact/N2Lx5DBUpqigT2BhbVtBdq` (slug `aa3ff330-c396-458d-90c1-484b3ea09ab8`).

1. **Create the deck** from the Slides artifact type, titled `[Lead] — Meta audit — [Month YYYY]` (client name as in the GK App). Read the type's instructions first (`describe_type`).
2. **Slides, in this order** (ids as in Amely's deck):

| Id | Slide | Layout |
|---|---|---|
| cover | Dark cover: logo, lead name, "Meta account audit: [this year] vs [last year]", the dates | `section.dark.cover`, logo from `project/ds/gk/logo-white.png` |
| summary | Headline finding | four stat cards (`.stats4`), "In plain words", five bullets in a white panel |
| yoy | Year on year | the KPI table (`.tbl`), "What it means" panel beside it |
| campaigns | Campaigns | campaign table with status pills (`.pill.on` = live), three bullets |
| focus | Where the money goes | stage table with a yellow total row (`.tr.hi`), three stat cards |
| trend | Cost per new customer by month | inline SVG line chart in a `.chart` card, "The numbers" panel |
| budget | Budget spread | four stat cards, two bullets |
| targeting | Who chose the audience | table, then three small panels |
| issues | Settings | six numbered items (`.pr`, `.pn`, `.pt`, `.pd`) in two columns |
| fatigue | Creative wear-out | index table, two stat cards |
| ads | Formats | format table, three panels (copies, catalogue, tracking) |
| landing | Landing pages | six numbered items |
| close | The fixes, most impact first | dark, six numbered panels |

   Leave out a slide whose check found nothing worth saying, and say which in the hand-back.
3. **Write the files** in a new scratchpad folder, `<root>/project/`:
   - `deck.css`: copy `templates/full/deck.css` from this skill as it is.
   - `slides/<id>.html`: for markup, read the matching slide in Amely's deck (`read_file`, one path a call) and rebuild it with this lead's findings. **Every word and number on it must be replaced.** Before publishing, search the slide files for "Lola", "Bobbie", "Bruna" and any number you didn't put there. None may remain.
   - `deck.json`: `v` 5, `createdOnFiles` with now, `lists` `"css"`, `format` `{"v":1,"shared":["project/deck.css"]}`, the title, `order` (the ids above), sections, `cover` `"cover"`, the two Moderat faces (`project/ds/gk/fonts/Moderat-Regular.otf` as "Moderat", `project/ds/gk/fonts/Moderat-Medium.otf` as "Moderat Medium"), and one `designSystems` record: title "GoodKarma Design System", namespace `gk`, the address above, the version `list_files` reports for it, `copiedAt` now.
4. **Publish** with `publish_files` (mode `patch`), at most 15 files a call, `deck.json` in the last call.
5. **Install the design system** with one `copy_file` call from the design system: `project/tokens.json` as `project/ds/gk/tokens.json`, `project/fonts/Moderat-Regular.otf` and `project/fonts/Moderat-Medium.otf` under `project/ds/gk/fonts/`, and `project/templates/monthly-report/assets/logo-white.png` as `project/ds/gk/logo-white.png`.

Design rules the templates already follow: no lines, no box outlines, dark only for the cover and the closing slide, no page numbers, the logo on the cover only, smallest text 24px (tables, chart labels and notes 20px). Charts: this year black, last year grey (#9A9A9A), spend as grey bars (#CFCFCF) on a right axis, legend at the top of the card.

## Step 7: The short version (two slides)

Two slides in the Palais format: a Meta audit (five findings beside spend, ROAS and cost per purchase) and a creative audit (format mix line, "What's going well", "What we recommend", format counts).

- Take the five findings from Step 4 with the most money at stake. Each is two or three sentences: what we saw, the number, and "We would" plus the fix. Keep each under about 230 characters.
- Use the same windows as the full analysis. Say the window in the kicker.
- **For a proposal:** hand the findings and words to gk-proposal-deck and stop.
- **On its own:** create a Slides deck titled `[Lead] — Proposal — Meta and content audit — [Mon YYYY]`, copy `templates/short/deck.css` and `templates/short/slides/`, replace every `[bracket]`, then publish and install the design system as in Step 6 (the logo isn't needed).

## Step 8: Hand back

A few lines:
- the deck link
- the windows compared and the ad account id
- the three findings with the most money at stake
- slides left out, and why
- anything not verified (new against returning without Shopify, landing pages if no browser)
- any source that couldn't be read

---

## Fine-tuning notes

Add what goes wrong on real runs here, so the next run avoids it.

- **The Lola Club, Dec 2026, first run (two slides, last 90 days only):**
  - The lead wasn't in the GK App and had to be added with a `leads.ts` pull request and the Railway variable. Meta showed "not connected" for a few minutes while Railway redeployed.
  - The `ads` resource returned a Meta error twice.
  - The Productive notes couldn't be read.
  - The 90-day window missed the story. It said no catalogue ads run, when catalogue was the best format of the year and was switched off on 31 August. It said Advantage+ audience was off, but missed that ad sets named "ADVplus" had it switched off. It never compared with 2025, so it missed that spend nearly tripled while each euro earned less.
- **The Lola Club, Dec 2026, Amely's audit (13 slides, year to date against 2025):** the reference for this skill. It found:
  - 97% of spend asked for a sale, against 82% the year before
  - site-visitor retargeting had been off since 31 August, Black Friday included
  - 38 to 45 ad sets a month, none near 50 purchases a week
  - cold prospecting CPA rose with spend, from €12 to €61 between January and June
  - ads wore out after two weeks
  - 17% of ads were copies
  - holiday links had no UTM tags
  - landing pages didn't match the ads
  
  The steps above are built from her slides.
