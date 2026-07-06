#!/usr/bin/env python3
"""Prepare Vero-style EUR working sheets from FIFO and cash activity files."""

from __future__ import annotations

import argparse
import csv
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path


MONEY = Decimal("0.01")


def read_csv(path: Path) -> list[dict[str, str]]:
    if not path.exists() or path.stat().st_size == 0:
        return []
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def dec(value: str) -> Decimal:
    return Decimal(value or "0")


def money(value: Decimal) -> str:
    return str(value.quantize(MONEY, rounding=ROUND_HALF_UP))


def load_rates(path: Path) -> dict[str, dict[str, str]]:
    rows = read_csv(path)
    return {row["date"]: row for row in rows if row.get("date") and row.get("usd_to_eur")}


def convert_usd(value: str, date: str, rates: dict[str, dict[str, str]]) -> tuple[str, str, str]:
    rate_row = rates.get(date)
    if not rate_row:
        return "", "", ""
    rate = dec(rate_row["usd_to_eur"])
    return money(dec(value) * rate), rate_row["usd_to_eur"], rate_row.get("source", "")


def prepare_sales(year: str, work_dir: Path, rates: dict[str, dict[str, str]]) -> None:
    fifo = read_csv(work_dir / f"tax-{year}" / "03-calculations" / "post-baseline-fifo-usd.csv")
    output = work_dir / f"tax-{year}" / "04-vero-package" / "form-9a-working-sheet-eur.csv"
    output.parent.mkdir(parents=True, exist_ok=True)

    fieldnames = [
        "tax_year",
        "account_id",
        "symbol",
        "security_name",
        "sale_date",
        "settlement_date",
        "quantity",
        "selling_price_usd",
        "sale_usd_to_eur",
        "selling_price_eur",
        "selling_fees_usd",
        "selling_fees_eur",
        "acquisition_date",
        "acquisition_cost_usd",
        "acquisition_usd_to_eur",
        "acquisition_cost_eur",
        "gain_or_loss_eur",
        "reference_number",
        "source_of_money",
        "source_rows",
        "review_notes",
    ]
    with output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for row in fifo:
            sale_eur, sale_rate, sale_source = convert_usd(row["selling_price_usd"], row["sale_date"], rates)
            fees_eur, _, _ = convert_usd(row["selling_fees_usd"], row["sale_date"], rates)
            cost_eur, acquisition_rate, acquisition_source = convert_usd(row["acquisition_cost_usd"], row["acquisition_date"], rates)
            gain = ""
            notes = []
            if sale_eur and fees_eur and cost_eur:
                gain = money(dec(sale_eur) - dec(fees_eur) - dec(cost_eur))
            else:
                notes.append("MISSING_EXCHANGE_RATE")
            if sale_source:
                notes.append(f"sale_rate_source={sale_source}")
            if acquisition_source:
                notes.append(f"acquisition_rate_source={acquisition_source}")

            writer.writerow(
                {
                    "tax_year": year,
                    "account_id": "Shareworks",
                    "symbol": row["symbol"],
                    "security_name": row["security_name"],
                    "sale_date": row["sale_date"],
                    "settlement_date": row["settlement_date"],
                    "quantity": row["quantity"],
                    "selling_price_usd": row["selling_price_usd"],
                    "sale_usd_to_eur": sale_rate,
                    "selling_price_eur": sale_eur,
                    "selling_fees_usd": row["selling_fees_usd"],
                    "selling_fees_eur": fees_eur,
                    "acquisition_date": row["acquisition_date"],
                    "acquisition_cost_usd": row["acquisition_cost_usd"],
                    "acquisition_usd_to_eur": acquisition_rate,
                    "acquisition_cost_eur": cost_eur,
                    "gain_or_loss_eur": gain,
                    "reference_number": row["reference_number"],
                    "source_of_money": row["source_of_money"],
                    "source_rows": f"buy_token={row['buy_source_token']};sale_token={row['sale_source_token']}",
                    "review_notes": "; ".join(notes),
                }
            )


def prepare_dividends(year: str, work_dir: Path, rates: dict[str, dict[str, str]]) -> None:
    cash = read_csv(work_dir / f"tax-{year}" / "02-normalized" / "shareworks-cash-activity.csv")
    output = work_dir / f"tax-{year}" / "04-vero-package" / "foreign-dividends-working-sheet-eur.csv"
    output.parent.mkdir(parents=True, exist_ok=True)

    fieldnames = [
        "tax_year",
        "payment_date",
        "source_of_money",
        "gross_dividend_usd",
        "foreign_tax_withheld_usd",
        "usd_to_eur",
        "gross_dividend_eur",
        "foreign_tax_withheld_eur",
        "rate_source",
        "source_rows",
        "review_notes",
    ]
    dividend_by_key: dict[tuple[str, str], dict[str, Decimal | list[str]]] = {}
    for row in cash:
        key = (row["activity_date"], row["source_of_money"])
        target = dividend_by_key.setdefault(key, {"dividend": Decimal("0"), "withheld": Decimal("0"), "tokens": []})
        if row["activity_type"] == "DIVIDEND":
            target["dividend"] += dec(row["amount"])
        elif "WITHHOLDING" in row["activity_type"]:
            target["withheld"] += abs(dec(row["amount"]))
        target["tokens"].append(row["source_start_token"])

    with output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for (payment_date, source), values in sorted(dividend_by_key.items()):
            gross_usd = money(values["dividend"])
            withheld_usd = money(values["withheld"])
            gross_eur, rate, source_name = convert_usd(gross_usd, payment_date, rates)
            withheld_eur, _, _ = convert_usd(withheld_usd, payment_date, rates)
            notes = "" if rate else "MISSING_EXCHANGE_RATE"
            writer.writerow(
                {
                    "tax_year": year,
                    "payment_date": payment_date,
                    "source_of_money": source,
                    "gross_dividend_usd": gross_usd,
                    "foreign_tax_withheld_usd": withheld_usd,
                    "usd_to_eur": rate,
                    "gross_dividend_eur": gross_eur,
                    "foreign_tax_withheld_eur": withheld_eur,
                    "rate_source": source_name,
                    "source_rows": ";".join(values["tokens"]),
                    "review_notes": notes,
                }
            )


def main() -> None:
    parser = argparse.ArgumentParser(description="Prepare Vero-style EUR working sheets.")
    parser.add_argument("--work-dir", required=True, type=Path)
    parser.add_argument("--rates", required=True, type=Path)
    parser.add_argument("--year", action="append", required=True)
    args = parser.parse_args()

    rates = load_rates(args.rates)
    for year in args.year:
        prepare_sales(year, args.work_dir, rates)
        prepare_dividends(year, args.work_dir, rates)


if __name__ == "__main__":
    main()
