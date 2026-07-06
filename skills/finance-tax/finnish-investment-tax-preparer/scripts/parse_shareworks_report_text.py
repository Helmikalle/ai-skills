#!/usr/bin/env python3
"""Parse extracted Shareworks report text into structured CSV files."""

from __future__ import annotations

import argparse
import csv
import re
from datetime import datetime
from decimal import Decimal, InvalidOperation
from pathlib import Path


MONTHS = {
    "January": "Jan",
    "February": "Feb",
    "March": "Mar",
    "April": "Apr",
    "May": "May",
    "June": "Jun",
    "July": "Jul",
    "August": "Aug",
    "September": "Sep",
    "October": "Oct",
    "November": "Nov",
    "December": "Dec",
}


def normalize_tokens(lines: list[str]) -> list[str]:
    tokens = [line.strip() for line in lines if line.strip()]
    merged: list[str] = []
    index = 0
    while index < len(tokens):
        token = tokens[index]
        if (
            index + 1 < len(tokens)
            and re.fullmatch(r"\d", token)
            and re.fullmatch(r"\d-[A-Z][a-z]{2}-\d{4}", tokens[index + 1])
        ):
            merged.append(token + tokens[index + 1])
            index += 2
            continue
        if (
            token.startswith("$")
            and index + 1 < len(tokens)
            and re.fullmatch(r"\d[\d,]*\.\d+", tokens[index + 1])
            and "." not in token
        ):
            merged.append(token + tokens[index + 1])
            index += 2
            continue
        if (
            token.startswith("$")
            and index + 1 < len(tokens)
            and re.fullmatch(r"\$-?\d[\d,]*\.\d", token)
            and re.fullmatch(r"\d", tokens[index + 1])
        ):
            merged.append(token + tokens[index + 1])
            index += 2
            continue
        if (
            re.fullmatch(r"-?\d+\.\d{1,5}", token)
            and index + 1 < len(tokens)
            and re.fullmatch(r"\d{2,}", tokens[index + 1])
            and Decimal(token) < Decimal("20")
        ):
            merged.append(token + tokens[index + 1])
            index += 2
            continue
        merged.append(token)
        index += 1
    return merged


def parse_money(token: str) -> str:
    cleaned = token.replace("$", "").replace(",", "")
    try:
        return str(Decimal(cleaned))
    except InvalidOperation:
        return ""


def parse_number(token: str) -> str:
    try:
        return str(Decimal(token.replace(",", "")))
    except InvalidOperation:
        return ""


def parse_withdrawal_date(tokens: list[str], start: int) -> str:
    if start + 3 >= len(tokens) or tokens[start] != "Withdrawal" or tokens[start + 1] != "on":
        return ""
    month = tokens[start + 2]
    day = tokens[start + 3].rstrip(",")
    year = tokens[start + 4] if start + 4 < len(tokens) else ""
    if month not in MONTHS:
        return ""
    return datetime.strptime(f"{day}-{MONTHS[month]}-{year}", "%d-%b-%Y").date().isoformat()


def parse_short_date(token: str) -> str:
    try:
        return datetime.strptime(token, "%d-%b-%Y").date().isoformat()
    except ValueError:
        return ""


def find_after(tokens: list[str], start: int, pattern: list[str], limit: int) -> int:
    for index in range(start, min(limit, len(tokens) - len(pattern) + 1)):
        if tokens[index : index + len(pattern)] == pattern:
            return index + len(pattern)
    return -1


def previous_money(tokens: list[str], before: int) -> str:
    for index in range(before - 1, max(-1, before - 8), -1):
        if tokens[index].startswith("$"):
            return parse_money(tokens[index])
    return ""


def account_plan_from_block(block: list[str]) -> str:
    for index, token in enumerate(block):
        if token == "Account" and index > 0 and block[index - 1] in {"Finland", "International"}:
            return block[index - 1]
    return ""


