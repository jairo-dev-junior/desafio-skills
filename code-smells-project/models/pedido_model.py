from database import get_db
from models.produto_model import ProdutoModel
from models.usuario_model import UsuarioModel


class DomainError(Exception):
    status_code = 400


class NotFoundError(DomainError):
    status_code = 404


class PedidoModel:
    @staticmethod
    def list_all() -> list[dict]:
        rows = get_db().execute(
            """
            SELECT p.id, p.usuario_id, u.nome AS usuario_nome, p.total, p.status
            FROM pedidos p
            JOIN usuarios u ON u.id = p.usuario_id
            ORDER BY p.id
            """
        ).fetchall()
        return [dict(row) for row in rows]

    @staticmethod
    def create(usuario_id: int, itens: list[dict]) -> dict:
        usuario = UsuarioModel.find_by_id(usuario_id)
        if not usuario:
            raise NotFoundError("usuario nao encontrado")
        if not itens:
            raise DomainError("pedido deve conter ao menos um item")

        db = get_db()
        total = 0.0
        normalized_items = []

        for item in itens:
            produto_id = item["produto_id"]
            quantidade = item["quantidade"]
            produto = ProdutoModel.find_by_id(produto_id)
            if not produto:
                raise NotFoundError(f"produto {produto_id} nao encontrado")
            if produto["estoque"] < quantidade:
                raise DomainError(f"estoque insuficiente para produto {produto_id}")

            total += produto["preco"] * quantidade
            normalized_items.append((produto, quantidade))

        cursor = db.execute(
            "INSERT INTO pedidos (usuario_id, total, status) VALUES (?, ?, ?)",
            (usuario_id, total, "confirmado"),
        )
        pedido_id = cursor.lastrowid

        for produto, quantidade in normalized_items:
            db.execute(
                """
                INSERT INTO itens_pedido
                    (pedido_id, produto_id, quantidade, preco_unitario)
                VALUES (?, ?, ?, ?)
                """,
                (pedido_id, produto["id"], quantidade, produto["preco"]),
            )
            ProdutoModel.decrement_stock(produto["id"], quantidade)

        db.commit()
        return {
            "id": pedido_id,
            "usuario_id": usuario_id,
            "total": round(total, 2),
            "status": "confirmado",
        }
