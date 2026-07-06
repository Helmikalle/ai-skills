#!/usr/bin/env python3
"""Fill a USD-to-EUR rate table from ECB historical reference rates."""

from __future__ import annotations

import argparse
import csv
import io
import urllib.request
import zipfile
from datetime import date, datetime, timedelta
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path


ECB_HIST_ZIP = "https://www.ecb.europa.eu/stats/eurofxref/eurofxref-hist.zip"
RATE = Decimal("0.000001")


def parse_date(value: str) -> date:
    return datetime.strptime(value, "%Y-%m-%d").date()


def load_required_rows(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def fetch_ecb_usd_rates() -> dict[date, Decimal]:
    with urllib.request.urlopen(ECB_HIST_ZIP, timeout=30) as response:
        payload = response.read()

    with zipfile.ZipFile(io.BytesIO(payload)) as archive:
        csv_name = next(name for name in archive.namelist() if name.endswith(".csv"))
        with archive.open(csv_name) as handle:
            text = io.TextIOWrapper(handle, encoding="utf-8-sig")
            rows = csv.DictReader(text)
            rates: dict[date, Decimal] = {}
            for row in rows:
                usd_per_eur = row.get("USD", "").strip()
                if not usd_per_eur:
                    continue
                rates[parse_date(row["Date"])] = Decimal(usd_per_eur)
            return rates


def find_rate(required_date: date, ecb_rates: dict[date, Decimal]) -> tuple[date, Decimal]:
    current = required_date
    oldest = min(ecb_rates)
    while current >= oldest:
        if current in ecb_rates:
            usd_per_eur = ecb_rates[current]
            return current, (Decimal("1") / usd_per_eur).quantize(RATE, rounding=ROUND_HALF_UP)
        current -= timedelta(days=1)
    raise ValueError(f"No ECB USD rate available for {required_date}")


def fill_rates(input_path: Path, output_path: Path) -> None:
    required_rows = load_required_rows(input_path)
    ecb_rates = fetch_ecb_usd_rates()

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", newline="", encoding="utf-8") as handle:
        fieldnames = ["date", "usd_to_eur", "source", "notes"]
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for row in required_rows:
            required_date = parse_date(row["date"])
            rate_date, usd_to_eur = find_rate(required_date, ecb_rates)
            if rate_date == required_date:
                notes = "ECB euro foreign exchange reference rate for the same date"
            else:
                notes = f"ECB previous available rate from {rate_date.isoformat()} because {required_date.isoformat()} has no ECB rate"
            writer.writerow(
                {
                    "date": row["date"],
                    "usd_to_eur": str(usd_to_eur),
                    "source": "ECB euro foreign exchange reference rates",
                    "notes": notes,
                }
            )


def main() -> None:
    parser = argparse.ArgumentParser(description="Fill required USD/EUR dates from ECB historical reference rates.")
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    fill_rates(args.input, args.output)


if __name__ == "__main__":
    main()
