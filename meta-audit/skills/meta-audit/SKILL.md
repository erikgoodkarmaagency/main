---
name: meta-audit
description: The Meta and creative audit for a prospect. Use when someone asks for a "Meta audit", "Meta and content audit", "creative audit" or "ads audit" for a lead, or when gk-proposal-deck pitches acquisition with Meta. Pulls the lead's Meta ad account through the GK App (never an export or a screenshot) and builds two slides on the GoodKarma Design System, in the format of the Palais and Oilily audits: a Meta audit (five findings and three headline numbers) and a creative audit (what's going well, what we recommend, the format mix).
---

# Meta and creative audit

Two slides, built from the prospect's own Meta ad account:

1. **Meta audit.** Five findings, each with its number and what we would do, beside three headline numbers (spend, ROAS, cost per purchase).
2. **Creative audit.** One line on the format mix, a "What's going well" card, a "What we recommend" card, and the format counts.

The format comes from the Palais deck (slides 14 and 23) and the Oilily deck (slide 14). The first run was The Lola Club, Dec 2026: https://claude.ai/artifact/Y2xTkfrBxNwE8fVjoJm1Nb. Open it when you want to see what good looks like.

**Two ways it runs.**
- **On its own** ("do a Meta audit for [lead]"): build the two slides as a Slides deck, Step 6.
- **From gk-proposal-deck**, when acquisition is pitched: run Steps 1 to 5 here, then hand the findings and numbers back. The proposal skill puts them on the acquisition template's Meta scan and creative scan slides in its own canvas. Skip Step 6.

---

## Rules for every finding

1. **Every number comes from the GK App.** Numbers from a call, an email, Slack, a screenshot or the prospect's brief are context, never audit figures.
2. **Say the window.** The default is the last 90 days. The kicker on each slide names it (for example "Sep–Dec 2026"), and the speaker notes give the exact dates.
3. **ROAS is what Meta reports.** Say "Meta-reported" on the headline number. Never mix in Shopify or Triple Whale revenue.
4. **Never convert currency yourself.** If the account bills in another currency, quote the app's `converted` figures, which use the ECB rate.
5. **Name the ad, ad set or campaign and its number.** "Videos do well" is not a finding. "The Bobbie Oatmilk video earned a 9.37 ROAS on €972" is.
6. **Don't state a cause the data doesn't show.** Where a cause is likely but unchecked, say "likely, not verified", or leave it out.
7. **Retargeting ROAS overstates.** It counts people who already buy from the brand. Say so whenever retargeting looks like the best campaign.
8. **Recommend only what you checked.** Every recommendation sits on a finding.
9. **Spend thresholds.** Don't call an ad a winner or a loser on less than about €300 spend. Say how much it spent.

---

## Step 1: Check the lead is set up

Call `list_clients`. Find the prospect in the leads list and take its exact slug (for example `LOLA_CLUB`). Check Meta shows as connected.

- **Not a lead yet, or Meta not connected:** stop. Tell the person the lead needs adding in the GK App with its ad account id. That means an entry in `src/config/leads.ts` in GoodKarmaAms/gk-app (merged), plus the Railway variable `META_<SLUG>_AD_ACCOUNT_ID` on the gk-app service. Whoever adds it also needs to make sure GoodKarma's Meta business has access to the ad account. After the variable is set, Railway redeploys, which takes a few minutes, so a first "not connected" right after setup usually means wait and retry.
- **Connected:** say so in one line and carry on.

Never ask for an access token, and never accept one in the chat.

## Step 2: Get the context

Read what the prospect said they want before writing a finding:
- The deal in Productive: notes, scope, budget.
- Fathom call recordings and Gmail threads with the prospect, where you have them.

If a source can't be read, say so in the hand-back. Don't guess what it said.

## Step 3: Pull the data

Use the lead slug and the same window for every pull (`days: 90`, or `since`/`until` for exact dates).

| What | Call |
|---|---|
| Headline spend, ROAS, cost per purchase, CTR | `get_meta_ads_performance` |
| Per campaign: spend, revenue, ROAS, purchases, frequency, reach | `query_meta_ads`, resource `insights`, level `campaign` |
| Ad set settings: targeting, age, gender, countries, Advantage+ audience, budgets | `query_meta_ads`, resource `adsets` |
| Per ad set results, with frequency and reach | `query_meta_ads`, resource `insights`, level `adset` |
| Per ad results, with frequency | `query_meta_ads`, resource `insights`, level `ad` |
| Ad formats and thumbnails | `query_meta_ads`, resource `ads` |
| Recent changes people made | `query_meta_ads`, resource `activities`, category `BUDGET` or `STATUS` |

Results are long. Save them to files and work through them with a short script rather than reading them by eye. Sum spend and revenue yourself, then recompute ROAS and cost per purchase from the sums. Never average ratios.

If the `ads` resource fails (it returned a Meta error twice on The Lola Club), take the format from the ad names and the ad-level insights. Say in the hand-back that you couldn't pull thumbnails.

