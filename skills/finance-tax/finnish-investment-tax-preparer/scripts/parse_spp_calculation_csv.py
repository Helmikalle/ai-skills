#!/usr/bin/env python3
"""Parse the user's older SPP_Laskelmat-style calculation CSV into structured rows."""

from __future__ import annotations

import argparse
import csv
from datetime import date, timedelta
from decimal import Decimal, InvalidOperation
from pathlib import Path


def excel_date(value: str) -> str:
    if not value.strip():
        return ""
    return (date(1899, 12, 30) + timedelta(days=float(value))).isoformat()


def is_excel_date_number(value: str) -> bool:
    try:
        float(value.strip())
    except ValueError:
        return False
    return True


def is_decimal(value: str) -> bool:
    try:
        Decimal(value.strip())
    except InvalidOperation:
        return False
    return True


def decimal_or_blank(value: str) -> str:
    text = value.strip()
    if not text:
        return ""
    try:
        return str(Decimal(text))
    except InvalidOperation:
        return text


def parse(input_path: Path, output_path: Path) -> None:
    with input_path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.reader(handle))

    if len(rows) < 3:
        raise ValueError(f"Expected at least 3 rows in {input_path}")

    metadata = rows[0]
    sale_label = metadata[14] if len(metadata) > 14 else ""
    sale_price_usd = decimal_or_blank(metadata[15] if len(metadata) > 15 else "")
    sale_date = excel_date(metadata[16] if len(metadata) > 16 else "")
    sale_fx_usd_eur = decimal_or_blank(metadata[23] if len(metadata) > 23 else "")
    tax_year = sale_date[:4] if sale_date else ""

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", newline="", encoding="utf-8") as handle:
        fieldnames = [
            "tax_year",
            "sale_date",
            "sale_label",
            "sale_price_usd",
            "sale_fx_usd_eur",
            "acquisition_date",
            "own_investment_eur",
            "employer_investment_eur",
            "total_investment_eur",
            "unit_acquisition_cost_eur",
            "total_acquisition_value_usd",
            "unit_acquisition_cost_usd",
            "own_shares",
            "employer_shares",
            "total_shares",
            "sale_value_usd",
            "difference_usd",
            "sale_value_eur",
            "gain_loss_eur_after_fx",
            "purchase_date_fx_usd_eur",
            "source_file",
            "source_row",
        ]
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()

        for row_number, row in enumerate(rows[2:], start=3):
            if not row or not row[0].strip():
                continue
            if not is_excel_date_number(row[0]):
                continue
            if len(row) <= 9 or not is_decimal(row[9]):
                continue
            writer.writerow(
                {
                    "tax_year": tax_year,
                    "sale_date": sale_date,
                    "sale_label": sale_label,
                    "sale_price_usd": sale_price_usd,
                    "sale_fx_usd_eur": sale_fx_usd_eur,
                    "acquisition_date": excel_date(row[0]),
                    "own_investment_eur": decimal_or_blank(row[1] if len(row) > 1 else ""),
                    "employer_investment_eur": decimal_or_blank(row[2] if len(row) > 2 else ""),
                    "total_investment_eur": decimal_or_blank(row[3] if len(row) > 3 else ""),
                    "unit_acquisition_cost_eur": decimal_or_blank(row[4] if len(row) > 4 else ""),
                    "total_acquisition_value_usd": decimal_or_blank(row[5] if len(row) > 5 else ""),
                    "unit_acquisition_cost_usd": decimal_or_blank(row[6] if len(row) > 6 else ""),
                    "own_shares": decimal_or_blank(row[7] if len(row) > 7 else ""),
                    "employer_shares": decimal_or_blank(row[8] if len(row) > 8 else ""),
                    "total_shares": decimal_or_blank(row[9] if len(row) > 9 else ""),
                    "sale_value_usd": decimal_or_blank(row[10] if len(row) > 10 else ""),
                    "difference_usd": decimal_or_blank(row[11] if len(row) > 11 else ""),
                    "sale_value_eur": decimal_or_blank(row[13] if len(row) > 13 else ""),
                    "gain_loss_eur_after_fx": decimal_or_blank(row[14] if len(row) > 14 else ""),
                    "purchase_date_fx_usd_eur": decimal_or_blank(row[22] if len(row) > 22 else ""),
                    "source_file": input_path.name,
                    "source_row": str(row_number),
                }
            )


def main() -> None:
    parser = argparse.ArgumentParser(description="Parse an SPP_Laskelmat-style CSV export.")
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    parse(args.input, args.output)


if __name__ == "__main__":
    main()
