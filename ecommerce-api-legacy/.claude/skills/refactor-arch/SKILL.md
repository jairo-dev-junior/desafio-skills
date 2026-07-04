---
name: refactor-arch
description: Audit and refactor legacy applications to MVC across Python/Flask, Node.js/Express, and similar stacks. Use when asked to analyze a codebase, detect architecture, security, SOLID, MVC, deprecated API, or code-smell issues with file and line evidence, generate a severity-ranked audit report, and refactor only after explicit confirmation.
---

# Refactor Arch

## Overview

Use this skill to run a three-phase architectural audit and MVC refactor on an application repository. Keep the workflow technology-agnostic: infer the stack from files and code, then apply equivalent Model, View/Route, Controller, config, and middleware boundaries for the detected framework.

Do not modify source files during Phase 1 or Phase 2. Phase 2 must pause and ask for confirmation before Phase 3 begins.

## Reference Map

Read these references as needed:

- `references/project-analysis.md`: stack, framework, database, domain, and architecture detection heuristics.
- `references/anti-pattern-catalog.md`: severity rules and detection signals for architecture, security, quality, and deprecated APIs.
- `references/report-template.md`: required audit report structure.
- `references/mvc-guidelines.md`: target MVC architecture and layer responsibilities.
- `references/refactoring-playbook.md`: concrete before/after transformation patterns.
- `references/validation.md`: boot, endpoint, and regression validation procedures.

## Phase 1 - Project Analysis

1. Inspect repository files using fast local tools such as `rg --files`, `find`, package manifests, dependency files, and entry points.
2. Detect language, framework, runtime, package manager, database/storage, app domain, current architecture, and source file count.
3. Map likely endpoints/routes, data entities, and composition root.
4. Print a concise summary in this format:

```text
================================
PHASE 1: PROJECT ANALYSIS
================================
Language:      <language>
Framework:     <framework and version if available>
Dependencies:  <important dependencies>
Domain:        <business domain>
Architecture:  <current architecture and main boundaries>
Source files:  <count> files analyzed
DB tables:     <tables/entities if detectable>
================================
```

## Phase 2 - Architecture Audit

1. Read `references/anti-pattern-catalog.md` and classify findings as `CRITICAL`, `HIGH`, `MEDIUM`, or `LOW`.
2. Require exact file and line evidence for every finding. Use ranges only when the issue spans multiple lines.
3. Include at least these checks: hardcoded credentials, injection risks, god files/classes/methods, controller business logic, missing MVC boundaries, mutable global state, validation gaps, duplicated logic, N+1 queries, poor error handling, deprecated APIs, magic numbers, and naming/organization issues.
4. Sort findings by severity: `CRITICAL`, then `HIGH`, then `MEDIUM`, then `LOW`.
5. Generate the report using `references/report-template.md`. Save it under `reports/` when the repository layout supports it; otherwise print it and state the suggested path.
6. Pause with this exact confirmation prompt before editing:

```text
Phase 2 complete. Proceed with refactoring (Phase 3)? [y/n]
```

If the answer is not affirmative, stop without modifying files.

## Phase 3 - MVC Refactoring

After confirmation:

1. Read `references/mvc-guidelines.md` and `references/refactoring-playbook.md`.
2. Preserve public behavior: routes, request/response shapes, status codes, command names, and data semantics should continue to work unless the user approved a breaking change.
3. Create or normalize these boundaries:
   - `config/`: environment-backed settings and no hardcoded secrets.
   - `models/`: data access, persistence abstractions, and domain entities.
   - `views/` or `routes/`: HTTP route registration and request boundary only.
   - `controllers/`: application flow orchestration, validation coordination, and response mapping.
   - `middlewares/`: error handling, auth, logging, CORS, and cross-cutting HTTP concerns.
   - clear entry point/composition root such as `app.py`, `src/app.js`, or equivalent.
4. Remove or quarantine obsolete god files only after their behavior has been migrated.
5. Run validation from `references/validation.md`: dependency install if needed, syntax checks, app boot, endpoint smoke tests, and project tests if present.
6. Print the final summary:

```text
================================
PHASE 3: REFACTORING COMPLETE
================================
New Project Structure:
<tree of relevant MVC files>

Validation
  <check results>
================================
```

## Operating Rules

- Prefer the target project's existing language, framework, style, formatter, and test runner.
- Keep changes focused on architecture, security, maintainability, and behavior preservation.
- Use structured parsers or framework conventions when practical; use text search only for initial discovery and line evidence.
- Never invent findings without file and line evidence.
- When validation cannot be completed, report the exact command, failure, and residual risk.
