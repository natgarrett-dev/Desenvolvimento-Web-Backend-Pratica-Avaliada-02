# Prática Avaliada 2 — Backend

```
pa2/
├── csharp_api/ProductsApi/   # Exercício 1 (ASP.NET Core)
└── python_api/               # Exercícios 2, 3 e 4 (FastAPI + SQLAlchemy + pytest + JWT)
```

## Exercício 1 — ASP.NET Core (.NET 8)
```bash
cd csharp_api/ProductsApi
dotnet run
# Swagger: https://localhost:<porta>/swagger
```
Teste rápido:
```bash
curl -k -X POST https://localhost:<porta>/api/products -H "Content-Type: application/json" \
  -d '{"name":"Mouse","price":89.9,"stock":5}'
curl -k https://localhost:<porta>/api/products
curl -k https://localhost:<porta>/api/products/1
```

## Exercícios 2, 3 e 4 — Python
```bash
cd python_api
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest -v                                           # Exercício 3
uvicorn app.main:app --reload                       # http://127.0.0.1:8000/docs
```
Fluxo JWT: `POST /auth/register` → `POST /auth/login` (form: username/password) →
usar `Authorization: Bearer <token>` em `POST /products`.

Defina a chave em produção: `export SECRET_KEY=$(openssl rand -hex 32)`.

## Nota sobre uso de IA (exigida no enunciado)
Usei o Claude (Anthropic) como apoio para estruturar o projeto e gerar um primeiro rascunho do código.
Revisei, executei os testes (19 testes pytest passando) e estudei cada parte antes de submeter.
Link da conversa: **<COLE AQUI O LINK COMPARTILHADO DA CONVERSA>**