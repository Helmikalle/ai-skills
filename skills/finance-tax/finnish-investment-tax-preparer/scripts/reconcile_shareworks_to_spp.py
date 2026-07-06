#!/usr/bin/env python3
"""Reconcile parsed Shareworks sales against older SPP calculation rows."""

from __future__ import annotations

import argparse
import csv
from collections import defaultdict
from decimal import Decimal
from pathlib import Path


def read_csv(path: Path) -> list[dict[str, str]]:
    if not path.exists() or path.stat().st_size == 0:
        return []
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def decimal(value: str) -> Decimal:
    return Decimal(value or "0")


def summarize_shareworks(rows: list[dict[str, str]], date_field: str) -> dict[tuple[str, str], dict[str, Decimal | int]]:
    summary: dict[tuple[str, str], dict[str, Decimal | int]] = defaultdict(
        lambda: {"rows": 0, "shares": Decimal("0"), "gross_usd": Decimal("0"), "net_usd": Decimal("0")}
    )
    for row in rows:
        key = (row["tax_year"], row[date_field])
        summary[key]["rows"] += 1
        summary[key]["shares"] += decimal(row["shares_sold"])
        summary[key]["gross_usd"] += decimal(row["gross_proceeds_usd"])
        summary[key]["net_usd"] += decimal(row["net_proceeds_usd"])
    return summary


def summarize_spp(rows: list[dict[str, str]]) -> dict[tuple[str, str], dict[str, Decimal | int]]:
    summary: dict[tuple[str, str], dict[str, Decimal | int]] = defaultdict(
        lambda: {"rows": 0, "shares": Decimal("0"), "sale_value_eur": Decimal("0")}
    )
    for row in rows:
        key = (row["tax_year"], row["sale_date"])
        summary[key]["rows"] += 1
        summary[key]["shares"] += decimal(row["total_shares"])
        summary[key]["sale_value_eur"] += decimal(row["sale_value_eur"])
    return summary


def main() -> None:
    parser = argparse.ArgumentParser(description="Reconcile Shareworks sales with SPP calculation rows.")
    parser.add_argument("--shareworks-sales", required=True, type=Path)
    parser.add_argument("--spp", action="append", type=Path, default=[], help="SPP structured CSV; repeatable.")
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    shareworks_settlement = summarize_shareworks(read_csv(args.shareworks_sales), "settlement_date")
    shareworks_withdrawal = summarize_shareworks(read_csv(args.shareworks_sales), "withdrawal_date")
    spp_rows: list[dict[str, str]] = []
    for path in args.spp:
        spp_rows.extend(read_csv(path))
    spp = summarize_spp(spp_rows)

    keys = sorted(set(shareworks_settlement) | set(shareworks_withdrawal) | set(spp))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", newline="", encoding="utf-8") as handle:
        fieldnames = [
            "tax_year",
            "date",
            "shareworks_rows",
            "shareworks_shares",
            "shareworks_gross_usd",
            "shareworks_net_usd",
            "shareworks_date_basis",
            "spp_rows",
            "spp_shares",
            "spp_sale_value_eur",
            "share_difference",
            "status",
            "review_notes",
        ]
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for key in keys:
            sw = shareworks_settlement.get(key)
            date_basis = "settlement_date"
            if sw is None and key in shareworks_withdrawal:
                sw = shareworks_withdrawal[key]
                date_basis = "withdrawal_date"
            if sw is None:
                sw = {"rows": 0, "shares": Decimal("0"), "gross_usd": Decimal("0"), "net_usd": Decimal("0")}
                date_basis = ""
            old = spp.get(key, {"rows": 0, "shares": Decimal("0"), "sale_value_eur": Decimal("0")})
            difference = Decimal(str(sw["shares"])) - Decimal(str(old["shares"]))
            if sw["rows"] and old["rows"] and abs(difference) < Decimal("0.0001"):
                status = "MATCH_BY_DATE_AND_SHARES"
            elif sw["rows"] and not old["rows"]:
                status = "ONLY_IN_SHAREWORKS"
            elif old["rows"] and not sw["rows"]:
                status = "ONLY_IN_SPP"
            else:
                status = "REVIEW_DIFFERENCE"

            writer.writerow(
                {
                    "tax_year": key[0],
                    "date": key[1],
                    "shareworks_rows": sw["rows"],
                    "shareworks_shares": sw["shares"],
                    "shareworks_gross_usd": sw["gross_usd"],
                    "shareworks_net_usd": sw["net_usd"],
                    "shareworks_date_basis": date_basis,
                    "spp_rows": old["rows"],
                    "spp_shares": old["shares"],
                    "spp_sale_value_eur": old["sale_value_eur"],
                    "share_difference": difference,
                    "status": status,
                    "review_notes": "",
                }
            )


if __name__ == "__main__":
    main()
