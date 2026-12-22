"""
Read a Meta Ads Manager export (CSV or Excel) when a lead's account is not
connected to the GK App yet. Adapted from the meta-ads-auditor plugin's
metrics_calculator.py.

Changes from the original: no currency symbol is printed (the export's own
currency applies, never convert), a bare "Clicks" or "CTR" column is left
unmapped because Meta uses it for all-clicks in some exports and link clicks
in others, and every ratio is worked out from sums, never averaged.

Reach is not additive: frequency appears only where a group is one export row.

Usage: python3 -I meta_export.py <export.csv|xlsx> [campaign|ad_set|ad]
"""
import sys
from pathlib import Path

import pandas as pd

MAP = {
    "amount spent": "spend", "spend": "spend",
    "link clicks": "link_clicks", "clicks (all)": "clicks_all",
    "purchase conversion value": "revenue", "website purchase conversion value": "revenue",
    "purchases": "purchases", "website purchases": "purchases",
    "impressions": "impressions", "reach": "reach",
    "landing page views": "lpv", "website landing page views": "lpv",
    "3-second video views": "v3s", "thruplays": "thruplays", "thruplay": "thruplays",
    "adds to cart": "atc", "add to cart": "atc", "website adds to cart": "atc",
    "initiate checkout": "ic", "initiates checkout": "ic", "checkouts initiated": "ic",
    "website checkouts initiated": "ic",
    "campaign name": "campaign", "ad set name": "ad_set", "ad name": "ad",
    "reporting starts": "start", "reporting ends": "end", "currency": "currency",
}
SUMS = ["rows", "video_impressions", "spend", "impressions", "reach", "link_clicks", "clicks_all", "lpv", "revenue",
        "purchases", "v3s", "thruplays", "atc", "ic"]


def add_helpers(df):
    # Hook rate counts only rows with video views, so image ads don't drag it down.
    # Reach can't be added across rows, so frequency is only shown for a single row.
    df["video_impressions"] = df["impressions"].where(df.get("v3s", 0) > 0, 0) if "impressions" in df else 0
    df["rows"] = 1
    return df


def load(path):
    p = Path(path)
    df = pd.read_csv(p) if p.suffix.lower() == ".csv" else pd.read_excel(p)
    df.columns = [MAP.get(c.strip().split(" (")[0].lower() if c.strip().lower() not in MAP else c.strip().lower(), c) for c in df.columns]
    for c in SUMS:
        if c in df and c not in ("rows", "video_impressions"):
            df[c] = pd.to_numeric(df[c], errors="coerce").fillna(0)
    return add_helpers(df)


def ratios(t):
    def div(a, b, k=1):
        return t[a] / t[b] * k if a in t and b in t and t[b] else None
    return {
        "roas": div("revenue", "spend"), "cpa": div("spend", "purchases"),
        "cpm": div("spend", "impressions", 1000), "link_ctr_%": div("link_clicks", "impressions", 100),
        "cost_per_link_click": div("spend", "link_clicks"),
        "lpv_per_link_click_%": div("lpv", "link_clicks", 100),
        "atc_rate_%": div("atc", "link_clicks", 100), "checkout_rate_%": div("ic", "atc", 100),
        "purchase_rate_%": div("purchases", "ic", 100), "cost_per_atc": div("spend", "atc"),
        "hook_rate_%": div("v3s", "video_impressions", 100), "hold_rate_%": div("thruplays", "v3s", 100),
        "frequency": div("impressions", "reach") if t.get("rows", 1) == 1 else None,
    }


def flags(t):
    out = []
    if t.get("spend", 0) > 0 and t.get("purchases", 0) == 0:
        out.append("spend with no purchases: check the pixel")
    if t.get("revenue", 0) > 0 and t.get("purchases", 0) == 0:
        out.append("revenue with no purchase count")
    if t.get("purchases", 0) > 0 and t.get("revenue", 0) == 0:
        out.append("purchases with no value")
    if t.get("ic", 0) and t.get("purchases", 0) > t["ic"]:
        out.append("more purchases than checkouts: checkout event not firing")
    if t.get("link_clicks", 0) and t.get("purchases", 0) / t["link_clicks"] > 0.15:
        out.append("purchases above 15% of link clicks: check for double counting or warm audiences")
    return out


def main():
    df = load(sys.argv[1])
    level = sys.argv[2] if len(sys.argv) > 2 else "campaign"
    cols = [c for c in SUMS if c in df]
    total = df[cols].sum().to_dict()
    print("Columns not recognised:", [c for c in df.columns if c not in MAP.values() and c not in ("rows", "video_impressions")])
    print("TOTAL", {k: round(v, 2) for k, v in total.items()})
    print("RATIOS", {k: round(v, 2) for k, v in ratios(total).items() if v is not None})
    print("FLAGS", flags(total))
    if level in df:
        g = df.groupby(level)[cols].sum()
        rows = [{level: i, **{k: round(v, 2) for k, v in r.items()},
                 **{k: round(v, 2) for k, v in ratios(r.to_dict()).items() if v is not None}}
                for i, r in g.iterrows()]
        print(pd.DataFrame(rows).sort_values("spend", ascending=False).to_string(index=False))
        for i, r in g.iterrows():
            f = flags(r.to_dict())
            if f:
                print("FLAG", i, f)
        if level == "ad_set" and "ad" in df:
            print(df.groupby("ad_set")["ad"].nunique().rename("ads").to_string())


if __name__ == "__main__":
    main()
