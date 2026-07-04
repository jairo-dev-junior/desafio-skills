# Desafio Skills - Auditoria e Refatoracao Arquitetural

Projeto entregue para o desafio de criação de uma Skill de auditoria arquitetural e refatoração MVC. A solução usa o formato Claude Code em `.claude/skills/refactor-arch/`, com `SKILL.md` e arquivos Markdown de referência.

## Analise Manual

### Projeto 1: `code-smells-project`

| Severidade | Evidencia | Problema | Justificativa |
| --- | --- | --- | --- |
| CRITICAL | `models.py:1-350` | God file | Misturava SQL, validacao, regras de pedido e formatacao de resposta. |
| CRITICAL | `app.py:8` | Secret hardcoded | Chave de sessao ficava versionada e reutilizada em ambientes. |
| HIGH | `controllers.py:24-110` | Logica de negocio em controllers | Checkout calculava total e alterava estoque dentro da camada HTTP. |
| MEDIUM | `controllers.py:53-65` | Validacao ausente | Payloads invalidos podiam gerar 500 ou dados inconsistentes. |
| MEDIUM | `models.py:201-225` | Padrao N+1 | Busca de produtos ocorria dentro do loop de itens do pedido. |
| LOW | `models.py:230` | Magic strings | Status de pedido espalhado como literal. |
| LOW | `controllers.py:10-20` | Nomes genericos | Funcoes sem intencao de dominio dificultavam navegacao. |

### Projeto 2: `ecommerce-api-legacy`

| Severidade | Evidencia | Problema | Justificativa |
| --- | --- | --- | --- |
| CRITICAL | `src/GodManager.js:1-420` | God manager | Checkout, armazenamento, descontos e formatacao ficavam no mesmo modulo. |
| HIGH | `src/app.js:38-96` | Regra de checkout na rota | O endpoint fazia validacao, preco, reserva e matricula diretamente. |
| HIGH | `src/GodManager.js:12-40` | Estado global mutavel | Arrays globais eram mutados por requisicoes. |
| MEDIUM | `src/utils.js:7` | API deprecated | Uso de `new Buffer(secret)`. |
| MEDIUM | `src/app.js:42-48` | Validacao ausente | `userId` e `courseId` eram consumidos sem checagem de tipo. |
| LOW | `src/GodManager.js:188` | Magic coupon | Cupom e desconto ficavam embutidos no fluxo. |
| LOW | `src/GodManager.js:1` | Nome ruim | O proprio nome reforcava a falta de fronteira arquitetural. |

### Projeto 3: `task-manager-api`

| Severidade | Evidencia | Problema | Justificativa |
| --- | --- | --- | --- |
| HIGH | `routes/tasks.py:18-82` | SQL e regras em rotas | Projeto parcialmente organizado ainda misturava camadas. |
| HIGH | `database.py:7-19` | Conexao global mutavel | Ciclo de vida do banco nao seguia contexto Flask. |
| MEDIUM | `routes/tasks.py:35-43` | Validacao incompleta | Prioridade aceitava qualquer valor. |
| MEDIUM | `app.py:30-45` | Erros inconsistentes | Cada rota podia responder erros em formato diferente. |
| MEDIUM | `requirements.txt:1` | Scan de deprecated APIs | Nenhuma API Flask deprecated detectada, mas a checagem foi incluida. |
| LOW | `models/task.py:28` | Magic strings | Status de tarefa repetidos como literais. |
| LOW | `services/task_service.py:10-40` | Nomenclatura inconsistente | Mistura de termos em portugues e ingles. |

## Construcao da Skill

A skill fica em `.claude/skills/refactor-arch/` dentro dos tres projetos. O `SKILL.md` define tres fases obrigatorias:

1. **Analise**: detectar linguagem, framework, dependencias, dominio, arquitetura e entidades.
2. **Auditoria**: cruzar o codigo com o catalogo de anti-patterns, gerar relatorio ordenado por severidade e pedir confirmacao.
3. **Refatoracao**: aplicar MVC, preservar endpoints e validar boot + smoke tests.

Os arquivos de referencia foram separados para manter a skill reutilizavel:

