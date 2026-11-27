# Abrir o Kombat Zone no PC

## Windows

Instale Python 3.11 ou superior e MySQL 8. Crie o banco `mortal_kombat` e execute no PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

## Linux ou macOS

Instale Python 3.11 ou superior e MySQL 8. Crie o banco `mortal_kombat` e execute no terminal:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Acesse http://127.0.0.1:3000.

O aplicativo cria as tabelas automaticamente na primeira execução. Não coloque senhas reais no GitHub: use `.env` apenas localmente; ele está ignorado pelo Git.
