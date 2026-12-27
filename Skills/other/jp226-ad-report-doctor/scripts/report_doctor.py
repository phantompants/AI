"""Sort ad report rows into stop, change, keep or wait. Author: JP226Prints. v1.00"""
import argparse, csv, re

ALIASES = {
    "name": ["campaign", "campaign name", "ad", "ad name", "keyword", "targeting", "search term", "listing", "title"],
    "spend": ["spend", "cost", "amount spent", "amount spent (aud)", "ad fees"],
    "clicks": ["clicks", "link clicks"],
    "views": ["impressions", "views"],
    "sales": ["sales", "revenue", "total sales", "7 day total sales", "purchase conversion value"],
    "orders": ["orders", "purchases", "conversions", "quantity sold", "results", "7 day total orders (#)"],
}


def num(value):
    text = re.sub(r"[^0-9.\-]", "", value or "")
    try:
        return float(text)
    except ValueError:
        return 0.0


def columns(header):
    low = {h.strip().lower(): h for h in header}
    return {key: next((low[n] for n in names if n in low), None) for key, names in ALIASES.items()}


def verdict(spend, clicks, views, sales, orders, max_cost):
    if orders:
        return "keep" if spend / orders <= max_cost else "change: costs too much per sale"
    if spend >= max_cost and max_cost > 0:
        return "stop: spent a full sale's margin with no sale"
    if views >= 1000 and clicks / views < 0.003:
        return "change: few people click"
    return "wait: not enough data"


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("report", help="CSV export")
    p.add_argument("--max-cost-per-sale", type=float, required=True)
    a = p.parse_args()
    with open(a.report, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        raise SystemExit("No rows found.")
    col = columns(rows[0].keys())
    if not col["spend"]:
        raise SystemExit(f"No spend column found. Columns: {list(rows[0])}")
    print("columns used:", col)
    for r in rows:
        v = {k: (num(r[c]) if c and k != "name" else 0.0) for k, c in col.items()}
        name = r[col["name"]] if col["name"] else "(row)"
        print(f"{name} | spend {v['spend']:.2f} | orders {v['orders']:.0f} | " +
              verdict(v["spend"], v["clicks"], v["views"], v["sales"], v["orders"], a.max_cost_per_sale))


if __name__ == "__main__":
    main()
