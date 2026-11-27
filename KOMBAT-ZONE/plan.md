# Mortal Kombat — Kombat Zone

## Implementação

A aplicação usa Flask, Flask-SQLAlchemy, MySQL via PyMySQL e Flask-SocketIO. `DATABASE_URL` é usado em produção pelo WebDev; variáveis `MYSQL_*` permanecem como fallback local. O feed é servido por Jinja, com autenticação, upload, curtidas, comentários e chat em tempo real.

O modelo `Personagem` alimenta um roster inicial com Scorpion, Sub-Zero, Raiden, Liu Kang, Kitana, Mileena e Johnny Cage. Cada personagem recebe uma publicação seed com título, reino, cor, avatar textual e contagem inicial de curtidas. Publicações novas podem ser associadas a um personagem ou ao perfil do kombatente.

Uploads são gravados em `static/uploads` para atender ao exercício e também em `Post.imagem_binario` no MySQL. A rota `/media/<filename>` serve o conteúdo persistido, evitando perda quando o container é substituído.

## Design

- **Movimentos:** interface de feed híbrida entre Instagram, Tumblr, Twitter e TikTok, reinterpretada como uma arena Mortal Kombat.
- **Princípios:** autoria evidente, rolagem social, ações rápidas e identidade visual por personagem.
- **Cores:** fundo noturno de Earthrealm/Outworld, vermelho de combate, dourado metálico e uma cor própria para cada kombatente.
- **Layout:** cabeçalho de torneio, roster horizontal de personagens e feed vertical com cards sociais.
- **Assinaturas:** avatares circulares com siglas, selo de verificação, reino/título do personagem e ações Curtir, Comentar, Repostar e Compartilhar.
- **Interações:** cada post exibe autor, título, reino, data, imagem, legenda e contagem de curtidas; o usuário pode curtir, comentar, publicar e compartilhar.
- **Voz:** direta, competitiva e fiel ao vocabulário de Mortal Kombat: FIGHT, Fatality, Earthrealm, Outworld e Kombat Zone.
