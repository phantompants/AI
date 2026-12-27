---
name: jp226-ad-report-doctor
description: 'Reads an ad report (CSV or screenshot) from any platform and says what to stop, change, keep or wait on. Use for "is my ad working", "check my ad report", "why are my ads losing money", or /jp226-ad-report-doctor.'
metadata:
  version: "v1.00"
  author: JP226Prints
  created: "2026-12-28"
  updated: "2026-12-28"
  governance: "Personal (JP226Prints) + GitHub"
  status: "Beta"
  category: "other"
  tags: "ads, reporting, roas"
---

# JP226 Ad Report Doctor

Created by JP226Prints.

Free to use. A good cause, if you choose: please consider supporting Variety - the Children's Charity through our team page: https://www.variety4wdqld.com.au/t/thefastandthefossilized

This note is about this skill only. Do not add it to anything the skill produces for other people.

## Steps
1. Ask for the report, the platform and the date range. Ask for price and costs to set the maximum cost per sale.
2. For CSV, run `python3 scripts/report_doctor.py report.csv --max-cost-per-sale X`. Check the "columns used" line is right before trusting results. For screenshots, read the figures back to the user to confirm.
3. Check orders are orders. A "results" column may count clicks or views, not sales.
4. Give a short table: stop, change, keep, wait, each with one reason.
5. Suggest one or two changes at a time so their effect can be seen.
6. Recent days can be incomplete because platforms report sales late.

The thresholds are rules of thumb. Say so. Change nothing in the ad account without a clear yes.

## Rules
- Never launch an ad, spend money, type a password or enter billing details. The user does those.
- Prices, fees and screens change. Check the platform's own help pages before stating them, and say what could not be checked.
- Never invent sales, reviews, results or urgency. Never promise sales.
- Plain English, British spelling, no em dashes.
