# Abrir o Kombat Zone no PC

## Windows

1. Instale Python 3.11 ou superior e MySQL 8.
2. Crie o banco `mortal_kombat` no MySQL.
3. Se necessário, edite o arquivo `.env` com os dados do MySQL.
4. Dê dois cliques em `iniciar_windows.bat`.
5. Acesse http://127.0.0.1:3000.

## Linux ou macOS

1. Instale Python 3.11 ou superior e MySQL 8.
2. Crie o banco `mortal_kombat` no MySQL.
3. Torne o script executável: `chmod +x iniciar_linux_mac.sh`.
4. Execute `./iniciar_linux_mac.sh`.
5. Acesse http://127.0.0.1:3000.

O aplicativo cria as tabelas automaticamente na primeira execução. Não coloque senhas reais no GitHub: use `.env` apenas localmente; ele está ignorado pelo Git.
