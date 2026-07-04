# Project Analysis Heuristics

## Detection Order

1. Identify manifests and lockfiles:
   - Python: `requirements.txt`, `pyproject.toml`, `Pipfile`, `poetry.lock`.
   - Node.js: `package.json`, `package-lock.json`, `yarn.lock`, `pnpm-lock.yaml`.
2. Identify entry points:
   - Flask: `app.py`, `wsgi.py`, `create_app`, `Flask(__name__)`, `Blueprint`.
   - Express: `src/app.js`, `server.js`, `express()`, `express.Router()`.
3. Identify persistence:
   - SQLite: `sqlite3`, `.sqlite`, `.db`, `CREATE TABLE`.
   - PostgreSQL/MySQL: `psycopg`, `pg`, `mysql`, SQL connection URLs.
   - ORM: SQLAlchemy, Sequelize, Prisma, Mongoose, TypeORM.
4. Identify routes and domains:
   - Search for route decorators or router methods.
   - Extract nouns from paths such as `/products`, `/orders`, `/users`, `/tasks`, `/courses`.
5. Count source files:
   - Include app source files only.
   - Exclude virtualenvs, `node_modules`, generated caches, build output, lockfiles, reports, and `.git`.

## Stack Markers

Python/Flask:

- `from flask import Flask`, `Blueprint`, `request`, `jsonify`.
- `requirements.txt` containing `Flask`, `flask-cors`, or `gunicorn`.
- Routes usually appear as `@app.route(...)` or `@blueprint.route(...)`.

Node.js/Express:

- `const express = require("express")` or `import express from "express"`.
- `app.get`, `app.post`, `router.get`, `router.post`.
- `package.json` dependency `express`.

## Architecture Classification

Use these labels in Phase 1:

- `Monolithic script`: entry point contains routes, persistence, validation, and business logic.
- `God file/class`: one file or class coordinates unrelated domains or layers.
- `Partial layered architecture`: some folders exist, but boundaries are inconsistent.
- `MVC`: routes/views, controllers, models, config, and middleware have clear responsibilities.
- `Service-oriented MVC`: MVC plus service layer for complex domain workflows.

## Domain Detection

Infer domain from entities, route paths, tables, seed data, and file names:

- E-commerce: products, users/customers, orders, order items, cart, checkout.
- LMS: courses, students/users, enrollments, payments, checkout.
- Task manager: tasks, projects, users, status, priorities, due dates.

If the domain is ambiguous, describe the observed resources instead of guessing.
