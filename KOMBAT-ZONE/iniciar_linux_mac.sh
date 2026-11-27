#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"
command -v python3 >/dev/null 2>&1 || { echo "Python 3.11 ou superior nao encontrado."; exit 1; }
[ -d .venv ] || python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
[ -f .env ] || [ ! -f .env.example ] || cp .env.example .env
echo "Kombat Zone sera iniciado em http://127.0.0.1:3000"
python app.py