## Step 4: Work out the findings

Go through each check below. Keep the five that matter most for this account, with the biggest money at stake first.

**Account and campaigns**
- Total spend, ROAS and cost per purchase for the window.
- Prospecting against retargeting: spend share and ROAS of each.
- Best and worst campaign by ROAS, with spend. Name the sale or launch campaigns (Black Friday, new collection) and compare them with always-on.
- Frequency per campaign. Over about 4 on prospecting in 90 days means the same people keep seeing the ads.

**Structure**
- How many ad sets ran, and how many spent under €1K. A new ad set for every creative batch spreads budget thin, and each one restarts Meta's learning phase.
- Whether new ads go into proven ad sets or into new ones.

**Targeting**
- Age, gender and countries on prospecting ad sets.
- Whether Advantage+ audience is on or off, and since when.
- Whether retargeting and prospecting run in the same countries.

**Retargeting**
- Audience size (reach) and frequency per retargeting ad set. Past-buyer audiences with a frequency over about 10 are paying to reach people who would buy anyway.

**What's missing**
- Catalogue (dynamic product) ads, carousels, Advantage+ shopping campaigns, markets the brand ships to but doesn't prospect in.

**Creative** (for the second slide)
- Count of ads by format: image, video, carousel, catalogue, partnership (creator) ads.
- How often new creative launches, and whether the names follow a system.
- Top ads by ROAS with at least about €300 spend, and the top spenders.
- Angles in use: product, UGC (content made by customers or creators), founder, reviews, offer. Count each.
- The weakest packs that kept spending.

Use the `gk-account-lead-knowledge-base` skill to read the numbers.

## Step 5: Write the words

Load `gk-copy` (`brand_voice.md` and `formats.md`) before writing.

- **Meta audit:** five bullets, each two or three sentences: what we saw, the number, what we would do. Start the "what we do" sentence with "We would". Keep each bullet under about 230 characters so five fit.
- **Creative audit:** one lead line on the format mix. Each card has a short heading (under 30 characters) and four bullets of one or two sentences.
- Then load `bans.md` and check every line against it. No em dashes, no semicolons, no hype.

## Step 6: Build the slides (only when running on its own)

The deck uses the org's default design system, the GoodKarma Design System, `https://claude.ai/artifact/N2Lx5DBUpqigT2BhbVtBdq` (slug `aa3ff330-c396-458d-90c1-484b3ea09ab8`).

1. **Create the deck** from the Slides artifact type, titled `[Lead] — Proposal — Meta and content audit — [Mon YYYY]` (client names as in the GK App). Read the type's instructions first (`describe_type`).
2. **Write the files** in a new scratchpad folder, `<root>/project/`:
   - `deck.css`: copy `templates/deck.css` from this skill as it is.
   - `slides/meta-audit.html` and `slides/creative-audit.html`: copy from `templates/slides/` and replace every `[bracket]` with the findings and numbers. Fill the speaker notes with the account id and exact dates.
   - `deck.json`: `v` 5, `createdOnFiles` with now, `lists` `"css"`, `format` `{"v":1,"shared":["project/deck.css"]}`, the title, `order` `["meta-audit","creative-audit"]`, one section, the two Moderat faces (`project/ds/gk/fonts/Moderat-Regular.otf` as "Moderat", `project/ds/gk/fonts/Moderat-Medium.otf` as "Moderat Medium"), and one `designSystems` record: title "GoodKarma Design System", namespace `gk`, the artifact address above, the version `list_files` reports for it, `copiedAt` now.
3. **Publish** those four files with `publish_files` (mode `patch`).
4. **Install the design system** with one `copy_file` call from the design system: `project/tokens.json` as `project/ds/gk/tokens.json`, plus `project/fonts/Moderat-Regular.otf` and `project/fonts/Moderat-Medium.otf` under `project/ds/gk/fonts/`.

Layout rules the templates already follow: no lines, no box outlines, light slides only, no page numbers, no logo, smallest text 24px (notes 20px). Don't change them.

**Images.** The Palais version shows three of the prospect's ads beside the Meta findings. The template shows the headline numbers there instead, because ad thumbnails don't always come through. If the person sends screenshots of their best ads, upload them and swap them in.

## Step 7: Hand back

A few lines:
- the deck link (or, inside a proposal, that the findings went to the proposal skill)
- the window audited and the ad account id
- any source you couldn't read (Productive notes, thumbnails)
- anything marked "not verified"
- if someone else on the team has an open audit task for this lead, name it so the work isn't done twice

---

## Fine-tuning notes

Add what goes wrong on real runs here, so the next run avoids it.

- The Lola Club, Dec 2026, first run: the lead wasn't in the GK App and had to be added (`leads.ts` pull request plus the Railway variable) before any data came through. Meta showed "not connected" for a few minutes after the variable was set, until Railway finished redeploying. The `ads` resource returned a Meta error twice, so the slides show headline numbers where the ad images would go. The Productive deal notes couldn't be read.
