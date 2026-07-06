#!/usr/bin/env python3
"""Build FIFO gain/loss rows after an accepted historical filing baseline."""

from __future__ import annotations

import argparse
import csv
from collections import defaultdict, deque
from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path


MONEY = Decimal("0.01")


@dataclass
class Lot:
    purchase_date: str
    source_of_money: str
    shares: Decimal
    unit_cost_usd: Decimal
    source_start_token: str


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def decimal(value: str) -> Decimal:
    return Decimal(value or "0")


def money(value: Decimal) -> str:
    return str(value.quantize(MONEY, rounding=ROUND_HALF_UP))


def date_key(value: str) -> datetime:
    return datetime.strptime(value, "%Y-%m-%d")


def build_fifo(
    buys: list[dict[str, str]],
    sales: list[dict[str, str]],
    baseline_date: str,
    output: Path,
    warnings_output: Path,
) -> None:
    lots: dict[tuple[str, str], deque[Lot]] = defaultdict(deque)
    warnings: list[str] = []
    rows: list[dict[str, str]] = []

    events: list[tuple[str, int, str, dict[str, str]]] = []
    for buy in buys:
        if buy["purchase_date"] > baseline_date:
            events.append((buy["purchase_date"], 0, "BUY", buy))
    for sale in sales:
        if sale["withdrawal_date"] > baseline_date:
            events.append((sale["withdrawal_date"], 1, "SELL", sale))

    for _, _, event_type, event in sorted(events, key=lambda item: (item[0], item[1], item[3].get("source_start_token", ""))):
        if event_type == "BUY":
            shares = decimal(event["shares"])
            amount = decimal(event["purchase_amount_usd"])
            if shares <= 0:
                warnings.append(f"Skipped non-positive buy shares at token {event['source_start_token']}")
                continue
            lots[(event["symbol"], event["source_of_money"])].append(
                Lot(
                    purchase_date=event["purchase_date"],
                    source_of_money=event["source_of_money"],
                    shares=shares,
                    unit_cost_usd=amount / shares,
                    source_start_token=event["source_start_token"],
                )
            )
            continue

        sale = event
        key = (sale["symbol"], sale["source_of_money"])
        remaining = decimal(sale["shares_sold"])
        gross = decimal(sale["gross_proceeds_usd"])
        net = decimal(sale["net_proceeds_usd"])
        fees = gross - net

        while remaining > 0:
            if not lots[key]:
                warnings.append(
                    f"Unmatched sale {sale['reference_number']} {sale['source_of_money']} "
                    f"{remaining} shares on {sale['settlement_date']}"
                )
                break

            lot = lots[key][0]
            matched = min(remaining, lot.shares)
            ratio = matched / decimal(sale["shares_sold"])
            allocated_gross = gross * ratio
            allocated_fees = fees * ratio
            acquisition_cost = lot.unit_cost_usd * matched
            gain_loss = allocated_gross - allocated_fees - acquisition_cost
            holding_days = (date_key(sale["settlement_date"]) - date_key(lot.purchase_date)).days

            rows.append(
                {
                    "tax_year": sale["tax_year"],
                    "sale_date": sale["withdrawal_date"],
                    "settlement_date": sale["settlement_date"],
                    "reference_number": sale["reference_number"],
                    "symbol": sale["symbol"],
                    "security_name": sale["security_name"],
                    "source_of_money": sale["source_of_money"],
                    "quantity": str(matched),
                    "selling_price_usd": money(allocated_gross),
                    "selling_fees_usd": money(allocated_fees),
                    "acquisition_date": lot.purchase_date,
                    "acquisition_cost_usd": money(acquisition_cost),
                    "gain_or_loss_usd": money(gain_loss),
                    "holding_days": str(holding_days),
                    "buy_source_token": lot.source_start_token,
                    "sale_source_token": sale["source_start_token"],
                    "review_notes": "EUR conversion required before Vero filing.",
                }
            )

            lot.shares -= matched
            remaining -= matched
            if lot.shares == 0:
                lots[key].popleft()

    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", newline="", encoding="utf-8") as handle:
        fieldnames = [
            "tax_year",
            "sale_date",
            "settlement_date",
            "reference_number",
            "symbol",
            "security_name",
            "source_of_money",
            "quantity",
            "selling_price_usd",
            "selling_fees_usd",
            "acquisition_date",
            "acquisition_cost_usd",
            "gain_or_loss_usd",
            "holding_days",
            "buy_source_token",
            "sale_source_token",
            "review_notes",
        ]
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    warnings_output.parent.mkdir(parents=True, exist_ok=True)
    warnings_output.write_text("\n".join(warnings) + ("\n" if warnings else ""), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Build post-baseline FIFO rows from Shareworks buys and sales.")
    parser.add_argument("--buys", required=True, type=Path)
    parser.add_argument("--sales", required=True, type=Path)
    parser.add_argument("--baseline-date", required=True, help="Accepted filing baseline date YYYY-MM-DD")
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--warnings", required=True, type=Path)
    args = parser.parse_args()

    build_fifo(read_csv(args.buys), read_csv(args.sales), args.baseline_date, args.output, args.warnings)


if __name__ == "__main__":
    main()
