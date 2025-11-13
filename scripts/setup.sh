#!/usr/bin/env bash
#set -e
cd backend
python -m pip install --upgrade pip
pip install -r requirements.txt
python manage.py migrate
python manage.py loaddata trades/fixtures/sample_transactions.json || true
