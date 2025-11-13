# Setup e Instruções de Deploy

## Requisitos
- Python 3.11+
- Node 18+
- PostgreSQL (ou Docker)

## Estrutura do Projeto
```
acoes/
├── backend/       # Django + DRF
├── frontend/      # Vue 3 + TypeScript
├── docs/          # Documentação
└── scripts/       # Scripts de setup
```

## Opção 1: Com Docker

```bash
docker-compose up --build
```

Acesse:
- Backend (API): http://localhost:8000/api/
- Swagger: http://localhost:8000/api/docs/
- Frontend: http://localhost:5173/

Para criar as migrations e carregar dados de exemplo:

```bash
docker-compose exec web python manage.py migrate
docker-compose exec web python manage.py loaddata trades/fixtures/sample_transactions.json
```

## Opção 2: Sem Docker

### Backend

1. Configurar virtualenv:
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate  # ou venv\Scripts\activate no Windows
   ```

2. Instalar dependências:
   ```bash
   pip install -r requirements.txt
   ```

3. Configurar banco (PostgreSQL):
   ```bash
   export POSTGRES_DB=acoes
   export POSTGRES_USER=postgres
   export POSTGRES_PASSWORD=postgres
   export POSTGRES_HOST=localhost
   export DEBUG=1
   ```

4. Executar migrations:
   ```bash
   python manage.py migrate
   python manage.py loaddata trades/fixtures/sample_transactions.json
   ```

5. Rodar servidor:
   ```bash
   python manage.py runserver
   ```

### Frontend

1. Instalar dependências:
   ```bash
   cd frontend
   npm install
   ```

2. Rodar dev server:
   ```bash
   npm run dev
   ```

Acesse http://localhost:5173

## Testes

```bash
cd backend
python manage.py test trades
```

O Django automaticamente usa SQLite em memória para testes.

## Endpoints

- `GET /api/transactions/` - Listar transações
- `POST /api/transactions/` - Criar transação
- `GET /api/sales/{id}/pl/?method=FIFO` - Detalhar P&L de uma venda (methods: FIFO, LIFO, AVG)

## Deploy

Para produção:
- Configure `SECRET_KEY` e `DEBUG=0` no settings
- Use um servidor WSGI (gunicorn, uwsgi)
- Configure CORS se frontend em domínio diferente
- Use docker-compose ou serviço de hosting (Heroku, AWS, etc)

