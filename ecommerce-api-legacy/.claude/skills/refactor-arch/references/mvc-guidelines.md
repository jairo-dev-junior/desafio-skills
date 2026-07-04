# MVC Target Architecture

## Required Boundaries

`config/`

- Reads environment variables and exposes typed settings.
- Contains no request handling or business workflows.
- Secrets must not be hardcoded.

`models/`

- Owns data access, persistence details, and domain data transformations.
- Uses parameterized queries or safe ORM APIs.
- Does not import HTTP request or response objects.

`views/` or `routes/`

- Registers endpoints, maps URLs to controller functions, and handles framework-specific route syntax.
- Keeps request parsing minimal.
- Does not contain SQL, complex business rules, or multi-step workflows.

`controllers/`

- Coordinates request validation, model/service calls, and response mapping.
- Keeps business rules small and delegated when they grow.
- Does not open raw database connections unless the framework convention requires a tiny adapter.

`middlewares/`

- Handles cross-cutting HTTP concerns: error translation, auth, CORS, logging, request IDs.

Entry point/composition root:

- Creates the app, loads config, registers routes and middleware, initializes persistence, and starts the server only under the runtime guard.

## Naming Conventions

Python/Flask:

- `app.py` with `create_app()`.
- `models/<domain>_model.py`.
- `controllers/<domain>_controller.py`.
- `views/routes.py` or `views/<domain>_routes.py`.
- `middlewares/error_handler.py`.

Node.js/Express:

- `src/app.js` exports `createApp()`.
- `src/server.js` starts the HTTP listener.
- `src/models/<domain>Model.js`.
- `src/controllers/<domain>Controller.js`.
- `src/views/routes.js`.
- `src/middlewares/errorHandler.js`.

## Preservation Rules

- Preserve public endpoints and response shapes unless explicitly approved.
- Preserve seed data or provide equivalent deterministic development data.
- Preserve startup commands or update package/readme scripts clearly.
- Prefer focused migration over broad rewrites.
