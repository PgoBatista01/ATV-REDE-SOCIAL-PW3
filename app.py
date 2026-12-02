import os
from datetime import datetime, timezone, timedelta
from ipaddress import ip_address
from urllib.parse import quote_plus
from flask import Flask, request
from flask.sessions import SecureCookieSessionInterface
from werkzeug.security import generate_password_hash
from flask_socketio import SocketIO
from sqlalchemy.engine import make_url
from models.database import db, Personagem, Post, Usuario, Comentario
from controllers import routes, chat, social, lore
from controllers.kombat_catalog import (CHECKLIST_POSTS, IDEAS_100, RELATION_POST_ASSETS,
                                        RELATION_POST_CAPTIONS, POST_ASSETS, asset_for_item,
                                        asset_for_name, caption_for_item, section_for_number)

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
mysql_user = os.environ.get("MYSQL_USER", "root")
mysql_password = quote_plus(os.environ.get("MYSQL_PASSWORD", ""))
mysql_host = os.environ.get("MYSQL_HOST", "localhost")
mysql_port = os.environ.get("MYSQL_PORT", "3306")
mysql_database = os.environ.get("MYSQL_DATABASE", "mortal_kombat")
database_url = os.environ.get("DATABASE_URL")
if database_url and database_url.startswith("mysql://"):
    database_url = "mysql+pymysql://" + database_url[len("mysql://"):]
engine_options = {
    "pool_pre_ping": True,
    "pool_recycle": 240,
    "pool_timeout": 30,
}
if database_url:
    parsed_database_url = make_url(database_url)
    database_query = dict(parsed_database_url.query)
    ssl_option = database_query.pop("ssl", None)
    database_query.pop("sslmode", None)
    database_query.pop("tls", None)
    database_url = parsed_database_url.set(query=database_query).render_as_string(hide_password=False)
    if ssl_option is not None:
        engine_options["connect_args"] = {"ssl": {}}

app = Flask(__name__, template_folder="views")
https_setting = os.environ.get("KOMBAT_PUBLIC_HTTPS")
public_https = https_setting == "1" if https_setting is not None else None


class AdaptiveSessionInterface(SecureCookieSessionInterface):
    """Usa Secure apenas quando a requisição realmente chega por HTTPS."""

    @staticmethod
    def _is_local_request():
        host = request.host.split(":", 1)[0].casefold()
        if host in {"localhost", "localhost.localdomain", "127.0.0.1", "::1"}:
            return True
        try:
            return ip_address(host).is_private
        except ValueError:
            return False

    def get_cookie_secure(self, app):
        if self._is_local_request():
            return False
        if public_https is not None:
            return public_https
        return request.is_secure

    def get_cookie_samesite(self, app):
        if self._is_local_request():
            return "Lax"
        if public_https is not None:
            return "None" if public_https else "Lax"
        return "None" if request.is_secure else "Lax"


app.session_interface = AdaptiveSessionInterface()
app.config.update(
    SECRET_KEY=os.environ.get("SECRET_KEY", "mk-kombat-zone-chave-local"),
    SQLALCHEMY_DATABASE_URI=database_url or f"mysql+pymysql://{mysql_user}:{mysql_password}@{mysql_host}:{mysql_port}/{mysql_database}?charset=utf8mb4",
    SQLALCHEMY_ENGINE_OPTIONS=engine_options,
    SQLALCHEMY_TRACK_MODIFICATIONS=False,
    PERMANENT_SESSION_LIFETIME=3600,
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="None" if public_https else "Lax",
    SESSION_COOKIE_SECURE=public_https if public_https is not None else False,
    UPLOAD_FOLDER=os.path.join(BASE_DIR, "static", "uploads"),
    MAX_CONTENT_LENGTH=16 * 1024 * 1024,
)

socketio = SocketIO(app, cors_allowed_origins="*", async_mode="threading")
db.init_app(app)
routes.init_app(app)
social.init_app(app)
chat.init_app(socketio)
lore.init_app(app)


