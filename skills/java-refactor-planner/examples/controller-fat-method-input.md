# Example Input: Fat Controller Method

Repository: `billing-service`

Target scope:

- `src/main/java/com/example/billing/invoice/InvoiceController.java`
- `src/main/java/com/example/billing/invoice/InvoiceRepository.java`

Problem:

`InvoiceController#createInvoice` validates input, checks customer status, calculates due dates, saves the invoice, and builds the response. The endpoint works, but adding new invoice rules is awkward.

Desired outcome:

Move business logic out of the controller while preserving endpoint behavior.

Constraints:

- No endpoint path changes.
- No response body changes.
- No database changes.
- Keep the first pull request small.

Build/test command:

```bash
./gradlew test
```

Relevant tests:

- `InvoiceControllerTest`

