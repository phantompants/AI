"""Break-even figures for Amazon book ads. Author: JP226Prints. v1.00"""
import argparse

# Paperback list price (ex tax) at or above which KDP pays 60%, otherwise 50%.
THRESHOLD = {"au": 13.99, "us": 9.99, "uk": 7.99, "ca": 13.99}


def calc(fmt, market, price, print_cost=0.0, royalty=None, extra=0.0, budget=5.0, conv=0.10, bid=None):
    if royalty is None:
        if fmt != "paperback":
            raise ValueError("for ebooks give --royalty (per sale, from KDP)")
        rate = 0.60 if price >= THRESHOLD[market] else 0.50
        royalty = price * rate - print_cost
    earn = royalty + extra
    be_bid = max(earn * conv, 0)
    use_bid = bid if bid else be_bid
    clicks = budget / use_bid if use_bid > 0 else 0
    return {
        "royalty_per_sale": round(royalty, 2),
        "break_even_acos_pct": round(max(earn, 0) / price * 100, 1),
        "break_even_bid": round(be_bid, 2),
        "clicks_per_day": round(clicks, 1),
        "sales_per_week_at_assumed_rate": round(clicks * 7 * conv, 1),
    }


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--format", choices=["paperback", "ebook"], required=True)
    p.add_argument("--market", choices=list(THRESHOLD), default="au")
    p.add_argument("--price", type=float, required=True, help="list price excluding GST/VAT")
    p.add_argument("--print-cost", type=float, default=0.0)
    p.add_argument("--royalty", type=float, help="royalty per sale, overrides the formula")
    p.add_argument("--extra", type=float, default=0.0, help="extra earnings per sale, e.g. page reads")
    p.add_argument("--budget", type=float, default=5.0)
    p.add_argument("--conv", type=float, default=0.10, help="sales per click (assumption)")
    p.add_argument("--bid", type=float)
    a = p.parse_args()
    for k, v in calc(a.format, a.market, a.price, a.print_cost, a.royalty, a.extra, a.budget, a.conv, a.bid).items():
        print(f"{k}: {v}")