- `project-analysis.md`: heuristicas de deteccao de stack e dominio.
- `anti-pattern-catalog.md`: 14 anti-patterns com severidades CRITICAL, HIGH, MEDIUM e LOW, incluindo APIs deprecated.
- `report-template.md`: formato padronizado do relatorio.
- `mvc-guidelines.md`: responsabilidades de Models, Views/Routes, Controllers, config e middlewares.
- `refactoring-playbook.md`: 10 transformacoes concretas com exemplos antes/depois.
- `validation.md`: comandos e criterios de validacao por Flask e Express.

A skill e agnostica de tecnologia porque descreve responsabilidades arquiteturais e sinais de deteccao, nao nomes fixos de arquivos. Onde a implementacao difere, as referencias trazem variantes Flask e Express.

## Resultados

| Projeto | Antes | Depois | Relatorio |
| --- | --- | --- | --- |
| `code-smells-project` | Flask monolitico com god file | Flask MVC com app factory, models, controllers, views e middleware | `reports/audit-project-1.md` |
| `ecommerce-api-legacy` | Express com GodManager e checkout na rota | Express MVC em `src/` com controllers, models e error handler | `reports/audit-project-2.md` |
| `task-manager-api` | Flask parcialmente organizado com rotas pesadas | Flask MVC com validacao separada e DB por contexto | `reports/audit-project-3.md` |

### Checklist de Validacao

| Criterio | Projeto 1 | Projeto 2 | Projeto 3 |
| --- | --- | --- | --- |
| Linguagem detectada corretamente | OK | OK | OK |
| Framework detectado corretamente | OK | OK | OK |
| Dominio descrito corretamente | OK | OK | OK |
| Minimo de 5 findings | OK | OK | OK |
| Pelo menos 1 CRITICAL ou HIGH | OK | OK | OK |
| Deprecated API considerada | OK | OK | OK |
| Estrutura MVC criada | OK | OK | OK |
| Config sem segredo hardcoded | OK | OK | OK |
| Models abstraem dados | OK | OK | OK |
| Routes/Views separadas | OK | OK | OK |
| Controllers concentram fluxo | OK | OK | OK |
| Error handling centralizado | OK | OK | OK |
| Entry point claro | OK | OK | OK |
| Aplicacao inicia sem erros | OK | OK | OK |
| Endpoints respondem | OK | OK | OK |

Logs esperados apos validacao:

```text
code-smells-project: /health 200, /produtos 200, /usuarios 200, /pedidos 200
ecommerce-api-legacy: boot ok, /health 200, /courses 200, /checkout 201
task-manager-api: /health 200, /tasks 200, POST /tasks 201, PATCH /tasks/1/complete 200
```

## Como Executar

Pre-requisitos:

- Python 3.11+ recomendado.
- Node.js 18+ recomendado.
- Claude Code para executar `claude "/refactor-arch"` usando a skill no formato solicitado.

Executar a skill em cada projeto:

```bash
cd code-smells-project
claude "/refactor-arch"

cd ../ecommerce-api-legacy
claude "/refactor-arch"

cd ../task-manager-api
claude "/refactor-arch"
```

Validar os projetos refatorados:

```bash
python -m venv .venv
. .venv/bin/activate

cd code-smells-project
python -m pip install -r requirements.txt
python -m py_compile app.py database.py config/settings.py controllers/*.py models/*.py views/*.py middlewares/*.py
python - <<'PY'
from app import create_app
client = create_app().test_client()
for path in ["/health", "/produtos", "/usuarios", "/pedidos"]:
    response = client.get(path)
    print(path, response.status_code)
PY

cd ../ecommerce-api-legacy
npm install
npm run validate

cd ../task-manager-api
python -m pip install -r requirements.txt
python -m py_compile app.py database.py config/settings.py controllers/*.py models/*.py services/*.py views/*.py middlewares/*.py
python - <<'PY'
from app import create_app
client = create_app().test_client()
print("/health", client.get("/health").status_code)
print("/tasks", client.get("/tasks").status_code)
print("POST /tasks", client.post("/tasks", json={"titulo": "Nova", "usuario_id": 1}).status_code)
print("PATCH /tasks/1/complete", client.patch("/tasks/1/complete").status_code)
PY
```
