# Yearly Tax Folder Guide

Use this structure for each tax year.

```text
tax-YYYY/
  01-raw/
    shareworks/
    previous-submissions/
  02-normalized/
  03-calculations/
  04-vero-package/
  05-review-notes/
```

## Folder Use

- `01-raw/shareworks/`: original Shareworks exports and broker reports for the year.
- `01-raw/previous-submissions/`: Excel/PDF files previously sent to Vero or saved from MyTax.
- `02-normalized/`: cleaned transaction CSV files created from raw exports.
- `03-calculations/`: FIFO gain/loss calculations and reconciliation files.
- `04-vero-package/`: final reviewable files intended to support MyTax/Form 9A/Form 16B reporting.
- `05-review-notes/`: assumptions, open questions, and filing checklist.

## Naming Convention

Use dates in `YYYY-MM-DD` format:

```text
2026-01-09-shareworks-full-report.pdf
2026-01-09-previous-vero-calculation.xlsx
2026-12-31-normalized-transactions.csv
2026-12-31-fifo-gains.csv
```

If a file covers multiple years, keep it in `_inbox/needs-sorting` until reviewed or put a copy in each relevant year.
