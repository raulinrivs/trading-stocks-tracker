# API Examples

## Criar transações

```bash
# Compra 1
curl -X POST http://localhost:8000/api/transactions/ \
  -H "Content-Type: application/json" \
  -d '{
    "symbol": "AAPL",
    "type": "BUY",
    "quantity": 100,
    "price": 150.00,
    "trade_date": "2025-01-15T10:00:00Z"
  }'

# Compra 2
curl -X POST http://localhost:8000/api/transactions/ \
  -H "Content-Type: application/json" \
  -d '{
    "symbol": "AAPL",
    "type": "BUY",
    "quantity": 50,
    "price": 160.00,
    "trade_date": "2025-02-01T10:00:00Z"
  }'

# Venda (matching)
curl -X POST http://localhost:8000/api/transactions/ \
  -H "Content-Type: application/json" \
  -d '{
    "symbol": "AAPL",
    "type": "SELL",
    "quantity": 120,
    "price": 180.00,
    "trade_date": "2025-03-01T10:00:00Z"
  }'
```

## Listar transações

```bash
curl http://localhost:8000/api/transactions/
```

## Calcular P&L detalhado de uma venda

### FIFO (padrão)
```bash
curl "http://localhost:8000/api/sales/3/pl/?method=FIFO"
```

Exemplo de resposta:
```json
{
  "sell_id": 3,
  "symbol": "AAPL",
  "sell_quantity": "120",
  "sell_price": "180.00",
  "total_proceeds": "21600.00",
  "total_cost": "16000.00",
  "total_pnl": "5600.00",
  "matches": [
    {
      "buy_id": 1,
      "quantity": "100",
      "buy_price": "150.00",
      "proceeds": "18000.00",
      "cost": "15000.00",
      "pnl": "3000.00"
    },
    {
      "buy_id": 2,
      "quantity": "20",
      "buy_price": "160.00",
      "proceeds": "3600.00",
      "cost": "3200.00",
      "pnl": "400.00"
    }
  ]
}
```

### LIFO
```bash
curl "http://localhost:8000/api/sales/3/pl/?method=LIFO"
```

### Custo Médio
```bash
curl "http://localhost:8000/api/sales/3/pl/?method=AVG"
```

## Acessar Swagger UI

Abra no navegador: http://localhost:8000/api/docs/

## Rodar testes unitários

```bash
python manage.py test trades --settings=acoes.test_settings
```

Os testes validam:
- Matching FIFO com múltiplas compras
- Matching com custo médio
