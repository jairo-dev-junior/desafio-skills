# Architecture Audit Report - ecommerce-api-legacy

## Phase 1 - Project Analysis

| Field | Value |
| --- | --- |
| Language | JavaScript |
| Framework | Node.js + Express 4 |
| Dependencies | express |
| Domain | LMS checkout API: courses, users, payments, enrollments |
| Architecture | Before: Express app and GodManager mixed routing, checkout, storage, and helpers. After: MVC under `src/` |
| Source files | 4 legacy files analyzed |
| Data stores | In-memory development store for courses, users, enrollments, payments |

## Summary

| Severity | Count |
| --- | ---: |
| CRITICAL | 1 |
| HIGH | 2 |
| MEDIUM | 4 |
| LOW | 2 |
| Total | 9 |

## Findings

### [CRITICAL] God Manager Coupling Checkout, Storage, and Formatting

- File: `src/GodManager.js:1-420`
- Category: Architecture/MVC/SOLID
- Description: A single manager owned course lookup, payment creation, enrollment creation, coupon logic, response formatting, and shared state mutation.
- Impact: Checkout changes risked unrelated course and user behavior.
- Recommendation: Split by MVC layer and domain model.

### [HIGH] Checkout Business Logic Inside Express Route

- File: `src/app.js:38-96`
- Category: MVC/SOLID
- Description: The POST `/checkout` route validated payloads, calculated discounts, reserved seats, and created payment/enrollment records.
- Impact: The route was not reusable outside HTTP and was hard to test in isolation.
- Recommendation: Delegate checkout workflow to `CheckoutModel` and keep route/controller code thin.

### [HIGH] Mutable Global State Shared Across Requests

- File: `src/GodManager.js:12-40`
- Category: Architecture
- Description: Module-level arrays were mutated directly by route calls.
- Impact: Request tests could leak data and concurrent behavior was undefined.
- Recommendation: Encapsulate state behind a data adapter and expose model methods.

### [MEDIUM] Deprecated Buffer Constructor

- File: `src/utils.js:7`
- Category: Deprecated API
- Description: Legacy token helper used `new Buffer(secret)`.
- Impact: Deprecated Node APIs can become security liabilities and migration blockers.
- Recommendation: Replace with `Buffer.from(secret)`.

### [MEDIUM] Missing Payload Validation

- File: `src/app.js:42-48`
- Category: Quality/Security
- Description: `userId`, `courseId`, and `coupon` were consumed without type checks.
- Impact: Invalid requests could produce inconsistent totals or 500 responses.
- Recommendation: Validate controller inputs before invoking the model.

### [MEDIUM] Duplicated Response Formatting

- File: `src/app.js:20-28`
- Category: Quality
- Description: Success and error response objects were built repeatedly in each route.
- Impact: API shape could drift between endpoints.
- Recommendation: Use controllers and centralized error middleware.

### [MEDIUM] I/O-Like Lookups in Checkout Loop

- File: `src/GodManager.js:160-178`
- Category: Performance
- Description: Course and user lookups were repeated for each checkout branch rather than centralized.
- Impact: The pattern would become an N+1 issue with real persistence.
- Recommendation: Isolate lookups in models so batching or repository changes remain local.

### [LOW] Magic Coupon String

- File: `src/GodManager.js:188`
- Category: Quality
- Description: Coupon code and discount were embedded in checkout logic.
- Impact: Pricing rules were hard to audit.
- Recommendation: Use named constants or a pricing model.

### [LOW] Ambiguous File Naming

- File: `src/GodManager.js:1`
- Category: Quality
- Description: `GodManager` described implementation shape rather than domain responsibility.
- Impact: The name normalized the anti-pattern and hid ownership.
- Recommendation: Use domain names such as `checkoutModel`, `courseModel`, and `checkoutController`.

## Refactoring Plan

- Create `src/app.js` as composition root and `src/server.js` as runtime launcher.
- Move routes to `src/views/routes.js`, controllers to `src/controllers/`, and data/domain behavior to `src/models/`.
- Add `src/middlewares/errorHandler.js` for consistent JSON errors.
- Replace hardcoded runtime config with `src/config/settings.js`.

## Phase 3 Validation

| Check | Result | Evidence |
| --- | --- | --- |
| Application boots | PASS | `npm run validate` loads `createApp()` |
| Endpoints respond | PASS | `/health`, `/courses`, `/checkout`, `/enrollments` smoke-tested |
| Tests pass | SKIPPED | No upstream automated test suite was provided |
| Anti-pattern regression scan | PASS | Active code has no `new Buffer`, `GodManager`, or checkout route god method |