def parse_sales(tokens: list[str]) -> list[dict[str, str]]:
    sales: list[dict[str, str]] = []
    starts = [i for i in range(len(tokens) - 1) if tokens[i] == "Withdrawal" and tokens[i + 1] == "on"]

    for idx, start in enumerate(starts):
        end = starts[idx + 1] if idx + 1 < len(starts) else len(tokens)
        block = tokens[start:end]
        absolute_end = end
        withdrawal_date = parse_withdrawal_date(tokens, start)

        reference = ""
        for token in block:
            if re.fullmatch(r"WRC[A-Z0-9-]+", token):
                reference = token
                break

        plan_pos = find_after(tokens, start, ["Plan:"], absolute_end)
        settlement_date = parse_short_date(tokens[plan_pos]) if plan_pos != -1 and plan_pos < absolute_end else ""

        fund_pos = find_after(tokens, start, ["Fund"], absolute_end)
        market_price = ""
        if fund_pos != -1:
            for token in tokens[fund_pos:absolute_end]:
                if token.startswith("$"):
                    market_price = parse_money(token)
                    break

        unit_pos = find_after(tokens, start, ["Unit:"], absolute_end)
        source_of_money = tokens[unit_pos] if unit_pos != -1 and unit_pos < absolute_end else ""

        shares = ""
        sold_pos = find_after(tokens, start, ["Shares", "Sold:"], absolute_end)
        if sold_pos != -1:
            shares = parse_number(tokens[sold_pos - 3] if sold_pos >= 3 else "")
            if not shares:
                shares = parse_number(tokens[sold_pos - 1] if sold_pos >= 1 else "")

        gross_pos = find_after(tokens, start, ["Gross", "Proceeds"], absolute_end)
        gross_proceeds = previous_money(tokens, gross_pos - 2) if gross_pos != -1 else ""

        net_pos = find_after(tokens, start, ["oceeds:"], absolute_end)
        net_proceeds = ""
        if net_pos != -1 and net_pos < absolute_end and tokens[net_pos].startswith("$"):
            net_proceeds = parse_money(tokens[net_pos])

        if settlement_date and source_of_money and shares and gross_proceeds:
            sales.append(
                {
                    "tax_year": settlement_date[:4],
                    "withdrawal_date": withdrawal_date,
                    "settlement_date": settlement_date,
                    "reference_number": reference,
                    "account_plan": account_plan_from_block(block),
                    "symbol": "GIB",
                    "security_name": "CGI Inc",
                    "market_price_usd": market_price,
                    "source_of_money": source_of_money,
                    "shares_sold": shares,
                    "gross_proceeds_usd": gross_proceeds,
                    "net_proceeds_usd": net_proceeds,
                    "source_start_token": str(start + 1),
                    "review_notes": "",
                }
            )

    return sales


def parse_buys(tokens: list[str]) -> list[dict[str, str]]:
    buys: list[dict[str, str]] = []

    for index in range(2, len(tokens) - 3):
        if tokens[index : index + 3] != ["Y", "ou", "bought"]:
            continue

        purchase_date = parse_short_date(tokens[index + 3])
        source_of_money = tokens[index - 1]
        if not purchase_date or source_of_money not in {"Employee", "Employer"}:
            continue

        window = tokens[max(0, index - 10) : index - 1]
        values = [token for token in window if token != "USD"]
        money_values = [parse_money(token) for token in values if token.startswith("$")]
        number_values = [parse_number(token) for token in values if not token.startswith("$")]
        money_values = [value for value in money_values if value]
        number_values = [value for value in number_values if value]

        if len(money_values) < 3 or not number_values:
            continue

        buy_amount = money_values[-3]
        market_price = money_values[-2]
        cash_amount = money_values[-1]
        shares = number_values[-1]

        if Decimal(shares) <= 0:
            continue

        buys.append(
            {
                "tax_year": purchase_date[:4],
                "purchase_date": purchase_date,
                "account_plan": "",
                "symbol": "GIB",
                "security_name": "CGI Inc",
                "source_of_money": source_of_money,
                "shares": shares,
                "market_price_usd": market_price,
                "purchase_amount_usd": buy_amount,
                "cash_amount_usd": cash_amount,
                "source_start_token": str(index + 1),
                "review_notes": "",
            }
        )

    return buys


