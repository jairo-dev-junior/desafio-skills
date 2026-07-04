# Validation Procedures

## Required Checks

1. Syntax or compile check:
   - Python: `python -m py_compile <files>` or project test command.
   - Node.js: `node --check <files>` or project test command.
2. Boot check:
   - Flask: import `create_app()` and create a test client.
   - Express: require `createApp()` and instantiate the app.
3. Endpoint smoke checks:
   - Exercise existing health/list/create endpoints with the framework test client or HTTP client.
   - Verify status codes and representative JSON fields.
4. Regression scan:
   - Search for old hardcoded secrets, unsafe SQL interpolation, deprecated APIs, and obsolete god files.

## Flask Smoke Test Example

```bash
python - <<'PY'
from app import create_app
app = create_app()
client = app.test_client()
for path in ["/health", "/produtos"]:
    response = client.get(path)
    print(path, response.status_code)
    assert response.status_code < 500
PY
```

## Express Smoke Test Example

```bash
node - <<'JS'
const { createApp } = require("./src/app");
const app = createApp();
console.log(typeof app.listen === "function" ? "boot ok" : "boot failed");
JS
```

## Reporting

If a check fails, include:

- command run
- exact failure output
- likely cause
- whether source changes were left in a working partial state
