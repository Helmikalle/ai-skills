#!/usr/bin/env python3
"""Calculate FIFO gain/loss rows from normalized investment transactions."""

from __future__ import annotations

import argparse
import csv
from collections import defaultdict, deque
from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path


MONEY = Decimal("0.01")


@dataclass
class Lot:
    transaction_id: str
    trade_date: date
    quantity: Decimal
    unit_cost: Decimal
    currency: str
    source_row: str


def parse_decimal(value: str | None) -> Decimal:
    if value is None or value.strip() == "":
        return Decimal("0")
    cleaned = value.strip().replace(" ", "").replace(",", "")
    try:
        return Decimal(cleaned)
    except InvalidOperation as exc:
        raise ValueError(f"Invalid decimal value: {value!r}") from exc


def parse_date(value: str | None) -> date:
    if value is None or value.strip() == "":
        raise ValueError("Missing required date")
    text = value.strip()
    for fmt in ("%Y-%m-%d", "%d.%m.%Y", "%d/%m/%Y", "%m/%d/%Y"):
        try:
            return datetime.strptime(text, fmt).date()
        except ValueError:
            pass
    raise ValueError(f"Unsupported date format: {value!r}")


def money(value: Decimal) -> str:
    return str(value.quantize(MONEY, rounding=ROUND_HALF_UP))


def transaction_amount(row: dict[str, str], quantity: Decimal) -> Decimal:
    gross = parse_decimal(row.get("gross_amount"))
    if gross:
        return gross
    price = parse_decimal(row.get("price"))
    return price * quantity


def calculate(input_path: Path, output_path: Path) -> None:
    lots: dict[tuple[str, str], deque[Lot]] = defaultdict(deque)
    output_rows: list[dict[str, str]] = []
    warnings: list[str] = []

    with input_path.open(newline="", encoding="utf-8-sig") as handle:
        rows = list(csv.DictReader(handle))

    rows.sort(key=lambda row: (parse_date(row.get("trade_date")), row.get("source_row", "")))

    for row in rows:
        tx_type = (row.get("type") or "").strip().upper()
        if tx_type not in {"BUY", "SELL"}:
            continue

        account_id = (row.get("account_id") or "").strip()
        symbol = (row.get("symbol") or "").strip()
        key = (account_id, symbol)
        tx_id = (row.get("transaction_id") or row.get("source_row") or "").strip()
        trade_date = parse_date(row.get("trade_date"))
        quantity = parse_decimal(row.get("quantity"))
        fees = parse_decimal(row.get("fees"))
        currency = (row.get("currency") or "").strip()
        source_row = (row.get("source_row") or "").strip()

        if quantity <= 0:
            warnings.append(f"{tx_id}: skipped non-positive quantity {quantity}")
            continue

        amount = transaction_amount(row, quantity)

        if tx_type == "BUY":
            unit_cost = (amount + fees) / quantity
            lots[key].append(Lot(tx_id, trade_date, quantity, unit_cost, currency, source_row))
            continue

        remaining = quantity
        gross_proceeds_total = amount

        while remaining > 0:
            if not lots[key]:
                warnings.append(f"{tx_id}: unmatched sell quantity {remaining} for {account_id}/{symbol}")
                break

            lot = lots[key][0]
            matched = min(remaining, lot.quantity)
            gross_proceeds = gross_proceeds_total * (matched / quantity)
            allocated_fees = fees * (matched / quantity)
            cost = lot.unit_cost * matched
            gain = gross_proceeds - allocated_fees - cost
            holding_days = (trade_date - lot.trade_date).days
            deemed_rate = Decimal("0.40") if holding_days >= 3650 else Decimal("0.20")
            deemed_cost = gross_proceeds * deemed_rate

            output_rows.append(
                {
                    "account_id": account_id,
                    "symbol": symbol,
                    "security_name": row.get("security_name", ""),
                    "sell_transaction_id": tx_id,
                    "buy_transaction_id": lot.transaction_id,
                    "sale_date": trade_date.isoformat(),
                    "acquisition_date": lot.trade_date.isoformat(),
                    "quantity": str(matched),
                    "currency": currency or lot.currency,
                    "selling_price": money(gross_proceeds),
                    "selling_fees": money(allocated_fees),
                    "actual_acquisition_cost": money(cost),
                    "actual_gain_or_loss": money(gain),
                    "holding_days": str(holding_days),
                    "deemed_acquisition_cost": money(deemed_cost),
                    "source_rows": f"{lot.source_row};{source_row}".strip(";"),
                    "review_notes": "",
                }
            )

            lot.quantity -= matched
            remaining -= matched
            if lot.quantity == 0:
                lots[key].popleft()

    with output_path.open("w", newline="", encoding="utf-8") as handle:
        fieldnames = [
            "account_id",
            "symbol",
            "security_name",
            "sell_transaction_id",
            "buy_transaction_id",
            "sale_date",
            "acquisition_date",
            "quantity",
            "currency",
            "selling_price",
            "selling_fees",
            "actual_acquisition_cost",
            "actual_gain_or_loss",
            "holding_days",
            "deemed_acquisition_cost",
            "source_rows",
            "review_notes",
        ]
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(output_rows)

    if warnings:
        warning_path = output_path.with_suffix(".warnings.txt")
        warning_path.write_text("\n".join(warnings) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Calculate FIFO gains/losses from normalized transactions.")
    parser.add_argument("--input", required=True, type=Path, help="Normalized transactions CSV")
    parser.add_argument("--output", required=True, type=Path, help="Output FIFO gains CSV")
    args = parser.parse_args()
    calculate(args.input, args.output)


if __name__ == "__main__":
    main()