def seed_kombat_zone():
    roster = [
        ("Scorpion", "Hanzo Hasashi", "Shirai Ryu", "SC", "#d84a32", "GET OVER HERE!"),
        ("Sub-Zero", "Grande Mestre Lin Kuei", "Earthrealm", "SZ", "#4ca8d8", "ICE IN HIS VEINS"),
        ("Raiden", "Deus do Trovão", "Earthrealm", "RA", "#d5a84d", "PROTECT EARTHREALM"),
        ("Liu Kang", "Deus do Fogo", "Earthrealm", "LK", "#dd7044", "THE FIRE OF LIFE"),
        ("Kitana", "Princesa de Edenia", "Edenia", "KI", "#53b8b2", "FAN OF JUSTICE"),
        ("Mileena", "Imperatriz de Outworld", "Outworld", "MI", "#c452a3", "TARKATAN FURY"),
        ("Johnny Cage", "Estrela de Hollywood", "Earthrealm", "JC", "#8bc34a", "CAGE WITH THE WIN"),
        ("Jade", "Guardiã de Edenia", "Edenia", "JA", "#55a66b", "SHADOW AND STEEL"),
        ("Kung Lao", "Monge Shaolin", "Earthrealm", "KL", "#d8bd83", "HAT TRICK"),
        ("Sonya Blade", "General das Forças Especiais", "Earthrealm", "SB", "#b5a0a0", "SPECIAL FORCES"),
        ("Kenshi", "Espadachim cego", "Earthrealm", "KE", "#bd5252", "SENTO'S WILL"),
        ("Shang Tsung", "Feiticeiro de Outworld", "Outworld", "ST", "#9b70bd", "YOUR SOUL IS MINE"),
        ("Shao Kahn", "Imperador de Outworld", "Outworld", "SK", "#a94c43", "BOW TO THE KAHN"),
    ]
    existentes = {p.nome: p for p in Personagem.query.all()}
    for nome, titulo, reino, sigla, cor, descricao in roster:
        if nome not in existentes:
            personagem = Personagem(nome=nome, titulo=titulo, reino=reino, sigla=sigla, cor=cor, descricao=descricao)
            db.session.add(personagem)
            existentes[nome] = personagem
    db.session.flush()

    # Publicações de demonstração são adicionadas somente quando ainda não existem.
    if Post.query.count() < 15:
        conteudos = {
            "Scorpion": [
                ("A chama do Shirai Ryu continua acesa. Quem está pronto para o próximo desafio? 🔥 #GETOVERHERE", 1240),
                ("Treino intenso hoje. A vingança não define meu caminho; a honra define.", 932),
            ],
            "Sub-Zero": [
                ("Disciplina é a arma mais poderosa dos Lin Kuei. ❄️", 987),
                ("Uma mente fria vence até a batalha mais quente.", 754),
            ],
            "Raiden": [("Os reinos precisam de equilíbrio. Protegerei Earthrealm a qualquer custo. ⚡", 2180)],
            "Liu Kang": [("O fogo da vida ilumina o caminho. Lutem com coragem!", 1760)],
            "Kitana": [("Por Edenia! Minha lealdade jamais será quebrada. 💙", 1532)],
            "Mileena": [("Que comecem os jogos. Outworld terá uma nova era! 💜", 2033)],
            "Johnny Cage": [("Mais um dia salvando o mundo. Cadê minha câmera? 😎", 865)],
            "Jade": [("A lealdade é conquistada em cada batalha. Edenia está protegida. 💚", 1104)],
            "Kung Lao": [("Precisão, velocidade e um chapéu afiado. Shaolin até o fim! 🥋", 846)],
            "Sonya Blade": [("Relatório da missão: objetivo cumprido. Forças Especiais, em formação!", 1290)],
            "Kenshi": [("Nem toda visão depende dos olhos. Sento guia minha lâmina.", 978)],
            "Shang Tsung": [("As almas revelam segredos que os vivos jamais conhecerão... 🐍", 1875)],
            "Shao Kahn": [("Ajoelhem-se diante do verdadeiro poder de Outworld!", 2450)],
        }
        agora = datetime.now(timezone.utc)
        indice = 0
        for nome, publicacoes in conteudos.items():
            personagem = existentes[nome]
            for legenda, curtidas in publicacoes:
                if Post.query.filter_by(personagem_id=personagem.id).count() == 0 or nome in ("Scorpion", "Sub-Zero"):
                    db.session.add(Post(personagem_id=personagem.id, legenda=legenda,
                                        curtidas_iniciais=curtidas,
                                        data_post=agora - timedelta(hours=indice * 2)))
                    indice += 1
        db.session.commit()



