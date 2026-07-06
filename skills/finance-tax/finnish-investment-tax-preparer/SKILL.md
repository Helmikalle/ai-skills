---
name: finnish-investment-tax-preparer
description: Prepare Finnish investment tax reporting workbooks from foreign broker exports, especially Shareworks or Canadian custodian buy/sell/dividend data. Use when Codex needs to normalize broker CSV/XLSX data, calculate FIFO share sale gains and losses for Finnish tax reporting, prepare Form 9A-style working sheets, summarize foreign dividends and withholding taxes, reconcile against prior submitted spreadsheets, or produce review checklists for MyTax/Vero filing. This skill supports data preparation and audit trails, not final legal or tax advice.
---

# Finnish Investment Tax Preparer

## Purpose

Prepare reviewable Finnish tax reporting spreadsheets from foreign investment account exports. Treat the output as filing support for the taxpayer to review before entering values in MyTax or sending paper forms.

## Guardrails

- Never hallucinate, invent, infer, or "fill in" financial data. This is non-negotiable. Every amount, date, share count, exchange rate, fee, tax, source row, and tax-year assignment must come from an input file, an explicit user-provided fact, an official/source rate table, or a deterministic calculation whose inputs are traceable. If data is missing, leave the output blank or mark it for review.
- Do not present results as final tax advice.
- Prefer official Vero guidance when tax treatment is uncertain.
- Preserve raw input files and produce derived outputs separately.
- Keep an audit trail from each reported sale back to source rows and matched acquisition lots.
- Mark uncertain rows instead of guessing silently.
- Before parsing a Shareworks PDF for tax calculations, verify that `scripts/extract_shareworks_pdf_text.py` can extract recognizable text from that specific PDF. Check for expected report markers such as account summary, summary period, activity, sale, dividend, contribution, or vesting text. If extraction is empty, garbled, or missing transaction sections, stop and ask for another export format or update the extractor.
- Ask for the tax year, broker/export source, account identifier, currency, and whether the prior Excel file was accepted or later corrected.
- Avoid uploading private financial data to external services unless the user explicitly asks and approves.

## Core Workflow

1. Create a working folder outside the skill, usually under the user's project or a temporary private folder.
2. Copy the prior submitted Excel workbook and the new Shareworks/broker export into that working folder.
3. Inspect sheet names, column names, currencies, date formats, and transaction types.
4. If the source is `.xlsx`, export the relevant sheets to CSV or use a local Excel-capable parser if available.
5. Normalize transactions into the schema in `references/broker-export-fields.md`.
6. Separate transaction types:
   - buys/acquisitions
   - sells/disposals
   - dividends
   - fees/taxes/withholding
   - transfers, vesting, splits, mergers, and other corporate actions
7. Calculate FIFO gains and losses per security and securities account.
8. Compare actual acquisition cost with deemed acquisition cost when enough holding-period data exists.
9. Produce working sheets using `templates/form-9a-working-sheet.csv` and `templates/dividends-working-sheet.csv`.
10. Produce a review checklist using `templates/review-checklist.md`.
11. Summarize missing information, assumptions, and rows needing human review.

## Reference Routing

- Read `references/vero-reporting.md` before preparing Finnish tax outputs or discussing Vero forms.
- Read `references/broker-export-fields.md` before normalizing a broker export.
- Read `references/tax-assumptions.md` before calculating gains, dividends, currency conversion, or deemed acquisition cost.

## Scripts

Use scripts only on copied working files, not on the only copy of the user's records.

- `scripts/calculate_fifo_gains.py`: calculate FIFO gains/losses from a normalized CSV transaction file.
- `scripts/extract_shareworks_pdf_text.py`: extract plain text from supported Shareworks PDF reports for local review and parsing.
- `scripts/parse_shareworks_report_text.py`: parse extracted Shareworks report text into sales, buy/acquisition, and cash activity CSVs.
- `scripts/reconcile_shareworks_to_spp.py`: compare parsed Shareworks sales against older accepted `SPP_Laskelmat` calculation rows.
- `scripts/build_post_baseline_fifo.py`: calculate FIFO rows after an accepted historical baseline date.
- `scripts/summarize_yearly_tax_package.py`: summarize yearly USD working totals for sale, gain/loss, dividends, and withholding.
- `scripts/prepare_vero_ready_sheets.py`: apply documented USD/EUR rate rows and generate Form 9A-style sale rows plus foreign dividend working sheets.
- `scripts/fill_ecb_usd_eur_rates.py`: fill required USD/EUR rates from ECB historical euro foreign exchange reference rates, using the previous available ECB rate for weekends/holidays.
- `scripts/xlsx_sheet_to_csv.py`: export simple `.xlsx` worksheets to CSV without external packages.
- `scripts/parse_spp_calculation_csv.py`: parse older `SPP_Laskelmat`-style calculation sheets into structured evidence rows.

For each new Shareworks PDF, run the extractor first and verify the output before using it:

```bash
python scripts/extract_shareworks_pdf_text.py --input shareworks-report.pdf --output shareworks-report.txt
```

Treat PDF extraction as untrusted until the text output has been checked for readable dates, account/report metadata, and transaction sections. Do not infer missing table values from surrounding context.

For Vero-ready EUR sheets, require a rate table matching `templates/usd-eur-rates.csv`. Leave EUR outputs blank and mark `MISSING_EXCHANGE_RATE` when a required rate is absent.

Expected normalized input columns:

```text
transaction_id,account_id,trade_date,settlement_date,type,symbol,security_name,quantity,price,currency,gross_amount,fees,taxes,net_amount,source_file,source_row,notes
```

Minimal command shape:

```bash
python scripts/calculate_fifo_gains.py --input normalized-transactions.csv --output fifo-gains.csv
```

## Output Contract

When preparing a tax package, produce:

- `normalized-transactions.csv`
- `fifo-gains.csv`
- `form-9a-working-sheet.csv`
- `dividends-working-sheet.csv`, if dividends exist
- `review-checklist.md`
- a short summary of totals, assumptions, warnings, and next manual actions

## Review Requirements

Always call out:

- securities with unmatched sells or negative inventory
- missing acquisition dates or purchase prices
- mixed currencies and the exchange-rate source used or needed
- corporate actions that may affect FIFO lots
- dividends with foreign tax withheld
- rows excluded from calculations and why
- differences from the prior submitted workbook, if one is provided

## First-Run Questions

Ask only the questions needed for the current step:

- Which tax year are we preparing?
- Is the broker export from Shareworks, and is it CSV or Excel?
- Does the previous Excel workbook contain a sheet that Vero accepted?
- Are there dividends, only share sales, or both?
- Is the account a normal securities account, not a Finnish equity savings account?
