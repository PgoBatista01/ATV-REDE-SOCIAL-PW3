import os
import uuid
from flask import Response, current_app, flash, jsonify, redirect, render_template, request, session, url_for
from werkzeug.utils import secure_filename
from models.database import Comentario, Curtida, Personagem, Post, Repost, Usuario, db
from controllers.kombat_catalog import asset_for_name, has_profile_asset

ALLOWED = {"png", "jpg", "jpeg", "gif"}


def init_app(app):
    @app.route("/media/<filename>")
    def media_upload(filename):
        post = Post.query.filter_by(imagem=filename).first_or_404()
        if post.imagem_binario:
            return Response(post.imagem_binario, mimetype=post.imagem_mime or "application/octet-stream")
        return redirect(url_for("static", filename=f"uploads/{filename}"))

    @app.route("/feed")
    def kombat_zone():
        posts = [post for post in Post.query.order_by(Post.data_post.desc()).all()
                 if not post.personagem or has_profile_asset(post.personagem.nome)]
        active_ids = {post.personagem_id for post in posts if post.personagem_id}
        personagens = [personagem for personagem in Personagem.query.order_by(Personagem.id.asc()).all()
                       if personagem.id in active_ids and has_profile_asset(personagem.nome)]
        uid = session.get("usuario_id")
        curtidas = {item.post_id for item in Curtida.query.filter_by(usuario_id=uid).all()} if uid else set()
        reposts = {item.post_id for item in Repost.query.filter_by(usuario_id=uid).all()} if uid else set()
        imagens_personagens = {}
        for personagem in personagens:
            asset = asset_for_name(personagem.nome)
            asset_path = os.path.join(current_app.static_folder, "characters", asset)
            slug = personagem.nome.lower().replace(" ", "-")
            imagens_personagens[personagem.id] = asset if os.path.exists(asset_path) else f"{slug}.svg"
        return render_template("feed_mk.html", posts=posts, personagens=personagens, curtidas=curtidas,
                               reposts=reposts, imagens_personagens=imagens_personagens)

    @app.route("/publicar", methods=["POST"])
    def publicar():
        texto = request.form.get("legenda", "").strip()[:1000]
        personagem_id = request.form.get("personagem_id", type=int)
        personagem = db.session.get(Personagem, personagem_id) if personagem_id else None
        arquivo = request.files.get("file")
        filename = None
        imagem_binario = None
        imagem_mime = None
        if arquivo and arquivo.filename:
            original = secure_filename(arquivo.filename)
            ext = original.rsplit(".", 1)[-1].lower() if "." in original else ""
            if ext not in ALLOWED:
                flash("Formato inválido. Use PNG, JPG, JPEG ou GIF.", "danger")
                return redirect(url_for("kombat_zone"), code=303)
            filename = f"{uuid.uuid4()}.{ext}"
            imagem_binario = arquivo.read()
            imagem_mime = arquivo.mimetype or f"image/{ext}"
            arquivo.stream.seek(0)
            os.makedirs(current_app.config["UPLOAD_FOLDER"], exist_ok=True)
            arquivo.save(os.path.join(current_app.config["UPLOAD_FOLDER"], filename))
        if not texto and not filename:
            flash("Adicione uma legenda ou uma imagem para publicar.", "warning")
            return redirect(url_for("kombat_zone"), code=303)
        db.session.add(Post(imagem=filename, imagem_mime=imagem_mime, imagem_binario=imagem_binario, legenda=texto or None, usuario_id=session["usuario_id"], personagem_id=personagem.id if personagem else None))
        db.session.commit()
        flash("Publicação lançada na Kombat Zone.", "success")
        return redirect(url_for("kombat_zone"), code=303)

    @app.route("/curtir/<int:post_id>", methods=["POST"])
    def curtir(post_id):
        post = db.get_or_404(Post, post_id)
        uid = session.get("usuario_id")
        if not uid:
            if request.headers.get("X-Requested-With") == "XMLHttpRequest":
                return jsonify(error="Faça login para curtir.", login=url_for("login", next=request.path)), 401
            return redirect(url_for("login", next=request.path), code=303)
        like = Curtida.query.filter_by(usuario_id=uid, post_id=post.id).first()
        if like: db.session.delete(like)
        else: db.session.add(Curtida(usuario_id=uid, post_id=post.id))
        db.session.commit()
        if request.headers.get("X-Requested-With") == "XMLHttpRequest":
            return jsonify(liked=like is None, total=post.total_curtidas)
        return redirect(url_for("kombat_zone"), code=303)

    @app.route("/repostar/<int:post_id>", methods=["POST"])
    def repostar(post_id):
        post = db.get_or_404(Post, post_id)
        uid = session.get("usuario_id")
        if not uid:
            if request.headers.get("X-Requested-With") == "XMLHttpRequest":
                return jsonify(error="Faça login para repostar.", login=url_for("login", next=request.path)), 401
            return redirect(url_for("login", next=request.path), code=303)
        repost = Repost.query.filter_by(usuario_id=uid, post_id=post.id).first()
        if repost: db.session.delete(repost)
        else: db.session.add(Repost(usuario_id=uid, post_id=post.id))
        db.session.commit()
        if request.headers.get("X-Requested-With") == "XMLHttpRequest":
            return jsonify(reposted=repost is None, total=post.total_reposts)
        return redirect(url_for("kombat_zone"), code=303)

    @app.route("/comentar/<int:post_id>", methods=["POST"])
    def comentar(post_id):
        post = db.get_or_404(Post, post_id)
        uid = session.get("usuario_id")
        if not uid:
            if request.headers.get("X-Requested-With") == "XMLHttpRequest":
                return jsonify(error="Faça login para comentar.", login=url_for("login", next=request.path)), 401
            return redirect(url_for("login", next=request.path), code=303)
        texto = request.form.get("comentario", "").strip()[:500]
        if texto:
            comentario = Comentario(texto=texto, usuario_id=uid, post_id=post_id)
            db.session.add(comentario)
            db.session.commit()
            if request.headers.get("X-Requested-With") == "XMLHttpRequest":
                autor = db.session.get(Usuario, uid)
                return jsonify(author=autor.nome if autor else "Kombatente", text=texto,
                total=Comentario.query.filter_by(post_id=post.id).count())
        return redirect(url_for("kombat_zone"), code=303)

    @app.route("/apagar-publicacao/<int:post_id>", methods=["POST"])
    def apagar_publicacao(post_id):
        post = db.get_or_404(Post, post_id)
        if post.usuario_id != session["usuario_id"]:
            flash("Só o kombatente que publicou pode executar este Fatality.", "danger")
            return redirect(url_for("kombat_zone"), code=303)
        if post.imagem:
            try: os.remove(os.path.join(current_app.config["UPLOAD_FOLDER"], post.imagem))
            except OSError: pass
        db.session.delete(post)
        db.session.commit()
        flash("Publicação removida da Kombat Zone.", "success")
        return redirect(url_for("kombat_zone"), code=303)
