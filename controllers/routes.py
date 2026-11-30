from flask import flash, redirect, render_template, request, session, url_for
from werkzeug.security import check_password_hash, generate_password_hash
from models.database import Usuario, db


def init_app(app):
    @app.before_request
    def exigir_login():
        endpoints_publicos = {"home", "login", "cadastro", "static", "health", "manus_routes", "kombat_zone", "personagem_perfil", "desafios", "arsenal"}
        if request.endpoint in endpoints_publicos or request.endpoint is None:
            return None
        if "usuario_id" not in session:
            flash("A arena está reservada a kombatentes identificados.", "warning")
            return redirect(url_for("login", next=request.path))
        return None

    @app.route("/")
    def home(): return render_template("index.html")

    @app.route("/manus-routes.json")
    def manus_routes(): return app.send_static_file("manus-routes.json")

    @app.route("/cadastro", methods=["GET", "POST"])
    def cadastro():
        if request.method == "POST":
            nome = request.form.get("nome", "").strip(); email = request.form.get("email", "").strip().lower(); senha = request.form.get("senha", "")
            if not nome or not email or len(senha) < 6:
                flash("Informe o nome de batalha, e-mail e uma senha com pelo menos 6 caracteres.", "danger"); return render_template("cadastro.html")
            if Usuario.query.filter_by(email=email).first():
                flash("Este e-mail já pertence a um kombatente. Faça login.", "danger"); return render_template("cadastro.html")
            db.session.add(Usuario(nome=nome[:100], email=email, senha=generate_password_hash(senha, method="scrypt"))); db.session.commit()
            flash("Cadastro concluído. Entre na Kombat Zone.", "success"); return redirect(url_for("login"))
        return render_template("cadastro.html")

    @app.route("/login", methods=["GET", "POST"])
    def login():
        if request.method == "POST":
            email = request.form.get("email", "").strip().lower(); senha = request.form.get("senha", ""); usuario = Usuario.query.filter_by(email=email).first()
            if not usuario or not check_password_hash(usuario.senha, senha):
                flash("Credenciais inválidas. Tente novamente.", "danger"); return render_template("login.html")
            session.clear(); session.permanent = True; session["usuario_id"] = usuario.id; session["usuario_nome"] = usuario.nome; session["usuario_email"] = usuario.email
            flash(f"Bem-vindo à Kombat Zone, {usuario.nome}.", "success"); destino = request.args.get("next")
            return redirect(destino if destino and destino.startswith("/") else url_for("kombat_zone"))
        return render_template("login.html")

    @app.route("/logout")
    def logout():
        session.clear(); flash("Você deixou a arena.", "success"); return redirect(url_for("home"))

    @app.route("/chat")
    def chat_page(): return render_template("chat.html", nickname=session.get("usuario_nome", "Kombatente"))
