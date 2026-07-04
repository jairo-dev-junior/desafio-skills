from models.task_model import TaskError


def validate_create_payload(payload: dict) -> dict:
    titulo = payload.get("titulo")
    usuario_id = payload.get("usuario_id")
    prioridade = payload.get("prioridade", "medium")

    if not isinstance(titulo, str) or not titulo.strip():
        raise TaskError("titulo e obrigatorio")
    if not isinstance(usuario_id, int):
        raise TaskError("usuario_id deve ser inteiro")
    if not isinstance(prioridade, str):
        raise TaskError("prioridade deve ser texto")

    return {
        "titulo": titulo.strip(),
        "descricao": payload.get("descricao", ""),
        "usuario_id": usuario_id,
        "prioridade": prioridade,
    }
