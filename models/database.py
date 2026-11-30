from datetime import datetime, timezone
from flask_sqlalchemy import SQLAlchemy


db = SQLAlchemy()


class Usuario(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    senha = db.Column(db.String(255), nullable=False)
    publicacoes = db.relationship("Post", backref="autor", lazy=True, cascade="all, delete-orphan")


class Personagem(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), unique=True, nullable=False)
    titulo = db.Column(db.String(120), nullable=False)
    reino = db.Column(db.String(80), nullable=False)
    sigla = db.Column(db.String(4), nullable=False)
    cor = db.Column(db.String(20), nullable=False, default="#c62d35")
    descricao = db.Column(db.String(255), nullable=True)
    posts = db.relationship("Post", backref="personagem", lazy=True)


class Post(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    imagem = db.Column(db.String(255), nullable=True)
    imagem_mime = db.Column(db.String(80), nullable=True)
    imagem_binario = db.Column(db.LargeBinary, nullable=True)
    legenda = db.Column(db.String(1000), nullable=True)
    data_post = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)
    usuario_id = db.Column(db.Integer, db.ForeignKey("usuario.id"), nullable=True)
    personagem_id = db.Column(db.Integer, db.ForeignKey("personagem.id"), nullable=True)
    curtidas_iniciais = db.Column(db.Integer, default=0, nullable=False)
    curtidas = db.relationship("Curtida", backref="publicacao", cascade="all, delete-orphan", lazy=True)
    reposts = db.relationship("Repost", backref="publicacao", cascade="all, delete-orphan", lazy=True)
    comentarios = db.relationship("Comentario", backref="publicacao", cascade="all, delete-orphan", lazy=True)

    @property
    def nome_autor(self):
        return self.personagem.nome if self.personagem else (self.autor.nome if self.autor else "Kombatente")

    @property
    def titulo_autor(self):
        return self.personagem.titulo if self.personagem else "Kombatente de Earthrealm"

    @property
    def sigla_autor(self):
        return self.personagem.sigla if self.personagem else self.nome_autor[:1].upper()

    @property
    def cor_autor(self):
        return self.personagem.cor if self.personagem else "#c62d35"

    @property
    def total_curtidas(self):
        return self.curtidas_iniciais + len(self.curtidas)

    @property
    def total_reposts(self):
        return len(self.reposts)


class Curtida(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    usuario_id = db.Column(db.Integer, db.ForeignKey("usuario.id"), nullable=False)
    post_id = db.Column(db.Integer, db.ForeignKey("post.id"), nullable=False)
    __table_args__ = (db.UniqueConstraint("usuario_id", "post_id", name="unique_curtida"),)


class Repost(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    usuario_id = db.Column(db.Integer, db.ForeignKey("usuario.id"), nullable=False)
    post_id = db.Column(db.Integer, db.ForeignKey("post.id"), nullable=False)
    criado_em = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)
    __table_args__ = (db.UniqueConstraint("usuario_id", "post_id", name="unique_repost"),)


class Comentario(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    texto = db.Column(db.String(500), nullable=False)
    criado_em = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)
    usuario_id = db.Column(db.Integer, db.ForeignKey("usuario.id"), nullable=False)
    post_id = db.Column(db.Integer, db.ForeignKey("post.id"), nullable=False)
    autor = db.relationship("Usuario")
