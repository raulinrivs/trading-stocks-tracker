# Ações - Gestão de Transações de Ações

Projeto completo: Django + DRF (Postgres) backend e frontend em Vue 3 + TypeScript + PrimeVue + Vite.

## 🚀 Features

- ✅ CRUD de transações (BUY, SELL, DIVIDEND)
- ✅ Matching de vendas com compras: **FIFO (padrão)**, LIFO e Custo Médio
- ✅ Endpoint para detalhar P&L de uma venda mostrando compras casadas
- ✅ **OpenAPI/Swagger** com documentação interativa
- ✅ **Docker + docker-compose** para fácil setup
- ✅ **Testes unitários** cobrindo FIFO e Average Cost
- ✅ **Frontend Vue 3** com DataTable, formulário e tela de posições
- ✅ Migrations e fixtures de exemplo

## 📁 Estrutura do Projeto

```
acoes/
├── backend/            # Django + DRF backend
│   ├── acoes/          # Django project (settings, urls, wsgi)
│   ├── trades/         # Django app (models, views, serializers, matching)
│   │   ├── migrations/ # Database migrations
│   │   ├── fixtures/   # Sample data
│   │   └── tests.py    # Unit tests
│   ├── manage.py
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/           # Vue 3 + TypeScript + PrimeVue
│   ├── src/
│   │   ├── components/ # TransactionsList, Form, Positions
│   │   ├── App.vue
│   │   └── main.ts
│   ├── package.json
│   └── Dockerfile
├── docs/               # Documentation
│   ├── SETUP.md        # Setup instructions
│   └── API_EXAMPLES.md # API usage examples
├── scripts/            # Setup and run scripts
└── docker-compose.yml  # Docker orchestration
```

## 🏃 Quick Start

### Opção 1: Com Docker (Recomendado)

```bash
# Subir todos os serviços
docker-compose up --build

# Em outro terminal, rodar migrations e carregar dados
docker-compose exec web python manage.py migrate
docker-compose exec web python manage.py loaddata trades/fixtures/sample_transactions.json
```

**Acesse:**
- Backend API: http://localhost:8000/api/transactions/
- Swagger UI: http://localhost:8000/api/docs/
- Frontend: http://localhost:5173/

### Opção 2: Sem Docker

Veja instruções detalhadas em [`docs/SETUP.md`](docs/SETUP.md)

## 🧪 Rodar Testes

```bash
# Localmente (com virtualenv ativo)
cd backend
python manage.py test trades

# Ou com Docker
docker-compose exec web python manage.py test trades
```

Testes usam SQLite em memória automaticamente.

## 📖 Documentação

- **[docs/SETUP.md](docs/SETUP.md)** - Instruções completas de setup e deploy
- **[docs/API_EXAMPLES.md](docs/API_EXAMPLES.md)** - Exemplos de uso da API

## 🔧 Tecnologias

**Backend:**
- Django 4.2+
- Django REST Framework
- drf-spectacular (OpenAPI)
- PostgreSQL
- Gunicorn

**Frontend:**
- Vue 3
- TypeScript
- Vite
- PrimeVue (UI Components)
- Axios

**DevOps:**
- Docker & Docker Compose
- Bash scripts

## 💡 Highlights

### Matching Engine

Implementa três estratégias de matching:

1. **FIFO (First In, First Out)** - Padrão
2. **LIFO (Last In, First Out)**
3. **Custo Médio (Average Cost)**

Exemplo de uso:
```bash
# FIFO
curl "http://localhost:8000/api/sales/3/pl/?method=FIFO"

# LIFO
curl "http://localhost:8000/api/sales/3/pl/?method=LIFO"

# Custo Médio
curl "http://localhost:8000/api/sales/3/pl/?method=AVG"
```

### Frontend Features

- **DataTable** com paginação para listar transações
- **Formulário** para criar novas transações (BUY/SELL/DIVIDEND)
- **Tela de Posições** mostrando quantidade líquida por símbolo

## 📝 Próximos Passos

- [ ] Autenticação/autorização (JWT)
- [ ] Filtros avançados (por símbolo, data, tipo)
- [ ] Relatórios de P&L por período
- [ ] Suporte a múltiplas moedas
- [ ] Webhooks para eventos de transação
- [ ] Gráficos e visualizações

## 📄 Licença

MIT