def seed_checklist_content():
    """Sincroniza personagens, posts e conversas da Kombat Zone de forma idempotente."""
    from controllers.kombat_catalog import has_profile_asset, profile_name_for_item

    personagens = {p.nome: p for p in Personagem.query.all()}
    profile_overrides = {
        "Kitana Revenant": ("@Kitana_Imperatriz", "Imperatriz do Submundo"),
        "Liu Kang Revenant": ("@LiuKang_Imperador", "Imperador do Submundo"),
    }
    for item in CHECKLIST_POSTS:
        nome = profile_name_for_item(item)
        if nome not in personagens:
            reino, cor = section_for_number(item["num"])
            titulo, descricao = profile_overrides.get(nome, (f"@{item['handle']}", item["material"][:255]))
            sigla = "".join(ch for ch in nome.upper() if ch.isalnum())[:4] or f"K{item['num']:03d}"
            personagens[nome] = Personagem(nome=nome, titulo=titulo, reino=reino, sigla=sigla,
                                           cor=cor, descricao=descricao)
            db.session.add(personagens[nome])
        elif item.get("source_override"):
            personagens[nome].titulo = f"@{item['handle']}"
            personagens[nome].descricao = item["material"][:255]
    if "Liu Kang Revenant" not in personagens:
        personagens["Liu Kang Revenant"] = Personagem(
            nome="Liu Kang Revenant", titulo="@LiuKang_Imperador", reino="Submundo",
            sigla="LIU", cor="#59436f", descricao="Imperador do Submundo",
        )
        db.session.add(personagens["Liu Kang Revenant"])
    db.session.flush()

    agora = datetime.now(timezone.utc)
    posts = {}
    document_legacy_numbers = {
        "Scorpion": 1, "Sub-Zero": 2, "Johnny Cage": 3, "Kitana": 8,
        "Mileena": 9, "Raiden": 5, "Liu Kang": 6, "Kung Lao": 7,
        "Sonya Blade": 4, "Jax Briggs": 11, "Shao Kahn": 16,
        "Shang Tsung": 15, "Baraka": 14, "Kano": 12, "Reptile": 13,
        "Noob Saibot": 21, "Jade": 10, "Sindel": 20, "Goro": 17,
        "Cassie Cage": 56, "Ermac": 25, "Kabal": 27, "Smoke": 22,
        "Kenshi": 35, "Erron Black": 62,
    }
    document_first_by_legacy = {}
    for sequence, idea in enumerate(IDEAS_100, 1):
        if idea["character_index"] == 1:
            document_first_by_legacy[document_legacy_numbers[idea["character"]]] = 10000 + sequence
    for item in CHECKLIST_POSTS:
        marker = f"[CHECKLIST {item['num']:03d}]"
        nome = profile_name_for_item(item)
        likes_seed = 80 + ((item["num"] * 137) % 2100)
        post = Post.query.filter(Post.legenda.like(marker + "%")).first()
        if not post:
            post = Post.query.filter_by(personagem_id=personagens[nome].id, curtidas_iniciais=likes_seed).first()
        if not post and item.get("source_override"):
            # O seed original já tinha o mesmo post, mas com outro perfil/título.
            post = Post.query.filter_by(curtidas_iniciais=likes_seed).first()
        if not post and item["num"] in document_first_by_legacy:
            # A primeira ideia do DOCX já migrou este post para o seu novo identificador.
            post = Post.query.filter_by(curtidas_iniciais=document_first_by_legacy[item["num"]]).first()
        if not post and item["num"] == 94:
            # Migra a publicação antiga que usava o perfil combinado dos Revenants.
            post = Post.query.filter_by(curtidas_iniciais=likes_seed).filter(
                Post.imagem.in_(("characters/mk-foto-098-revenant-liu-kang-kitana.jpg", "characters/mk-foto-047-liu-kang-zumbi.jpg"))
            ).first()
        # Posts de frase não recebem automaticamente o avatar do autor.
        # Imagens só entram quando foram escolhidas explicitamente como registro
        # de rivalidade, parentesco, amizade ou outra relação da lore.
        asset = POST_ASSETS.get(item["num"])
        if not post:
            post = Post(personagem_id=personagens[nome].id,
                        imagem=f"characters/{asset}" if asset else None,
                        imagem_mime="image/jpeg" if asset else None,
                        legenda=caption_for_item(item)[:1000],
                        curtidas_iniciais=likes_seed,
                        data_post=agora - timedelta(minutes=(104 - item["num"]) * 7))
            db.session.add(post)
        else:
            post.personagem_id = personagens[nome].id
            post.imagem = f"characters/{asset}" if asset else None
            post.imagem_mime = "image/jpeg" if asset else None
            post.legenda = caption_for_item(item)[:1000]
            post.curtidas_iniciais = likes_seed
        posts[item["num"]] = post
    db.session.flush()

    # O post do Submundo aparece em dois perfis: Kitana publica a foto de Liu Kang,
    # e Liu Kang publica a foto de Kitana com a mesma legenda.
    revenant_kitana = personagens["Kitana Revenant"]
    revenant_liu = personagens["Liu Kang Revenant"]
    same_caption = caption_for_item(next(item for item in CHECKLIST_POSTS if item["num"] == 94))
    posts[94].personagem_id = revenant_kitana.id
    posts[94].imagem = "characters/mk-foto-046-liu-kang-revenant.jpg"
    posts[94].legenda = same_caption
    companion = Post.query.filter_by(personagem_id=revenant_liu.id, curtidas_iniciais=5094).first()
    if not companion:
        companion = Post(personagem_id=revenant_liu.id, imagem="characters/mk-foto-032-kitana-revenant.jpg",
                         imagem_mime="image/jpeg", legenda=same_caption,
                         curtidas_iniciais=5094, data_post=posts[94].data_post + timedelta(minutes=1))
        db.session.add(companion)
    else:
        companion.imagem = "characters/mk-foto-032-kitana-revenant.jpg"
        companion.legenda = same_caption
    posts[941] = companion
    db.session.flush()

    # As 100 ideias do novo documento substituem apenas os personagens correspondentes.
    # A primeira ideia reaproveita o post antigo; as outras três entram como publicações novas.
    document_profile_names = {
        "Scorpion": "Scorpion / Hanzo Hasashi",
        "Reptile": "Reptile / Syzoth",
        "Smoke": "Smoke / Tomas",
    }
    document_legacy_numbers = {
        "Scorpion": 1, "Sub-Zero": 2, "Johnny Cage": 3, "Kitana": 8,
        "Mileena": 9, "Raiden": 5, "Liu Kang": 6, "Kung Lao": 7,
        "Sonya Blade": 4, "Jax Briggs": 11, "Shao Kahn": 16,
        "Shang Tsung": 15, "Baraka": 14, "Kano": 12, "Reptile": 13,
        "Noob Saibot": 21, "Jade": 10, "Sindel": 20, "Goro": 17,
        "Cassie Cage": 56, "Ermac": 25, "Kabal": 27, "Smoke": 22,
        "Kenshi": 35, "Erron Black": 62,
    }
    document_profiles = {}
    for idea in IDEAS_100:
        document_profiles[idea["character"]] = idea["handle"]
    for document_character, handle in document_profiles.items():
        profile_name = document_profile_names.get(document_character, document_character)
        if profile_name in personagens:
            personagens[profile_name].titulo = f"@{handle}"
    db.session.flush()
    for sequence, idea in enumerate(IDEAS_100, 1):
        profile_name = document_profile_names.get(idea["character"], idea["character"])
        personagem = personagens.get(profile_name)
        if not personagem:
            continue
        likes_seed = 10000 + sequence
        post = Post.query.filter_by(curtidas_iniciais=likes_seed).first()
        if not post and idea["character_index"] == 1:
            legacy_number = document_legacy_numbers[idea["character"]]
            legacy_likes = 80 + ((legacy_number * 137) % 2100)
            post = Post.query.filter_by(curtidas_iniciais=legacy_likes).first()
        if not post:
            post = Post(personagem_id=personagem.id, curtidas_iniciais=likes_seed,
                        data_post=agora - timedelta(minutes=sequence))
            db.session.add(post)
        post.personagem_id = personagem.id
        relation_key = (idea["character"], idea["character_index"])
        post_asset = RELATION_POST_ASSETS.get(relation_key)
        post.imagem = f"characters/{post_asset}" if post_asset else None
        post.imagem_mime = "image/jpeg" if post_asset else None
        post.legenda = RELATION_POST_CAPTIONS.get(relation_key, idea["caption"])[:1000]
        post.curtidas_iniciais = likes_seed
    db.session.flush()

    rivalidades = {8: [("Mileena", "Leque bonito. Pena que não corta a minha língua."), ("Kitana", "Mileena, pelo menos eu não preciso esconder meu rosto."), ("Skarlet", "Edenia sempre transforma tudo em drama.")], 9: [("Kitana", "Esse filtro não esconde suas intenções, Mileena."), ("Mileena", "Fale menos, princesa. Ou quer testar minhas garras?")], 15: [("Shang Tsung", "Kitana, você ainda acredita que pode confiar em qualquer feiticeiro?"), ("Kitana", "A única coisa que você transforma bem é a verdade em mentira.")], 20: [("Shao Kahn", "Sindel, seu reino ainda precisa de uma voz de comando."), ("Sindel", "Minha voz derruba impérios antes mesmo do seu martelo tocar o chão.")], 35: [("Takeda Takahashi", "Feliz aniversário, pai. Mesmo sem enxergar, você sempre soube me encontrar."), ("Kenshi", "Você encontrou seu próprio caminho. Esse é o presente que eu queria receber.")], 69: [("Raiden", "Kronika, suas linhas do tempo não explicam suas escolhas."), ("Liu Kang", "O tempo não absolve quem tenta controlá-lo.")], 79: [("Kitana", "Mileena, esse trono não é desculpa para apagar nossa história."), ("Mileena", "Nossa história termina quando eu decidir, irmã.")], 80: [("Mileena", "General? Então tente comandar uma tropa sem seus leques."), ("Kitana", "Eu comando com estratégia. Você só sabe atacar.")], 81: [("General Shao", "Sindel, suas decisões colocam Outworld em risco."), ("Sindel", "E sua ambição coloca todos os reinos contra você.")], 82: [("Sindel", "Seu exército não é maior que a vontade de uma rainha."), ("General Shao", "Veremos isso no campo de batalha.")], 88: [("Havik", "Bi-Han, sua corrupção finalmente combina com seu temperamento."), ("Noob Saibot", "Kaos não é liberdade. É apenas outra prisão.")], 89: [("Raiden", "Shang Tsung, nenhuma linha do tempo pertence a você."), ("Shang Tsung", "Todas pertencem a quem tem poder para reescrevê-las.")], 94: [("Mileena", "Até no Submundo você insiste em ficar ao lado dela?"), ("Kitana", "E até no Submundo você continua tentando nos separar.")], 104: [("Hornbuckle", "Torch, pare de dançar e cubra a ponte!"), ("Torch", "Se eles querem brigar, pelo menos terão uma boa trilha sonora.")], 941: [("Mileena", "Até no Submundo você insiste em ficar ao lado dela?"), ("Liu Kang", "Kitana e eu não precisamos da sua aprovação.")]}
    comentaristas = ["Kitana", "Mileena", "Raiden", "Liu Kang", "Jade", "Kenshi", "Sonya Blade", "Johnny Cage", "Sub-Zero", "Scorpion", "Tanya", "Shang Tsung", "Sindel"]
    aberturas = ["Vi isso entre um treino e outro", "Preciso registrar uma coisa", "A equipe da administração vai querer saber", "Não esperava concordar com você", "Isso merece uma resposta séria", "Vou guardar esta publicação", "Alguém mais percebeu o detalhe", "Comentando antes que a luta comece"]
    reacoes = ["a legenda ficou melhor do que o esperado", "a foto entrega mais do que a pessoa pretendia", "essa escolha vai render conversa no conselho", "o timing foi perfeito para provocar o reino errado", "a pose combina com a reputação, infelizmente", "isso parece uma indireta muito bem calculada", "o detalhe no fundo merece sua própria teoria", "vou perguntar ao autor antes de tirar conclusões", "até o Johnny Cage teria uma opinião sobre isso", "essa publicação atravessou três linhas do tempo"]
    all_comments = {}
    for number in range(1, 105):
        author = comentaristas[(number - 1) % len(comentaristas)]
        text = f"{aberturas[(number - 1) % len(aberturas)]}: {reacoes[(number * 3) % len(reacoes)]}."
        all_comments[number] = [(author, text)]
    all_comments.update({number: list(values) for number, values in rivalidades.items()})

    # Limpa apenas os comentários de seed da Kombat Zone; comentários escritos por usuários ficam intactos.
    seeded_users = Usuario.query.filter(Usuario.email.like("%@kombatzone.local")).all()
    for seeded_user in seeded_users:
        Comentario.query.filter_by(usuario_id=seeded_user.id).delete(synchronize_session=False)

    comment_users = {}
    for comments in all_comments.values():
        for author, _ in comments:
            email = author.casefold().replace(" ", "-").replace("'", "") + "@kombatzone.local"
            user = Usuario.query.filter_by(email=email).first()
            if not user:
                user = Usuario(nome=author, email=email, senha=generate_password_hash("kombat-comment-only"))
                db.session.add(user)
                db.session.flush()
            comment_users[author] = user
    for number, comments in all_comments.items():
        post = posts.get(number)
        if not post or not has_profile_asset(post.personagem.nome):
            continue
        for author, texto in comments:
            if not Comentario.query.filter_by(post_id=post.id, texto=texto).first():
                db.session.add(Comentario(texto=texto, usuario_id=comment_users[author].id, post_id=post.id))
    db.session.commit()


