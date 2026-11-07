# Instruções do Copilot — Doação JD Boavista API

## Visão geral do projeto
API FastAPI para conectar doadores e receptores de itens no bairro JD Boavista.
Repositório: https://github.com/rosamarian-n/doacao-jd-boavista-api

## Estado atual (não confiar no README sem verificar)
- `app/main.py` tem APENAS: `GET /`, `GET /health`, `POST /users`, `GET /users`
- **Não existem** rotas de itens nem de manifestação de interesse
- `POST /users` grava `user.senha` diretamente em `senha_hash` — **bug de segurança**
- `app/database.py` usa URL SQLite fixa, ignorando `DATABASE_URL`
- `frontend/app.js` chama `GET /items` e `POST /items` que retornam 404
- `frontend/app.js` tem fallback silencioso para dados mock — deve ser removido
- `tests/` está vazio
- `Dockerfile` usa `--reload`; `docker-compose.yml` monta o diretório local inteiro

## Tarefas prioritárias (em ordem)
1. **Segurança**: aplicar hash bcrypt/argon2 antes de persistir a senha em `POST /users`.
   Usar `passlib[bcrypt]` com `CryptContext(schemes=["bcrypt"])`.
   Proibido gerar código que grave senha em texto simples, MD5 ou SHA1.
2. **Configuração de banco**: ler `DATABASE_URL` do ambiente em `app/database.py`;
   compatibilizar `postgres://` → `postgresql://` (Render usa o prefixo antigo).
3. **Rotas de itens**: implementar em `app/main.py` (ou novo `app/routers/items.py`):
   - `POST /items` — cria anúncio (título, descrição, categoria, doador_id)
   - `GET /items` — lista com filtros opcionais `?categoria=&status=`
   - `POST /items/{item_id}/interest` — registra manifestação de interesse
   Modelos Pydantic para entrada/saída; modelos SQLAlchemy em `app/models/`.
4. **CORS**: `CORSMiddleware` com `allow_origins=["https://<seu-site>.netlify.app"]`
   e `allow_origins=["http://localhost:5500"]` para desenvolvimento local.
5. **Frontend**: substituir `http://localhost:8000` por `/api` em `frontend/app.js`;
   remover o fallback de dados mock; exibir erro real quando a requisição falhar.
6. **Testes**: adicionar `tests/test_users.py` e `tests/test_items.py` com
   `pytest` + `TestClient(app)`; cobrir hash de senha, criação e listagem de itens.
7. **Docker**: remover `--reload` do `Dockerfile`; no `docker-compose.yml`,
   usar `DATABASE_URL` real e não montar o código-fonte inteiro em produção.

## Regras de código
- Type hints em todas as funções.
- Endpoints usam `Depends(get_db)` para sessão do banco.
- Validação de entrada **sempre** com modelos Pydantic (`BaseModel`).
- Respostas de erro com `HTTPException` e status codes corretos
  (400, 404, 422, 500).
- Nunca retornar `senha_hash` em respostas da API.

## Contrato de API (a ser implementado)