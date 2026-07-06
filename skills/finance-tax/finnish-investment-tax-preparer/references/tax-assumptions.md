# Tax Assumptions

Record assumptions in every generated review checklist.

## Default Assumptions

- Taxpayer is Finnish tax resident for the reporting year.
- Account is a normal foreign securities account, not a Finnish equity savings account.
- FIFO is calculated per account and security.
- Transaction fees directly related to acquisition or sale can affect the capital gain/loss calculation.
- All amounts are prepared for review before filing.

## Currency Conversion

Do not invent exchange rates.

Acceptable workflows:

- Use EUR amounts already present in the prior accepted workbook.
- Use broker-provided EUR conversions if present and clearly documented.
- Ask the user for the exchange-rate source to use.
- If rates are missing, leave EUR columns blank and flag the issue.

## Employee Share Plan Caution

Shareworks often holds employee share plan assets. Vesting, restricted stock units, stock options, and employee share purchase plans can include earned-income taxation separate from later capital gains.

When such rows appear:

- Do not classify them as simple market buys without review.
- Preserve vest/acquisition rows for cost basis analysis.
- Ask whether the employer already reported taxable employment income in Finland.
- Ask whether prior accepted workbooks used a specific acquisition value.

## Deemed Acquisition Cost

Compare deemed acquisition cost only when:

- sale proceeds are known
- acquisition/holding date is known
- the calculation is for a gain, not a loss

Flag rows when holding period cannot be determined.