def seed_profile_social_extras():
    """Adiciona memórias autorais e comentários variados aos perfis principais."""
    extras = {
        "Scorpion": [
            ("characters/mk-foto-038-kuai-liang-sub-zero-mk11.jpg", "Encontrei uma velha rivalidade no arquivo. Algumas batalhas mudam de rosto, mas nunca de temperatura. 🔥❄️", [("Sub-Zero", "Você ainda fala como se o fogo fosse responder por você."), ("Scorpion", "O gelo pode apagar uma chama, mas não apaga uma promessa."), ("Kenshi", "Essa rivalidade merece um capítulo próprio na central de lore.")]),
            (None, "O Shirai Ryu não é só vingança. É a escolha diária de proteger quem não pode lutar sozinho.", [("Hanzo Hasashi", "Essa parte da história quase nunca aparece nas arenas."), ("Kitana", "Honra é uma coisa que todos os reinos reconhecem."), ("Jade", "A chama certa também serve para iluminar o caminho.")]),
        ],
        "Sub-Zero": [
            ("characters/mk-foto-056-mk1-scorpion.jpg", "O novo Scorpion usa um fogo diferente. Ainda assim, reconheço a disciplina de quem treina antes do amanhecer.", [("Scorpion", "Não confunda silêncio com fraqueza, irmão."), ("Raiden", "Dois caminhos, uma família e muitos reinos observando."), ("Kitana", "Essa foto diz mais do que uma batalha inteira.")]),
            (None, "A melhor defesa começa antes do ataque. O gelo apenas torna a decisão visível.", [("Kuai Liang", "É por isso que o Lin Kuei respeita seu nome."), ("Kenshi", "Paciência também é uma forma de espada."), ("Johnny Cage", "Frase fria. Gostei, mas vou fingir que não.")]),
        ],
        "Liu Kang": [
            ("characters/mk-foto-031-kitana-mk1.jpg", "Nem todo fogo precisa destruir. Alguns fogos existem para manter uma promessa acesa. 🐉💙", [("Kitana", "Eu reconheceria essa chama em qualquer era."), ("Mileena", "Só não queime meu palácio dessa vez."), ("Raiden", "O equilíbrio agradece quando o fogo escolhe criar.")]),
            (None, "Reescrever o tempo não significa apagar as pessoas. Significa dar a elas uma chance de escolher diferente.", [("Sindel", "Uma responsabilidade maior que qualquer coroa."), ("Shang Tsung", "Ou uma oportunidade perfeita para alguém interferir."), ("Liu Kang", "Nem toda história precisa ser controlada por você.")]),
        ],
        "Kitana": [
            ("characters/mk-foto-051-mileena.jpg", "Minha irmã pode desafiar meu trono, minha paciência e até meus leques. Ainda assim, continua sendo família. 💙", [("Mileena", "Não transforme carinho em fraqueza, princesa."), ("Tanya", "Algumas famílias lutam juntas antes de aprender a conversar."), ("Jade", "Edenia tem sorte de ter duas guerreiras assim.")]),
            (None, "Um leque não é apenas uma arma. É memória, dança e a assinatura de quem aprendeu a sobreviver com elegância.", [("Sindel", "Você sempre entendeu o peso de representar um reino."), ("Mileena", "Elegância? Vou deixar essa discussão para outra arena."), ("Johnny Cage", "Finalmente alguém explicando o acessório mais perigoso do elenco.")]),
        ],
        "Mileena": [
            ("characters/mk-foto-114-tanya-mk1.jpg", "Tanya diz que veio proteger a imperatriz. Eu digo que ela veio conferir se eu estava usando a coroa direito. 💜", [("Tanya", "Alguém precisa impedir que você declare guerra no café da manhã."), ("Kitana", "Vocês duas conseguem transformar qualquer conversa em duelo."), ("Sindel", "A família real está observando.")]),
            ("characters/mk-foto-031-kitana-mk1.jpg", "Kitana, feliz aniversário. Não conte a ninguém que eu guardei a melhor fatia do bolo para você.", [("Kitana", "Eu sabia que havia um coração escondido nessa provocação."), ("Tanya", "Eu vi quem preparou o bolo. Foi um momento histórico."), ("Mileena", "Apaguem esse comentário antes que eu me arrependa.")]),
        ],
        "Tanya": [
            ("characters/mk-foto-051-mileena.jpg", "A proteção de uma imperatriz não termina quando a batalha acaba. Às vezes começa exatamente ali.", [("Mileena", "Você fala como guarda e olha como algo muito mais perigoso."), ("Kitana", "A lealdade de Tanya nunca foi uma dúvida para mim."), ("Sindel", "Umgadi, atenta.")]),
            (None, "Meu voto é proteger a família real. Minha opinião sobre as decisões dela é um assunto completamente diferente.", [("Mileena", "Você pode repetir isso olhando para mim?"), ("Tanya", "Posso repetir durante o treino."), ("Jade", "Essa conversa definitivamente vai virar duelo.")]),
        ],
        "Sindel": [
            ("characters/mk-foto-051-mileena.jpg", "Minhas filhas herdaram mais do que uma coroa. Herdaram a responsabilidade de decidir quem serão.", [("Kitana", "Ainda estou aprendendo a honrar esse legado."), ("Mileena", "Eu não pedi uma coroa. Eu conquistei uma."), ("Tanya", "E Outworld está ouvindo cada palavra.")]),
            (None, "Minha voz não é apenas um ataque. É o aviso de uma mãe, a ordem de uma imperatriz e a memória de uma rainha.", [("Shao Kahn", "Uma voz só tem poder quando existe alguém disposto a obedecer."), ("Sindel", "Então escute com atenção."), ("Kitana", "Essa discussão não vai terminar bem para ele.")]),
        ],
        "Shang Tsung": [
            ("characters/mk-foto-019-imperatriz-mileena.jpg", "As origens de Mileena são uma história complexa. Felizmente, eu tenho várias versões dela.", [("Mileena", "Escolha as próximas palavras com muito cuidado."), ("Kitana", "Não confunda conhecimento com autorização para mentir."), ("Raiden", "A verdade não precisa de tantas versões.")]),
            (None, "Uma alma, uma transformação, uma oportunidade. O problema é que todos insistem em chamar isso de manipulação.", [("Liu Kang", "Porque é exatamente isso que você faz."), ("Kenshi", "Algumas intenções são fáceis de sentir, mesmo sem enxergar."), ("Shang Tsung", "Vocês estão ficando previsíveis.")]),
        ],
        "Raiden": [(None, "O trovão é um lembrete: poder sem equilíbrio sempre encontra um preço.", [("Liu Kang", "E equilíbrio sem coragem também falha."), ("Kitana", "Earthrealm está ouvindo."), ("Johnny Cage", "Posso colocar isso no meu próximo pôster?")]), (None, "Entre uma batalha e outra, ainda existe tempo para proteger os pequenos detalhes dos reinos.", [("Kung Lao", "É nisso que os campeões são medidos."), ("Jade", "Uma mensagem importante."), ("Raiden", "O trabalho continua.")])],
        "Johnny Cage": [("characters/mk-foto-024-johnny-cage-ninja-mime-mk11.jpg", "Encontrei meu dublê ninja. Ele não fala muito, mas tem presença de palco.", [("Sonya Blade", "Johnny, você não precisa de outro personagem para chamar atenção."), ("Kenshi", "A performance foi tecnicamente precisa."), ("Johnny Cage", "Finalmente, uma crítica profissional.")]), (None, "Salvar o mundo e manter o cabelo no lugar: duas missões, uma lenda.", [("Cassie Cage", "Pai, por favor, não transforme isso em slogan."), ("Sonya Blade", "O cabelo sobreviveu. A missão também."), ("Johnny Cage", "Vitória dupla.")])],
        "Jade": [("characters/mk-foto-031-kitana-mk1.jpg", "Edenia é uma casa, não apenas um reino. Eu protegeria cada caminho até ela.", [("Kitana", "Por isso confio em você."), ("Sindel", "Uma lealdade digna da guarda real."), ("Mileena", "Não se acostumem com tantos elogios.")]), (None, "Toda sombra fica mais forte quando sabe exatamente o que está protegendo.", [("Kotal Kahn", "Uma filosofia digna de uma guerreira."), ("Kitana", "Jade sempre encontra a frase certa."), ("Jade", "E a arma certa também.")])],
        "Kung Lao": [("characters/mk-foto-041-kung-lao-mk1.jpg", "Meu chapéu voltou inteiro do treino. Considero isso uma vitória oficial.", [("Liu Kang", "A precisão continua impecável."), ("Johnny Cage", "Esse acessório tem mais presença que metade do elenco."), ("Raiden", "A disciplina Shaolin aparece em cada movimento.")]), (None, "Velocidade não é pressa. É saber exatamente quando agir.", [("Kenshi", "Uma lição que muitos guerreiros esquecem."), ("Sub-Zero", "Concordo."), ("Kung Lao", "Vou fingir que isso foi um elogio.")])],
        "Sonya Blade": [("characters/mk-foto-025-johnny-cage.jpg", "Relatório pessoal: Johnny fala demais, mas aparece quando a equipe precisa.", [("Johnny Cage", "Finalmente um relatório com a verdade completa."), ("Cassie Cage", "Eu não vou comentar essa parte."), ("Jax Briggs", "Registrado.")]), (None, "As Forças Especiais não precisam de palco. Precisam de foco, preparo e gente confiável.", [("Jade", "Uma estratégia clara muda o rumo de qualquer reino."), ("Raiden", "Earthrealm agradece."), ("Sonya Blade", "Missão continua.")])],
        "Kenshi": [("characters/mk-foto-113-takeda-takahashi.jpg", "Takeda, feliz aniversário. Você sempre foi melhor em encontrar problemas do que eu em encontrá-los.", [("Takeda Takahashi", "Feliz aniversário, pai. Eu aprendi com o melhor."), ("Johnny Cage", "Essa família precisa de um reality show."), ("Kenshi", "Nem pense nisso.")]), (None, "Sento não aponta apenas para o inimigo. Às vezes mostra o caminho de volta.", [("Takeda Takahashi", "É por isso que confio em você."), ("Kitana", "Uma imagem poderosa mesmo sem fotografia."), ("Kenshi", "Algumas coisas são vistas de outras formas.")])],
    }
    agora = datetime.now(timezone.utc)
    seed_users = {}

    def comment_user(name):
        if name in seed_users:
            return seed_users[name]
        email = name.casefold().replace(" ", "-").replace("'", "") + "@kombatzone.local"
        user = Usuario.query.filter_by(email=email).first()
        if not user:
            user = Usuario(nome=name, email=email, senha=generate_password_hash("kombat-comment-only"))
            db.session.add(user)
            db.session.flush()
        seed_users[name] = user
        return user

    offset = 0
    for character_name, memories in extras.items():
        personagem = Personagem.query.filter_by(nome=character_name).first()
        if not personagem:
            continue
        for imagem, legenda, comments in memories:
            post = Post.query.filter_by(personagem_id=personagem.id, legenda=legenda).first()
            if not post:
                post = Post(personagem_id=personagem.id, imagem=imagem, imagem_mime="image/jpeg" if imagem else None,
                            legenda=legenda, curtidas_iniciais=240 + offset * 17,
                            data_post=agora - timedelta(minutes=offset * 3))
                db.session.add(post)
                db.session.flush()
            for author, text in comments:
                if not Comentario.query.filter_by(post_id=post.id, texto=text).first():
                    db.session.add(Comentario(texto=text, usuario_id=comment_user(author).id, post_id=post.id))
            offset += 1
    db.session.commit()


with app.app_context():
    os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)
    db.create_all()
    seed_kombat_zone()
    seed_checklist_content()
    seed_profile_social_extras()

@app.get("/_app/health")
def health():
    return {"status": "ok", "service": "mortal-kombat-kombat-zone"}, 200

if __name__ == "__main__":
    socketio.run(app, host="0.0.0.0", port=int(os.environ.get("PORT", 3000)), debug=False, allow_unsafe_werkzeug=True)
