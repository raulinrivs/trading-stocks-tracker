#!/usr/bin/env bash
# Script para setup inicial do backend após o build

set -e

echo "🔧 Instalando dependências..."
pip install --no-cache-dir -r requirements.txt

echo "📦 Coletando arquivos estáticos..."
python manage.py collectstatic --noinput

echo "🗄️  Rodando migrations..."
python manage.py migrate

echo "👤 Criando superusuário (se não existir)..."
python manage.py shell << EOF
from django.contrib.auth import get_user_model
User = get_user_model()
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
    print('Superusuário criado: admin / admin123')
else:
    print('Superusuário já existe')
EOF

echo "📝 Carregando fixtures..."
python manage.py loaddata trades/fixtures/sample_transactions.json || true

echo "✅ Setup concluído!"
