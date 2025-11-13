# 🎯 Guia Rápido de Uso

## 1️⃣ Iniciar o Projeto

```bash
# Método mais rápido
./quickstart.sh

# Ou manualmente com Docker
docker-compose up -d --build
docker-compose exec web python manage.py migrate
docker-compose exec web python manage.py loaddata trades/fixtures/sample_transactions.json
```

## 2️⃣ Acessar a Aplicação

**Backend:**
- API: http://localhost:8000/api/transactions/
- Swagger UI: http://localhost:8000/api/docs/ 👈 **Comece aqui!**
- Admin Django: http://localhost:8000/admin/

**Frontend:**
- Interface Vue: http://localhost:5173/

## 3️⃣ Testar a API (via Swagger)

1. Acesse http://localhost:8000/api/docs/
2. Expanda `POST /api/transactions/` 
3. Clique em "Try it out"
4. Use este exemplo:

```json
{
  "symbol": "PETR4",
  "type": "BUY",
  "quantity": "100",
  "price": "28.50",
  "trade_date": "2025-01-15T10:00:00Z"
}
```

5. Clique em "Execute"

## 4️⃣ Criar um Cenário Completo

### Passo 1: Criar compras
```bash
# Compra 1
curl -X POST http://localhost:8000/api/transactions/ \
  -H "Content-Type: application/json" \
  -d '{"symbol":"VALE3","type":"BUY","quantity":"100","price":"65.00","trade_date":"2025-01-01T10:00:00Z"}'

# Compra 2
curl -X POST http://localhost:8000/api/transactions/ \
  -H "Content-Type: application/json" \
  -d '{"symbol":"VALE3","type":"BUY","quantity":"50","price":"70.00","trade_date":"2025-02-01T10:00:00Z"}'
```

### Passo 2: Criar venda
```bash
curl -X POST http://localhost:8000/api/transactions/ \
  -H "Content-Type: application/json" \
  -d '{"symbol":"VALE3","type":"SELL","quantity":"120","price":"80.00","trade_date":"2025-03-01T10:00:00Z"}'
```

Resposta:
```json
{
  "id": 3,
  "symbol": "VALE3",
  "type": "SELL",
  "quantity": "120.00000000",
  "price": "80.00000000",
  "trade_date": "2025-03-01T10:00:00Z",
  "metadata": {}
}
```

### Passo 3: Calcular P&L da venda (FIFO)
```bash
curl "http://localhost:8000/api/sales/3/pl/?method=FIFO"
```

Resposta:
```json
{
  "sell_id": 3,
  "symbol": "VALE3",
  "sell_quantity": "120.00000000",
  "sell_price": "80.00000000",
  "total_proceeds": "9600.00000000",
  "total_cost": "7900.00000000",
  "total_pnl": "1700.00000000",
  "matches": [
    {
      "buy_id": 1,
      "quantity": "100.00000000",
      "buy_price": "65.00000000",
      "proceeds": "8000.00000000",
      "cost": "6500.00000000",
      "pnl": "1500.00000000"
    },
    {
      "buy_id": 2,
      "quantity": "20.00000000",
      "buy_price": "70.00000000",
      "proceeds": "1600.00000000",
      "cost": "1400.00000000",
      "pnl": "200.00000000"
    }
  ]
}
```

**Interpretação:**
- Vendeu 120 ações a R$ 80,00 = R$ 9.600,00 (receita)
- Casou com:
  - 100 ações da compra 1 (R$ 65,00) = R$ 6.500,00
  - 20 ações da compra 2 (R$ 70,00) = R$ 1.400,00
- Custo total: R$ 7.900,00
- **Lucro (P&L): R$ 1.700,00** 💰

### Passo 4: Testar LIFO
```bash
curl "http://localhost:8000/api/sales/3/pl/?method=LIFO"
```

Com LIFO, casa primeiro com as compras mais recentes.

### Passo 5: Testar Custo Médio
```bash
curl "http://localhost:8000/api/sales/3/pl/?method=AVG"
```

Calcula preço médio ponderado: (100×65 + 50×70) / 150 = R$ 66,67

## 5️⃣ Usar o Frontend

1. Acesse http://localhost:5173/
2. Clique em **"Transações"** para ver todas
3. Clique em **"Nova"** para adicionar transação
4. Clique em **"Posições"** para ver resumo

## 6️⃣ Rodar Testes

```bash
# Com Docker
docker-compose exec web python manage.py test trades --settings=acoes.test_settings

# Sem Docker (com venv ativo)
python manage.py test trades --settings=acoes.test_settings
```

Resultado esperado:
```
Found 2 test(s).
..
----------------------------------------------------------------------
Ran 2 tests in 0.003s

OK
```

## 7️⃣ Parar os Serviços

```bash
# Parar containers
docker-compose down

# Parar e remover volumes (limpa BD)
docker-compose down -v
```

## 🔧 Troubleshooting

### Erro de conexão com BD
```bash
# Verificar status dos containers
docker-compose ps

# Ver logs
docker-compose logs web
docker-compose logs db
```

### Resetar banco de dados
```bash
docker-compose down -v
docker-compose up -d
docker-compose exec web python manage.py migrate
docker-compose exec web python manage.py loaddata trades/fixtures/sample_transactions.json
```

### Frontend não carrega
```bash
# Verificar logs
docker-compose logs frontend

# Reinstalar dependências
docker-compose exec frontend npm install
```

## 📊 Dados de Exemplo

O arquivo `trades/fixtures/sample_transactions.json` contém:

1. **Compra 1:** ABC, 100 ações @ R$ 10,00 (01/01/2025)
2. **Compra 2:** ABC, 50 ações @ R$ 12,00 (01/02/2025)
3. **Venda 1:** ABC, 120 ações @ R$ 15,00 (01/03/2025)

Use a venda (ID=3) para testar os métodos de matching!

## 🎓 Conceitos

### FIFO (First In, First Out)
Casa vendas com as compras mais antigas primeiro. Método padrão.

### LIFO (Last In, First Out)
Casa vendas com as compras mais recentes primeiro.

### Custo Médio
Calcula preço médio ponderado de todas as compras e usa para todas as vendas.

## 🚀 Próximos Passos

Explore:
- Admin Django em http://localhost:8000/admin/
- Swagger para testar todos os endpoints
- Frontend para experiência completa
- Código fonte para entender a implementação
