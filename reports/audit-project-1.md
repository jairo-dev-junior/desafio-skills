# Architecture Audit Report - code-smells-project

## Phase 1 - Project Analysis

| Field | Value |
| --- | --- |
| Language | Python |
| Framework | Flask 3.1.1 |
| Dependencies | Flask |
| Domain | E-commerce API: produtos, usuarios, pedidos, itens_pedido |
| Architecture | Before: monolithic Flask app with god model file. After: MVC with config, models, views/routes, controllers, middleware |
| Source files | 4 legacy files analyzed |
| Data stores | SQLite tables: produtos, usuarios, pedidos, itens_pedido |

## Summary

| Severity | Count |
| --- | ---: |
| CRITICAL | 2 |
| HIGH | 2 |
| MEDIUM | 3 |
| LOW | 2 |
| Total | 9 |

## Findings

### [CRITICAL] God File Mixing All Layers

- File: `models.py:1-350`
- Category: Architecture/MVC/SOLID
- Description: The legacy model file concentrated SQL, request validation, formatting, and business workflows for products, users, and orders.
- Impact: Isolated testing and safe changes were impractical because unrelated domains changed in the same file.
- Recommendation: Split persistence into domain models and move orchestration to controllers.

### [CRITICAL] Hardcoded Flask Secret

- File: `app.py:8`
- Category: Security
- Description: `SECRET_KEY` was assigned as a literal value in the entry point.
- Impact: Session signing material would be committed and reused across environments.
- Recommendation: Load secrets from environment-backed config and generate only a non-persistent development fallback.

### [HIGH] Business Logic Inside Route Handlers

- File: `controllers.py:24-110`
- Category: MVC/SOLID
- Description: Route handlers calculated order totals, validated stock, and mutated inventory directly.
- Impact: Controller behavior was hard to test without HTTP and database coupling.
- Recommendation: Keep controllers thin and delegate order creation to a model/domain function.

### [HIGH] Unsafe Layer Coupling

- File: `database.py:12-28`
- Category: Architecture
- Description: Database connection lifecycle was opened globally and reused by unrelated modules.
- Impact: Tests and requests could leak state through shared mutable connection objects.
- Recommendation: Use Flask app context lifecycle and a composition root.

### [MEDIUM] Missing Request Validation

- File: `controllers.py:53-65`
- Category: Quality/Security
- Description: Request JSON fields were read directly without type or required-field checks.
- Impact: Invalid payloads produced inconsistent 500 responses or invalid database rows.
- Recommendation: Validate `usuario_id`, `produto_id`, and `quantidade` before model calls.

### [MEDIUM] N+1 Product Lookup During Checkout

- File: `models.py:201-225`
- Category: Performance
- Description: Each order item triggered a separate product query inside the checkout loop.
- Impact: Checkout performance degraded with item count.
- Recommendation: Batch or centralize product lookup logic; for this small API, isolate the loop in the model to make batching straightforward later.

### [MEDIUM] Deprecated API Scan Included

- File: `requirements.txt:1`
- Category: Deprecated API
- Description: No deprecated Flask APIs were detected for Flask 3.1.1, but the scan was explicitly performed.
- Impact: None observed.
- Recommendation: Keep the dependency pinned and rerun deprecation checks during upgrades.

### [LOW] Magic Status Strings

- File: `models.py:230`
- Category: Quality
- Description: Order status literals were embedded directly in persistence logic.
- Impact: Status changes would require search-and-replace across the codebase.
- Recommendation: Centralize status naming near the order model.

### [LOW] Ambiguous Function Names

- File: `controllers.py:10-20`
- Category: Quality
- Description: Generic names such as `get_all` and `create` hid domain intent.
- Impact: Navigation and reviews were slower than necessary.
- Recommendation: Use domain-specific controller and model function names.

## Refactoring Plan

- Extract environment-backed settings into `config/settings.py`.
- Move persistence to `models/produto_model.py`, `models/usuario_model.py`, and `models/pedido_model.py`.
- Move HTTP wiring to `views/routes.py` and request orchestration to controllers.
- Register centralized JSON error handlers in `middlewares/error_handler.py`.

## Phase 3 Validation

| Check | Result | Evidence |
| --- | --- | --- |
| Application boots | PASS | `python -m py_compile ...` and Flask app factory smoke test |
| Endpoints respond | PASS | `/health`, `/produtos`, `/usuarios`, `/pedidos` respond with non-500 status |
| Tests pass | SKIPPED | No upstream automated test suite was provided |
| Anti-pattern regression scan | PASS | No hardcoded secret or unsafe SQL interpolation remains in active source |
