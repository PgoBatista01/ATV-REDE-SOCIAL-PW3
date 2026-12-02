from flask import flash, redirect, render_template, request, session, url_for
from sqlalchemy.exc import OperationalError
from werkzeug.security import check_password_hash, generate_password_hash

from models.database import Usuario, db


CHAT_HISTORY = {
    "geral": [
        {
            "nickname": "Administração Kombat Zone",
            "msg": "Pessoal, o roster recebeu as eras separadas. Se encontrarem uma mistura, avisem aqui.",
        },
        {
            "nickname": "Kitana",
            "msg": "A ficha da Nova Era está correta. Por favor, não me coloquem no mesmo perfil da minha versão Revenant.",
        },
        {
            "nickname": "Johnny Cage",
            "msg": "Eu só queria confirmar se a foto nova tem créditos. A administração disse que sim, então vou posar de novo.",
        },
        {
            "nickname": "Administração Kombat Zone",
            "msg": "Também abrimos este canal para pedidos de correção do fandom. Sem briga fora da brincadeira.",
        },
    ],
    "lore": [
        {
            "nickname": "Liu Kang",
            "msg": "A Nova Era precisa ser lida como uma continuidade própria. Não misturem minhas versões viva, Deus do Fogo e Revenant.",
        },
        {
            "nickname": "Shang Tsung",
            "msg": "A administração pediu uma fonte para cada curiosidade. Que exigência inconveniente... e correta.",
        },
        {
            "nickname": "Administração Kombat Zone",
            "msg": "Confirmado: Bi-Han MK1 e Kuai Liang Sub-Zero MK11 agora têm fichas e imagens diferentes.",
        },
    ],
    "ships": [
        {
            "nickname": "Mileena",
            "msg": "Se a Tanya aparecer neste canal, digam que eu não estou lendo os comentários. Estou lendo, sim.",
        },
        {
            "nickname": "Tanya",
            "msg": "A administração pode marcar o que é cânone e o que é ship de fandom? Isso evita guerra em Outworld.",
        },
        {
            "nickname": "Administração Kombat Zone",
            "msg": "Pode deixar: romance confirmado, rivalidade, amizade e fanon terão etiquetas diferentes.",
        },
    ],
    "desafios": [
        {
            "nickname": "Raiden",
            "msg": "Desafio lançado: identifiquem quem é Scorpion em MK11 e quem é Scorpion em MK1.",
        },
        {
            "nickname": "Sub-Zero",
            "msg": "E não aceito respostas que chamem Kuai Liang e Bi-Han pelo mesmo nome sem indicar a era.",
        },
        {
            "nickname": "Administração Kombat Zone",
            "msg": "A resposta do desafio ficará disponível na ficha de cada personagem. Boa sorte, kombatentes.",
        },
    ],
}


def init_app(app):
    @app.before_request
    def exigir_login():
        endpoints_publicos = {
            "home",
            "login",
            "cadastro",
            "static",
            "health",
            "manus_routes",
        }

        if request.endpoint in endpoints_publicos or request.endpoint is None:
            return None

        if "usuario_id" not in session:
            flash(
                "Cadastre-se antes de entrar na arena. "
                "Se já tem uma conta, entre logo depois.",
                "warning",
            )
            return redirect(url_for("cadastro", next=request.path))

        return None

    @app.route("/")
    def home():
        return render_template("index.html")

    @app.route("/manus-routes.json")
    def manus_routes():
        return app.send_static_file("manus-routes.json")

    @app.route("/cadastro", methods=["GET", "POST"])
    def cadastro():
        if request.method == "POST":
            nome = request.form.get("nome", "").strip()
            email = request.form.get("email", "").strip().lower()
            senha = request.form.get("senha", "")

            if not nome or not email or len(senha) < 6:
                flash(
                    "Informe o nome de batalha, e-mail e uma senha "
                    "com pelo menos 6 caracteres.",
                    "danger",
                )
                return render_template("cadastro.html")

            if Usuario.query.filter_by(email=email).first():
                flash("Este e-mail já pertence a um kombatente. Faça login.", "danger")
                destino = request.args.get("next") or request.form.get("next", "")
                login_url = (
                    url_for("login", next=destino)
                    if destino.startswith("/")
                    else url_for("login")
                )
                return redirect(login_url, code=303)

            usuario = Usuario(
                nome=nome[:100],
                email=email,
                senha=generate_password_hash(senha, method="scrypt"),
            )
            db.session.add(usuario)
            db.session.commit()

            flash("Cadastro concluído. Entre na Kombat Zone.", "success")
            destino = request.args.get("next") or request.form.get("next", "")
            login_url = (
                url_for("login", next=destino)
                if destino.startswith("/")
                else url_for("login")
            )
            return redirect(login_url, code=303)

        return render_template("cadastro.html")

    @app.route("/login", methods=["GET", "POST"])
    def login():
        if request.method == "POST":
            email = request.form.get("email", "").strip().lower()
            senha = request.form.get("senha", "")
            try:
                usuario = Usuario.query.filter_by(email=email).first()
            except OperationalError:
                db.session.rollback()
                db.session.remove()
                try:
                    usuario = Usuario.query.filter_by(email=email).first()
                except OperationalError:
                    db.session.rollback()
                    flash(
                        "O banco está reconectando. Aguarde alguns segundos e tente novamente.",
                        "warning",
                    )
                    return render_template("login.html"), 503

            if not usuario or not check_password_hash(usuario.senha, senha):
                flash("Credenciais inválidas. Tente novamente.", "danger")
                return render_template("login.html")

            session.clear()
            session.permanent = True
            session["usuario_id"] = usuario.id
            session["usuario_nome"] = usuario.nome
            session["usuario_email"] = usuario.email

            flash(f"Bem-vindo à Kombat Zone, {usuario.nome}.", "success")
            destino = request.args.get("next") or request.form.get("next", "")
            return redirect(
                destino if destino.startswith("/") else url_for("kombat_zone"),
                code=303,
            )

        return render_template("login.html")

    @app.route("/logout")
    def logout():
        session.clear()
        flash("Você deixou a arena.", "success")
        return redirect(url_for("home"))

    @app.route("/chat")
    def chat_page():
        return render_template(
            "chat.html",
            nickname=session.get("usuario_nome", "Kombatente"),
            chat_history=CHAT_HISTORY,
        )
