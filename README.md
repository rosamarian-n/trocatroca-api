# 🤝 Doação JD Boavista API

API RESTful desenvolvida para conectar doadores e receptores de itens no bairro Jardim Boavista. O projeto visa facilitar a logística de doações, permitindo o cadastro de usuários e, futuramente, a gestão de anúncios de itens e manifestação de interesse.

## 🛠️ Tecnologias Utilizadas
Este projeto foi construído com foco em performance, segurança e boas práticas de desenvolvimento:
- **Python 3.13**
- **FastAPI** (Framework web de alta performance)
- **SQLAlchemy 2.1** (ORM para banco de dados)
- **Pydantic** (Validação de dados)
- **Bcrypt / Passlib** (Criptografia de senhas)
- **SQLite / PostgreSQL** (Banco de dados local e produção)
- **Docker** (Containerização)

## ⚙️ Funcionalidades
- [x] Estrutura base com FastAPI e Swagger (OpenAPI).
- [x] Cadastro de usuários com **hash de senha seguro** (Bcrypt).
- [x] Listagem de usuários cadastrados.
- [x] Health Check (`/health`) para monitoramento de status.
- [ ] Criação e listagem de itens para doação *(Em desenvolvimento)*.
- [ ] Sistema de manifestação de interesse *(Em desenvolvimento)*.

## 🚀 Como Executar o Projeto

### Pré-requisitos
- Python 3.10+ instalado.
- Git e Docker (opcional).

### Passo a passo (Ambiente Local)
```bash
# 1. Clone o repositório
git clone https://github.com/rosamarian-n/doacao-jd-boavista-api.git
cd doacao-jd-boavista-api

# 2. Crie e ative um ambiente virtual
python -m venv venv
# Windows: venv\Scripts\activate
# Linux/Mac: source venv/bin/activate

# 3. Instale as dependências
pip install -r requirements.txt

# 4. Configure as variáveis de ambiente
# Crie um arquivo .env na raiz com:
# DATABASE_URL=sqlite:///./app/database.db

# 5. Inicie o servidor
python -m uvicorn app.main:app --reload

```

🐳 Rodando com Docker
docker-compose up --build

  Autora

**Rosamaria Nascimento** — [LinkedIn](https://linkedin.com/in/rosamaria-nascimento)
· [GitHub](https://github.com/rosamarian-n)