def parse_cash_activity(tokens: list[str]) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []

    for index in range(4, len(tokens) - 4):
        source = tokens[index - 1]
        if source not in {"Employee", "Employer"}:
            continue

        amount = ""
        currency = ""
        if tokens[index - 2] == "USD" and tokens[index - 3].startswith("$"):
            amount = parse_money(tokens[index - 3])
            currency = "USD"
        if not amount:
            continue

        if tokens[index] == "Dividend" and index + 2 < len(tokens):
            activity_date = parse_short_date(tokens[index + 2])
            if activity_date:
                rows.append(
                    {
                        "tax_year": activity_date[:4],
                        "activity_date": activity_date,
                        "activity_type": "DIVIDEND",
                        "source_of_money": source,
                        "amount": amount,
                        "currency": currency,
                        "source_start_token": str(index + 1),
                        "review_notes": "",
                    }
                )

        if tokens[index : index + 3] == ["Income", "W", "ithholding"]:
            activity_date = parse_short_date(tokens[index + 3])
            if activity_date:
                rows.append(
                    {
                        "tax_year": activity_date[:4],
                        "activity_date": activity_date,
                        "activity_type": "INCOME_WITHHOLDING",
                        "source_of_money": source,
                        "amount": amount,
                        "currency": currency,
                        "source_start_token": str(index + 1),
                        "review_notes": "",
                    }
                )

        if tokens[index : index + 5] == ["Income", "-", "IRS", "Backup", "W"] and index + 6 < len(tokens):
            activity_date = parse_short_date(tokens[index + 6])
            if activity_date:
                rows.append(
                    {
                        "tax_year": activity_date[:4],
                        "activity_date": activity_date,
                        "activity_type": "IRS_BACKUP_WITHHOLDING",
                        "source_of_money": source,
                        "amount": amount,
                        "currency": currency,
                        "source_start_token": str(index + 1),
                        "review_notes": "",
                    }
                )

    return rows


def write_csv(path: Path, rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if not rows:
        path.write_text("", encoding="utf-8")
        return
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def write_yearly(output_dir: Path, rows: list[dict[str, str]], filename: str) -> None:
    by_year: dict[str, list[dict[str, str]]] = {}
    for row in rows:
        by_year.setdefault(row["tax_year"], []).append(row)

    for year, year_rows in by_year.items():
        write_csv(output_dir / f"tax-{year}" / "02-normalized" / filename, year_rows)


def main() -> None:
    parser = argparse.ArgumentParser(description="Parse extracted Shareworks report text.")
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--output-sales", required=True, type=Path)
    parser.add_argument("--output-buys", type=Path)
    parser.add_argument("--output-cash", type=Path)
    parser.add_argument("--yearly-work-dir", type=Path, help="Optional work directory where tax-YYYY outputs are written.")
    args = parser.parse_args()

    tokens = normalize_tokens(args.input.read_text(encoding="utf-8").splitlines())
    sales = parse_sales(tokens)
    write_csv(args.output_sales, sales)
    buys = parse_buys(tokens)
    cash = parse_cash_activity(tokens)
    if args.output_buys:
        write_csv(args.output_buys, buys)
    if args.output_cash:
        write_csv(args.output_cash, cash)
    if args.yearly_work_dir:
        write_yearly(args.yearly_work_dir, sales, "shareworks-sales.csv")
        write_yearly(args.yearly_work_dir, buys, "shareworks-buys.csv")
        write_yearly(args.yearly_work_dir, cash, "shareworks-cash-activity.csv")


if __name__ == "__main__":
    main()
