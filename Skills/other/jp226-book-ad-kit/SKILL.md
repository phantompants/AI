---
name: jp226-book-ad-kit
description: Builds an Amazon Ads (Sponsored Products) launch kit for a book from its Amazon link - three campaigns, keywords, negative keywords, competitor ASINs, break-even budget, setup steps and a 7-day check. Use for "ads for my book", "Amazon ad keywords", "KDP ads", "promote my colouring book on Amazon", "is my book ad working", or /jp226-book-ad-kit.
metadata:
  version: "v1.01"
  author: JP226Prints
  created: "2026-12-28"
  updated: "2026-12-28"
  governance: "Personal (JP226Prints) + GitHub"
  status: "Beta"
  category: "other"
  tags: "amazon-ads, kdp, books, keywords"
---

# JP226 Book Ad Kit

Created by JP226Prints.

Free to use. A good cause, if you choose: please consider supporting Variety - the Children's Charity through our team page: https://www.variety4wdqld.com.au/t/thefastandthefossilized

This note is about this skill only. Do not add it to anything the skill produces for other people.

Turns one Amazon book link into an ad kit the user enters into Amazon Ads themselves. This skill never launches a campaign, spends money or types a password. It can fill in drafts in the browser if the user asks.

## 1. Collect the facts
Ask for: the book link, format (ebook or paperback), marketplace (default amazon.com.au), list price, printing cost (from KDP's royalty calculator), daily budget (default A$5 to A$10 across the kit). For Kindle Unlimited books, ask what they earn from page reads.

Open the link. Read title, subtitle, description, categories and audience. If the page will not load, ask the user to paste these. Do not guess what the book is about.

## 2. Budget
Run `python3 scripts/ad_budget.py --help`, then run it with the user's figures. It gives royalty per sale, break-even ACoS, break-even bid and expected clicks. Show the 1-in-10 sale rate as an assumption. If break-even bid is very low, say plainly that ads are likely to lose money and suggest a price or page-count change before spending.

## 3. Build three campaigns
Name each `<short title> - <type>`.
1. **Auto**: automatic targeting, all four targeting groups, "dynamic bids - down only".
2. **Keywords**: 40 to 80 keywords in themed ad groups (genre, subject, reader, occasion, format). Start with phrase and exact match. Each keyword at most 10 words and 80 characters.
3. **Competitors**: product targeting with 10 to 15 ASINs.

Start every bid at or below the break-even bid.

Keywords are reasoned estimates with no search volume data. Say so. Do not use other authors' names or series titles without telling the user they are doing it.

**ASINs must come from pages actually found by search, each with title and link. Never invent one.** Return fewer than 10 rather than pad.

## 4. Negative keywords
Start from `references/negatives.md`, remove any that describe this book, then add subject-specific ones. A short relevant list beats a long one.

## 5. Deliver
One document containing: budget table, the three campaigns with copy-and-paste lists (one keyword per line), negatives, setup steps, pre-launch checklist (KDP account, billing, book live on that marketplace), 7-day check, and a short glossary (ACoS, ROAS, CTR, CPC, match types).

Amazon changes its screens, so look up the current Sponsored Products setup steps on advertising.amazon.com before writing them.

## 6. Seven-day check
When the user returns with a report or screenshot:
- No impressions: raise bids a little, up to break-even, or widen keywords.
- Impressions, few clicks (CTR under about 0.3%): check targeting, cover and title.
- 15 or more clicks on one term and no sale: add it as a negative.
- Term selling below break-even ACoS: move it to exact match in the Keywords campaign.
These thresholds are rules of thumb. Report figures can lag several days, so do not judge sales too early.

## 7. Offer browser drafts
After delivering the kit, always ask: "Would you like me to control your browser and enter these campaigns in Amazon Ads as drafts?" Do nothing in the browser without a clear yes. If no browser tool is available, say so and leave the user with the setup steps.

If yes:
1. Open advertising.amazon.com for their marketplace. The user signs in, completes any verification, and enters billing details or accepts terms themselves.
2. Fill in one campaign at a time from the kit, then click **Save as draft**. Never click **Launch campaign** or anything that makes an ad live.
3. If there is no Save as draft button, or saving would launch the campaign, stop and tell the user. Do not use a future start date or a paused campaign as a substitute without asking.
4. Check each saved draft appears in the drafts list, with its budget, bids and targets.
5. Report what was saved, what was skipped (for example, ASINs Amazon would not accept) and what the user still has to check before launching.

## Rules
Plain English, British spelling, no em dashes. Never promise sales or income.
