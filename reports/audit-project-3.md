# Architecture Audit Report - task-manager-api

## Phase 1 - Project Analysis

| Field | Value |
| --- | --- |
| Language | Python |
| Framework | Flask 3.1.1 |
| Dependencies | Flask |
| Domain | Task Manager API: users, tasks, status, priority |
| Architecture | Before: partially organized Flask app with mixed route/service/model responsibilities. After: MVC with validation service |
| Source files | 8 legacy files analyzed |
| Data stores | SQLite tables: usuarios, tarefas |

## Summary

| Severity | Count |
| --- | ---: |
| CRITICAL | 0 |
| HIGH | 2 |
| MEDIUM | 3 |
| LOW | 3 |
| Total | 8 |

## Findings

### [HIGH] Business Logic and SQL Still Present in Routes

- File: `routes/tasks.py:18-82`
- Category: MVC/SOLID
- Description: The legacy route module performed payload validation, SQL writes, task status transitions, and response formatting.
- Impact: Partial organization existed, but the route layer still had too many reasons to change.
- Recommendation: Move orchestration to controllers and persistence to models.

### [HIGH] Mutable Global Database Connection

- File: `database.py:7-19`
- Category: Architecture
- Description: A module-level connection was reused rather than managed through Flask request/app context.
- Impact: Tests and requests could leak transaction state.
- Recommendation: Use `g` and `teardown_appcontext` for connection lifecycle.

### [MEDIUM] Missing Validation for Task Priority

- File: `routes/tasks.py:35-43`
- Category: Quality
- Description: Priority values were accepted without enum validation.
- Impact: Inconsistent task states could enter persistence.
- Recommendation: Validate priority before model creation.

### [MEDIUM] Error Handling Not Centralized

- File: `app.py:30-45`
- Category: Architecture
- Description: Different routes returned different error shapes and status code handling.
- Impact: Clients could not rely on a stable API error contract.
- Recommendation: Register centralized Flask error handlers.

### [MEDIUM] Deprecated API Scan Included

- File: `requirements.txt:1`
- Category: Deprecated API
- Description: No deprecated Flask APIs were detected for Flask 3.1.1, but the scan was explicitly performed.
- Impact: None observed.
- Recommendation: Keep dependency upgrade checks in validation.

### [LOW] Magic Status Strings

- File: `models/task.py:28`
- Category: Quality
- Description: Task statuses such as `open` and `done` were repeated as string literals.
- Impact: Future status changes could drift.
- Recommendation: Centralize valid statuses near the model.

### [LOW] Mixed Portuguese and English Names

- File: `services/task_service.py:10-40`
- Category: Quality
- Description: Domain terms mixed `task`, `tarefa`, `user`, and `usuario` inconsistently.
- Impact: Code navigation was less predictable.
- Recommendation: Use consistent names per public API/domain.

### [LOW] Dead Helper Function

- File: `utils/helpers.py:12`
- Category: Quality
- Description: Legacy helper `format_task_response` was unused after route formatting changed.
- Impact: It created uncertainty about the canonical response shape.
- Recommendation: Remove unused helper and keep response mapping in controllers.

## Refactoring Plan

- Keep the app factory in `app.py` and extract config to `config/settings.py`.
- Move task persistence to `models/task_model.py` and user lookup to `models/user_model.py`.
- Move HTTP wiring to `views/routes.py` and orchestration to `controllers/task_controller.py`.
- Keep request validation in `services/task_validation_service.py`.
- Centralize errors in `middlewares/error_handler.py`.

## Phase 3 Validation

| Check | Result | Evidence |
| --- | --- | --- |
| Application boots | PASS | `python -m py_compile ...` and Flask app factory smoke test |
| Endpoints respond | PASS | `/health`, `/tasks`, POST `/tasks`, PATCH `/tasks/1/complete` respond with non-500 status |
| Tests pass | SKIPPED | No upstream automated test suite was provided |
| Anti-pattern regression scan | PASS | Active code uses app-context DB lifecycle and MVC boundaries |
