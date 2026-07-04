# Anti-Pattern Catalog

Use exact file and line evidence. Classify by the highest realistic impact.

## CRITICAL

### Hardcoded Credentials or Secrets

Signals:

- Literal API keys, tokens, passwords, JWT secrets, Flask `SECRET_KEY`, database URLs with credentials.
- Secrets committed in config files, app entry points, tests, or examples used by the app.

Impact: exposes sensitive data and blocks safe deployment.

Fix: load from environment or a secret manager; provide safe development fallback only when non-sensitive.

### Injection-Prone Query Construction

Signals:

- SQL built with f-strings, string concatenation, template literals, `%` formatting, or direct request values.
- Shell commands or eval-like APIs composed from user input.

Impact: data exposure, mutation, account takeover, remote command execution.

Fix: parameterized queries, ORM binding, command argument arrays, strict validation.

### God File, God Class, or God Method

Signals:

- One file/class handles routing, persistence, validation, formatting, and business workflows.
- Very large functions with unrelated branches for multiple domains.
- High fan-out imports and many reasons to change.

Impact: prevents isolated testing, makes regressions likely, and violates MVC/SOLID boundaries.

Fix: split by layer and domain.

## HIGH

### Business Logic Trapped in Controllers or Routes

Signals:

- Route handlers calculate totals, mutate inventory, enforce domain rules, send emails, or perform multi-step transactions directly.

Impact: hard to test and reuse; controllers become procedural god methods.

Fix: keep controllers as orchestration; move data and domain operations to models or services.

### Tight Coupling and Missing Dependency Injection

Signals:

- Modules instantiate databases, clients, gateways, or framework apps at import time.
- Tests cannot replace external dependencies without monkeypatching globals.

Impact: brittle tests, hidden side effects, difficult environment control.

Fix: app factory/composition root passes dependencies or uses framework configuration.

### Mutable Global State Across Requests

Signals:

- Module-level arrays, counters, database cursors, or current-user values mutated by handlers.
- Shared state used as request context.

Impact: race conditions, data leakage, unpredictable behavior.

Fix: request-local context, database transactions, injected repositories.

### Layer Mixing

Signals:

- Models import HTTP request/response objects.
- Routes execute SQL directly.
- Views/routes format domain data while also enforcing business rules.

Impact: violates MVC and increases change blast radius.

Fix: route boundary -> controller -> model/service -> persistence.

## MEDIUM

### Missing Input Validation

Signals:

- Request JSON, query parameters, or path parameters used without type, range, enum, or required-field checks.

Impact: inconsistent data, hidden 500s, security bypasses.

Fix: validate at request boundary or controller entry.

### N+1 Queries or I/O in Loops

Signals:

- Database/API calls inside loops for related data that can be joined, batched, or preloaded.

Impact: moderate to severe performance degradation as data grows.

Fix: joins, batching, eager loading, bulk fetch.

### Duplicated Validation or Mapping Logic

Signals:

- Repeated field checks, response formatting, or SQL fragments across endpoints.

Impact: inconsistent behavior and slow maintenance.

Fix: shared controller helpers, model methods, or validators.

### Poor Error Handling

Signals:

- Bare `except`, swallowed errors, stack traces returned to clients, inconsistent error shapes.

Impact: hard debugging and unreliable API contracts.

Fix: centralized error middleware/handler and typed exceptions.

### Deprecated APIs

Signals:

- Node: `new Buffer(...)`, `crypto.createCipher`, deprecated Express/body-parser patterns in current framework versions.
- Python: deprecated Flask hooks or APIs for the installed version, deprecated SQLAlchemy calls, old werkzeug imports.
- Any dependency or runtime warning indicating deprecation.

Impact: migration risk, security issues, future breakage.

Fix: replace with supported APIs and note any version-specific behavior.

## LOW

### Magic Numbers and Strings

Signals:

- Unnamed constants for fees, limits, status strings, retry counts, or thresholds.

Impact: unclear intent and inconsistent updates.

Fix: named constants in config or domain module.

### Poor Naming

Signals:

- Names such as `doStuff`, `handle`, `data`, `x`, `manager` for domain-heavy logic.

Impact: slows comprehension and increases mistakes.

Fix: descriptive names tied to domain concepts.

### Inconsistent File Organization

Signals:

- Similar responsibilities placed in different folders or naming conventions.

Impact: onboarding and navigation friction.

Fix: normalize to framework and MVC conventions.

### Dead or Commented-Out Code

Signals:

- Large commented blocks, unused functions, obsolete route handlers.

Impact: noise and confusion.

Fix: delete when behavior is covered elsewhere.
