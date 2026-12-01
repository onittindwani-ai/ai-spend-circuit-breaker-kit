#!/usr/bin/env python3
"""Turn one monthly AI budget into a hard limit per app, plus watch figures.

Almost every vendor lets you enter a MONTHLY hard limit (see the limit
templates). The weekly and daily numbers printed here are watch figures for
your weekly review. They are not settings you can enter, except where a vendor
screen offers a daily or weekly window.

Hard stops lag behind real spending (OpenAI, Google and Groq all say so), so a
reserve is subtracted before the limits are shared out.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from typing import Dict, List, Optional, Tuple


class BudgetError(ValueError):
    pass


def parse_apps(text: Optional[str]) -> List[Tuple[str, float]]:
    if not text:
        return [("all-apps", 1.0)]
    apps: List[Tuple[str, float]] = []
    seen = set()
    for part in text.split(","):
        part = part.strip()
        if not part:
            continue
        if ":" in part:
            name, weight_text = part.rsplit(":", 1)
        else:
            name, weight_text = part, "1"
        name = name.strip()
        if not name:
            raise BudgetError("an app has no name")
        if name in seen:
            raise BudgetError("duplicate app name: %s" % name)
        try:
            weight = float(weight_text)
        except ValueError:
            raise BudgetError("weight for %s is not a number: %s" % (name, weight_text))
        if weight <= 0:
            raise BudgetError("weight for %s must be above zero" % name)
        seen.add(name)
        apps.append((name, weight))
    if not apps:
        raise BudgetError("no apps given")
    return apps


def floor_cents(value: float) -> float:
    return math.floor(value * 100 + 1e-9) / 100


def compute(monthly: float, apps: List[Tuple[str, float]], reserve_pct: float = 10.0, days: int = 30, alert_pct: float = 70.0) -> Dict[str, object]:
    if monthly <= 0:
        raise BudgetError("the monthly budget must be above zero")
    if not (0 <= reserve_pct < 100):
        raise BudgetError("the reserve must be from 0 up to (not including) 100 percent")
    if days < 28 or days > 31:
        raise BudgetError("days in the month must be 28 to 31")
    if not (0 < alert_pct <= 100):
        raise BudgetError("the alert percent must be above 0 and at most 100")
    org_limit = floor_cents(monthly * (1 - reserve_pct / 100.0))
    total_weight = sum(w for _, w in apps)
    rows = []
    for name, weight in apps:
        share = weight / total_weight
        cap = floor_cents(org_limit * share)
        rows.append(
            {
                "app": name,
                "share_percent": round(share * 100, 1),
                "hard_limit_monthly": cap,
                "alert_at": floor_cents(cap * alert_pct / 100.0),
                "watch_weekly": floor_cents(cap / (days / 7.0)),
                "watch_daily": floor_cents(cap / days),
            }
        )
    return {
        "monthly_budget": monthly,
        "reserve_percent": reserve_pct,
        "organization_hard_limit": org_limit,
        "sum_of_app_limits": round(sum(r["hard_limit_monthly"] for r in rows), 2),
        "alert_percent": alert_pct,
        "days": days,
        "apps": rows,
    }


def render(result: Dict[str, object]) -> str:
    lines = []
    lines.append("Monthly budget you can afford to lose: $%.2f" % result["monthly_budget"])
    lines.append("Reserve for hard stop lag: %.0f percent" % result["reserve_percent"])
    lines.append("Organization hard limit (enter this on the account level screen): $%.2f" % result["organization_hard_limit"])
    lines.append("")
    header = "%-22s %7s %14s %12s %13s %12s" % ("app", "share", "hard limit/mo", "alert at", "watch/week", "watch/day")
    lines.append(header)
    lines.append("-" * len(header))
    for row in result["apps"]:
        lines.append(
            "%-22s %6.1f%% %14.2f %12.2f %13.2f %12.2f"
            % (row["app"], row["share_percent"], row["hard_limit_monthly"], row["alert_at"], row["watch_weekly"], row["watch_daily"])
        )
    lines.append("")
    lines.append("Sum of app limits: $%.2f (never above the organization limit)." % result["sum_of_app_limits"])
    lines.append("Enter the monthly figures in the limit templates. The weekly and daily columns are for your review only,")
    lines.append("unless a vendor screen offers a weekly or daily window (OpenRouter key limits and Mistral limits are examples).")
    return "\n".join(lines)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Turn one monthly AI budget into per app hard limits and watch figures. Offline.",
        epilog='Example: python3 tools/budget_math.py --monthly 200 --apps "chatbot:50,summaries:30,internal:20" --reserve 10',
    )
    parser.add_argument("--monthly", type=float, required=True, help="the most you can afford to spend on AI in a month, in US dollars")
    parser.add_argument("--apps", help='comma list of name:weight, for example "chatbot:50,summaries:30" (default: one app)')
    parser.add_argument("--reserve", type=float, default=10.0, help="percent to hold back because hard stops lag (default 10)")
    parser.add_argument("--days", type=int, default=30, help="days in the month for watch figures (default 30)")
    parser.add_argument("--alert", type=float, default=70.0, help="percent of each limit at which to alert (default 70)")
    parser.add_argument("--json", action="store_true", help="print JSON")
    return parser


def main(argv: Optional[List[str]] = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        result = compute(args.monthly, parse_apps(args.apps), args.reserve, args.days, args.alert)
    except BudgetError as error:
        sys.stderr.write("Error: %s\n" % error)
        return 2
    print(json.dumps(result, indent=2) if args.json else render(result))
    return 0


if __name__ == "__main__":
    sys.exit(main())
