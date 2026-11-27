# Mortal Kombat — Kombat Zone

Mini rede social desenvolvida em Flask para a atividade de Programação Web 3. A interface foi redesenhada como uma arena da Kombat Zone, inspirada em Mortal Kombat, Earthrealm e Outworld, com paleta noturna, vermelho de combate, dourado metálico e tipografia de torneio.

## Requisitos atendidos

- Cadastro de kombatentes com nome de batalha, e-mail e senha protegida por `generate_password_hash(..., method="scrypt")`.
- Login com `check_password_hash`, sessão (`usuario_id`, `usuario_nome`, `usuario_email`) e middleware `before_request`.
- MySQL com SQLAlchemy e driver PyMySQL.
- Upload de PNG, JPG, JPEG e GIF com nome gerado por `uuid.uuid4()` em `static/uploads`.
- Feed da Kombat Zone em ordem decrescente com autor, imagem, legenda e data.
- Chat coletivo em tempo real com Flask-SocketIO, eventos `join`, `msg` e `showmsg`, envio por botão ou Enter.
- Bônus: curtidas, comentários e execução de Fatality pelo autor da publicação.

## Preparar o MySQL

```sql
CREATE DATABASE mortal_kombat CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

A aplicação usa `root` sem senha em `localhost:3306` por padrão. Para outro ambiente:

```bash
export MYSQL_HOST=localhost
export MYSQL_PORT=3306
export MYSQL_USER=root
export MYSQL_PASSWORD=sua_senha
export MYSQL_DATABASE=mortal_kombat
```

## Executar

```bash
python -m venv .venv
source .venv/bin/activate       # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
python app.py
```

Abra `http://localhost:5000`, escolha seu kombatente e entre na Kombat Zone. As tabelas são criadas automaticamente pelo SQLAlchemy na primeira execução.
