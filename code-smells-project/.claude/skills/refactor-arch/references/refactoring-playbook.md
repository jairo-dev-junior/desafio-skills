# Refactoring Playbook

Apply these patterns in the smallest safe sequence. Validate after each large move when possible.

## 1. Extract Hardcoded Config

Before:

```python
app.config["SECRET_KEY"] = "minha-chave-super-secreta-123"
DB_PATH = "prod.db"
```

After:

```python
@dataclass(frozen=True)
class Settings:
    secret_key: str
    database_path: str

settings = Settings(
    secret_key=os.environ["SECRET_KEY"],
    database_path=os.getenv("DATABASE_PATH", "app.sqlite"),
)
```

## 2. Parameterize Unsafe SQL

Before:

```python
cursor.execute(f"select * from usuarios where email = '{email}'")
```

After:

```python
cursor.execute("select * from usuarios where email = ?", (email,))
```

Node equivalent:

```js
db.get("select * from users where email = ?", [email]);
```

## 3. Move SQL Out of Routes

Before:

```python
@app.get("/produtos")
def produtos():
    rows = get_db().execute("select * from produtos").fetchall()
    return jsonify([dict(row) for row in rows])
```

After:

```python
class ProdutoModel:
    @staticmethod
    def list_all(db):
        return [dict(row) for row in db.execute("select * from produtos")]

def list_products():
    return jsonify(ProdutoModel.list_all(get_db()))
```

## 4. Split God Files by Domain

Before:

```text
models.py
  create_product()
  create_user()
  checkout()
  send_email()
  format_order()
```

After:

```text
models/product_model.py
models/user_model.py
models/order_model.py
controllers/order_controller.py
middlewares/error_handler.py
```

## 5. Keep Controllers Thin

Before:

```js
router.post("/checkout", async (req, res) => {
  const total = req.body.items.reduce((sum, item) => sum + item.price, 0);
  inventory[item.id] -= item.qty;
  orders.push({ total });
  res.json({ total });
});
```

After:

```js
async function checkout(req, res, next) {
  try {
    const result = checkoutModel.create(req.body);
    res.status(201).json(result);
  } catch (error) {
    next(error);
  }
}
```

## 6. Replace Mutable Global State

Before:

```python
current_user = None
orders = []
```

After:

```python
def create_app(settings=None):
    app = Flask(__name__)
    app.config.from_mapping(settings.to_flask_config())
    return app
```

Use request-local framework primitives, databases, repositories, or injected dependencies.

## 7. Centralize Error Handling

Before:

```js
res.status(500).json({ error: err.stack });
```

After:

```js
function errorHandler(err, req, res, next) {
  const status = err.statusCode || 500;
  res.status(status).json({ error: err.message || "Internal server error" });
}
```

## 8. Add Request Validation at the Boundary

Before:

```python
quantity = request.json["quantity"]
```

After:

```python
payload = request.get_json(silent=True) or {}
if not isinstance(payload.get("quantity"), int) or payload["quantity"] <= 0:
    raise ValidationError("quantity must be a positive integer")
```

## 9. Replace Deprecated APIs

Before:

```js
const token = new Buffer(secret).toString("base64");
```

After:

```js
const token = Buffer.from(secret).toString("base64");
```

## 10. Preserve Routes with a Routes/View Layer

Before:

```js
app.get("/courses", courseController.index);
```

After:

```js
const router = express.Router();
router.get("/courses", courseController.index);
app.use(router);
```

This keeps HTTP wiring separate from app creation and controller implementation.
