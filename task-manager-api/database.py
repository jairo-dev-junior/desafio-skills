import sqlite3
from pathlib import Path

from flask import current_app, g


SCHEMA = """
CREATE TABLE IF NOT EXISTS usuarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS tarefas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    titulo TEXT NOT NULL,
    descricao TEXT NOT NULL DEFAULT '',
    status TEXT NOT NULL,
    prioridade TEXT NOT NULL,
    usuario_id INTEGER NOT NULL,
    FOREIGN KEY (usuario_id) REFERENCES usuarios(id)
);
"""


def get_db() -> sqlite3.Connection:
    if "db" not in g:
        database_path = current_app.config["DATABASE_PATH"]
        if database_path != ":memory:":
            Path(database_path).parent.mkdir(parents=True, exist_ok=True)
        connection = sqlite3.connect(database_path)
        connection.row_factory = sqlite3.Row
        g.db = connection
    return g.db


def close_db(_error=None) -> None:
    connection = g.pop("db", None)
    if connection is not None:
        connection.close()


def init_db(app) -> None:
    with app.app_context():
        db = get_db()
        db.executescript(SCHEMA)
        seed_data(db)
        db.commit()


def seed_data(db: sqlite3.Connection) -> None:
    user_count = db.execute("SELECT COUNT(*) FROM usuarios").fetchone()[0]
    if user_count:
        return

    db.execute(
        "INSERT INTO usuarios (nome, email) VALUES (?, ?)",
        ("Marina Costa", "marina@example.com"),
    )
    db.executemany(
        """
        INSERT INTO tarefas (titulo, descricao, status, prioridade, usuario_id)
        VALUES (?, ?, ?, ?, ?)
        """,
        [
            ("Revisar arquitetura", "Separar camadas MVC", "open", "high", 1),
            ("Adicionar validacao", "Validar payloads da API", "open", "medium", 1),
        ],
    )
