# Broker Export Fields

Normalize broker exports into one transaction table before calculating tax outputs.

## Normalized Transaction Schema

Required columns:

```text
transaction_id
account_id
trade_date
settlement_date
type
symbol
security_name
quantity
price
currency
gross_amount
fees
taxes
net_amount
source_file
source_row
notes
```

## Field Rules

- `transaction_id`: stable identifier from broker if available; otherwise derive from source file, row, date, symbol, type, and amount.
- `account_id`: broker account or portfolio identifier. FIFO is account-specific.
- `trade_date`: ISO date `YYYY-MM-DD`; use trade date for ordering unless the broker/export clearly requires settlement date.
- `settlement_date`: ISO date or blank.
- `type`: use one of `BUY`, `SELL`, `DIVIDEND`, `FEE`, `TAX`, `TRANSFER_IN`, `TRANSFER_OUT`, `VEST`, `SPLIT`, `OTHER`.
- `quantity`: positive decimal quantity. Use `type` to indicate direction.
- `price`: per-share price in transaction currency when available.
- `gross_amount`: positive total before fees/taxes when available.
- `fees`: positive transaction fees.
- `taxes`: positive tax or withholding amount.
- `net_amount`: cash amount after fees/taxes when available.
- `source_file` and `source_row`: preserve traceability to the raw export.
- `notes`: use for uncertainty, corporate actions, or original transaction descriptions.

## Common Shareworks Mapping Hints

Shareworks exports vary. Inspect the actual workbook or CSV before assuming column names.

Likely concepts:

- transaction date, activity date, trade date, or settlement date
- transaction type or activity type
- grant, award, or plan name
- symbol or security
- shares or quantity
- fair market value, sale price, or transaction price
- gross proceeds, fees/commission, tax withheld, and net proceeds
- currency

## Normalization Warnings

- Do not merge accounts before FIFO calculation.
- Do not treat vesting as a normal buy unless the acquisition cost and tax treatment are understood.
- Flag transfers and corporate actions for review.
- Preserve both original and normalized files.
