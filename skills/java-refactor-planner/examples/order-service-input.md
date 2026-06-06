# Example Input: Order Service Refactor

Repository: `shop-api`

Target scope:

- `src/main/java/com/example/shop/order/OrderService.java`
- `src/main/java/com/example/shop/order/OrderController.java`
- `src/main/java/com/example/shop/order/OrderRepository.java`

Problem:

`OrderService` has grown to handle validation, discount calculation, inventory reservation, payment authorization, persistence, and response mapping. Adding a new order rule takes too long and reviewers often miss side effects.

Desired outcome:

Make order creation easier to test and prepare the code for a future promotion engine. Keep API behavior unchanged.

Constraints:

- No REST API changes.
- No database schema changes.
- Keep current payment provider integration.
- Prefer small pull requests.

Build/test command:

```bash
./mvnw test
```

Relevant tests:

- `OrderServiceTest`
- `OrderControllerTest`

