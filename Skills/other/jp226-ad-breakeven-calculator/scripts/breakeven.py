"""Break-even ad figures for any platform. Author: JP226Prints. v1.00"""
import argparse


def calc(price, cost, fees_pct=0.0, fee_fixed=0.0, gst=0.0, conv=0.02, keep=0.0):
    net = price / (1 + gst / 100)
    margin = net - cost - fee_fixed - price * fees_pct / 100
    allow = max(margin - keep, 0)
    return {
        "margin_before_ads": round(margin, 2),
        "max_ad_cost_per_sale": round(allow, 2),
        "break_even_acos_pct": round(allow / price * 100, 1),
        "break_even_roas": round(price / allow, 2) if allow else None,
        "max_cost_per_click": round(allow * conv, 2),
        "max_percent_ad_rate": round(allow / price * 100, 1),
    }


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--price", type=float, required=True, help="price the buyer pays, incl GST")
    p.add_argument("--cost", type=float, required=True, help="product, packaging and postage you pay, ex GST")
    p.add_argument("--fees-pct", type=float, default=0.0)
    p.add_argument("--fee-fixed", type=float, default=0.0)
    p.add_argument("--gst", type=float, default=0.0, help="GST percent in the price, 10 if registered in Australia")
    p.add_argument("--conv", type=float, default=0.02, help="sales per click")
    p.add_argument("--keep", type=float, default=0.0, help="profit to keep per sale")
    for k, v in calc(**{k: v for k, v in vars(p.parse_args()).items()}).items():
        print(f"{k}: {v}")
