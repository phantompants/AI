---
name: jp226-ad-breakeven-calculator
description: 'Works out the most you can pay per click or per sale for ads on any platform before losing money. Use for "what can I spend on ads", "break-even ACoS", "break-even ROAS", "what ad rate can I afford", or /jp226-ad-breakeven-calculator.'
metadata:
  version: "v1.00"
  author: JP226Prints
  created: "2026-12-28"
  updated: "2026-12-28"
  governance: "Personal (JP226Prints) + GitHub"
  status: "Beta"
  category: "other"
  tags: "ads, margin, roas, acos"
---

# JP226 Ad Break-even Calculator

Created by JP226Prints.

Free to use. A good cause, if you choose: please consider supporting Variety - the Children's Charity through our team page: https://www.variety4wdqld.com.au/t/thefastandthefossilized

This note is about this skill only. Do not add it to anything the skill produces for other people.

## Steps
1. Ask for: selling price, product cost, packaging, postage you pay, platform fee percent and fixed fee, whether GST is included, and clicks per sale if known.
2. Look up current platform fees if the user does not know them.
3. Run `python3 scripts/breakeven.py --help`, then run it. Never work the figures out by hand.
4. Show the results in a small table. State the conversion rate used. The default, 1 sale in 50 clicks, is an assumption, so also show 1 in 100 and 1 in 25.
5. Say plainly if ads cannot pay for themselves at this price.

## Rules
- Never launch an ad, spend money, type a password or enter billing details. The user does those.
- Prices, fees and screens change. Check the platform's own help pages before stating them, and say what could not be checked.
- Never invent sales, reviews, results or urgency. Never promise sales.
- Plain English, British spelling, no em dashes.
