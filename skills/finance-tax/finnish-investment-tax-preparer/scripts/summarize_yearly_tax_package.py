#!/usr/bin/env python3
"""Summarize yearly Shareworks-derived tax working data."""

from __future__ import annotations

import argparse
import csv
from collections import defaultdict
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path


MONEY = Decimal("0.01")


def read_csv(path: Path) -> list[dict[str, str]]:
    if not path.exists() or path.stat().st_size == 0:
        return []
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def money(value: Decimal) -> str:
    return str(value.quantize(MONEY, rounding=ROUND_HALF_UP))


def dec(value: str) -> Decimal:
    return Decimal(value or "0")


def summarize_year(work_dir: Path, year: str) -> None:
    base = work_dir / f"tax-{year}"
    fifo = read_csv(base / "03-calculations" / "post-baseline-fifo-usd.csv")
    cash = read_csv(base / "02-normalized" / "shareworks-cash-activity.csv")

    sale_rows = len(fifo)
    quantity = sum(dec(row["quantity"]) for row in fifo)
    selling_price = sum(dec(row["selling_price_usd"]) for row in fifo)
    selling_fees = sum(dec(row["selling_fees_usd"]) for row in fifo)
    acquisition_cost = sum(dec(row["acquisition_cost_usd"]) for row in fifo)
    gain_loss = sum(dec(row["gain_or_loss_usd"]) for row in fifo)

    cash_totals: dict[str, Decimal] = defaultdict(Decimal)
    for row in cash:
        cash_totals[row["activity_type"]] += dec(row["amount"])

    output = base / "04-vero-package" / "yearly-summary-usd.csv"
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", newline="", encoding="utf-8") as handle:
        fieldnames = ["tax_year", "item", "amount_usd", "review_notes"]
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerow({"tax_year": year, "item": "fifo_sale_rows", "amount_usd": str(sale_rows), "review_notes": "Count of matched FIFO rows, not number of sale events."})
        writer.writerow({"tax_year": year, "item": "fifo_quantity_sold", "amount_usd": str(quantity), "review_notes": ""})
        writer.writerow({"tax_year": year, "item": "fifo_selling_price_usd", "amount_usd": money(selling_price), "review_notes": "Convert to EUR before Vero filing."})
        writer.writerow({"tax_year": year, "item": "fifo_selling_fees_usd", "amount_usd": money(selling_fees), "review_notes": "Convert to EUR before Vero filing."})
        writer.writerow({"tax_year": year, "item": "fifo_acquisition_cost_usd", "amount_usd": money(acquisition_cost), "review_notes": "Convert to EUR before Vero filing."})
        writer.writerow({"tax_year": year, "item": "fifo_gain_or_loss_usd", "amount_usd": money(gain_loss), "review_notes": "USD-only working figure; not a Vero-ready EUR amount."})
        for item, amount in sorted(cash_totals.items()):
            writer.writerow({"tax_year": year, "item": item.lower(), "amount_usd": money(amount), "review_notes": "Foreign dividend/withholding item; convert and review for Vero."})


def main() -> None:
    parser = argparse.ArgumentParser(description="Create yearly USD summaries from parsed Shareworks data.")
    parser.add_argument("--work-dir", required=True, type=Path)
    parser.add_argument("--year", action="append", required=True)
    args = parser.parse_args()
    for year in args.year:
        summarize_year(args.work_dir, year)


if __name__ == "__main__":
    main()
