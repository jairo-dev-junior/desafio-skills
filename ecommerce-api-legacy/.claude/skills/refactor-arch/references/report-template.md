# Audit Report Template

Use this structure exactly unless the user asks for a different format.

```markdown
# Architecture Audit Report - <project-name>

## Phase 1 - Project Analysis

| Field | Value |
| --- | --- |
| Language | <language> |
| Framework | <framework/version> |
| Dependencies | <important deps> |
| Domain | <domain> |
| Architecture | <current architecture> |
| Source files | <count> |
| Data stores | <tables/entities> |

## Summary

| Severity | Count |
| --- | ---: |
| CRITICAL | <n> |
| HIGH | <n> |
| MEDIUM | <n> |
| LOW | <n> |
| Total | <n> |

## Findings

### [<SEVERITY>] <Finding Title>

- File: `<path>:<line-or-range>`
- Category: <Architecture/Security/MVC/SOLID/Performance/Deprecated API/Quality>
- Description: <what was found>
- Impact: <why it matters>
- Recommendation: <specific fix>

## Refactoring Plan

- <planned change 1>
- <planned change 2>
- <planned change 3>

## Phase 3 Validation

| Check | Result | Evidence |
| --- | --- | --- |
| Application boots | PASS/FAIL/SKIPPED | `<command/output>` |
| Endpoints respond | PASS/FAIL/SKIPPED | `<command/output>` |
| Tests pass | PASS/FAIL/SKIPPED | `<command/output>` |
| Anti-pattern regression scan | PASS/FAIL/SKIPPED | <summary> |
```

Rules:

- Findings must be sorted by severity from `CRITICAL` to `LOW`.
- Every finding must include exact file and line evidence.
- Include deprecated API findings when applicable; if none are found, state that no deprecated API usage was detected.
- Keep recommendations actionable and tied to MVC/SOLID/security outcomes.
