import os
from datetime import datetime, timezone, timedelta
from urllib.parse import quote_plus
from flask import Flask
from flask_socketio import SocketIO
from sqlalchemy.engine import make_url
from models.database import db, Personagem, Post
from controllers import routes, chat, social

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
mysql_user = os.environ.get("MYSQL_USER", "root")
mysql_password = quote_plus(os.environ.get("MYSQL_PASSWORD", ""))
mysql_host = os.environ.get("MYSQL_HOST", "localhost")
mysql_port = os.environ.get("MYSQL_PORT", "3306")
mysql_database = os.environ.get("MYSQL_DATABASE", "mortal_kombat")
database_url = os.environ.get("DATABASE_URL")
if database_url and database_url.startswith("mysql://"):
    database_url = "mysql+pymysql://" + database_url[len("mysql://"):]
engine_options = {}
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
app.config.update(
    SECRET_KEY=os.environ.get("SECRET_KEY", "mk-kombat-zone-chave-local"),
    SQLALCHEMY_DATABASE_URI=database_url or f"mysql+pymysql://{mysql_user}:{mysql_password}@{mysql_host}:{mysql_port}/{mysql_database}?charset=utf8mb4",
    SQLALCHEMY_ENGINE_OPTIONS=engine_options,
    SQLALCHEMY_TRACK_MODIFICATIONS=False,
    PERMANENT_SESSION_LIFETIME=3600,
    UPLOAD_FOLDER=os.path.join(BASE_DIR, "static", "uploads"),
    MAX_CONTENT_LENGTH=16 * 1024 * 1024,
)

socketio = SocketIO(app, cors_allowed_origins="*", async_mode="threading")
db.init_app(app)
routes.init_app(app)
social.init_app(app)
chat.init_app(socketio)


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


with app.app_context():
    os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)
    db.create_all()
    seed_kombat_zone()

@app.get("/_app/health")
def health():
    return {"status": "ok", "service": "mortal-kombat-kombat-zone"}, 200

if __name__ == "__main__":
    socketio.run(app, host="0.0.0.0", port=int(os.environ.get("PORT", 3000)), debug=False, allow_unsafe_werkzeug=True)
