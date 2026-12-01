from pathlib import Path

from flask import render_template, session

from controllers.kombat_catalog import asset_for_name
from models.database import Curtida, Personagem, Post, Repost


CORE_PROFILES = {
    "kitana": {"nome": "Kitana", "titulo": "Princesa de Edenia", "reino": "Edenia", "artefato": "Leques de aço", "icone": "🪭", "wiki": "https://mortalkombat.fandom.com/wiki/Kitana", "curiosidades": ["Em MK11, Kitana é filha de Sindel e foi criada por Shao Kahn.", "Na Nova Era de MK1, Kitana é irmã gêmea mais nova de Mileena e protege o segredo de Tarkat.", "Kitana Revenant é uma versão morta-viva de outra continuidade e não deve ser misturada com a princesa viva de MK1."], "eras": [("MK11", "mk-foto-030-kitana-mk-11.jpg", "Princesa e Kahn de Outworld na linha do tempo de Kronika."), ("MK1", "mk-foto-031-kitana-mk1.jpg", "Irmã gêmea de Mileena e princesa da Nova Era."), ("Revenant", "mk-foto-032-kitana-revenant.jpg", "Versão morta-viva de Kitana ligada ao Netherrealm.")], "post_ideia": "Kitana explica ao fandom por que a origem da irmã muda conforme a linha do tempo."},
    "mileena": {"nome": "Mileena", "titulo": "Imperatriz de Outworld / Princesa Tarkat", "reino": "Outworld", "artefato": "Sais tarkatanos", "icone": "⚔", "wiki": "https://mortalkombat.fandom.com/wiki/Mileena", "curiosidades": ["Em MK11, Mileena é clone/híbrida de Kitana, criada por Shang Tsung nas flesh pits.", "Em MK1, Mileena é a irmã gêmea biológica mais velha de Kitana, filha de Sindel e Jerrod.", "A Tarkat de MK1 é uma doença dessa continuidade e não explica automaticamente o visual de Mileena em MK11."], "eras": [("MK11", "mk-foto-051-mileena.jpg", "Clone de Kitana e rival pelo trono de Outworld."), ("MK1", "mk-foto-051-mileena.jpg", "Herdeira afetada por Tarkat e irmã mais velha de Kitana.")], "post_ideia": "Mileena conta a diferença entre ser criada nas flesh pits e nascer como herdeira de Sindel."},
    "liu-kang": {"nome": "Liu Kang", "titulo": "Deus do Fogo", "reino": "Earthrealm", "artefato": "Dragão de fogo", "icone": "🐉", "wiki": "https://mortalkombat.fandom.com/wiki/Liu_Kang", "curiosidades": ["Liu Kang e Kitana têm um romance recorrente nas continuidades clássica e anterior à Nova Era.", "Liu Kang Revenant é uma versão corrompida e antagonista, não o mesmo personagem que o Deus do Fogo.", "Em MK1, Liu Kang reescreve o universo como Deus do Fogo."], "eras": [("MK11", "mk-foto-045-liu-kang-2.jpg", "Campeão vivo e, depois, Deus do Fogo."), ("MK1", "mk-foto-048-liu-kang.jpg", "Criador da Nova Era e protetor dos reinos."), ("Revenant", "mk-foto-046-liu-kang-revenant.jpg", "Soberano morto-vivo do Netherrealm, com a arte enviada para a Kombat Zone.")], "post_ideia": "Liu Kang narra como o fogo pode ser criação, destino e responsabilidade."},
    "scorpion": {"nome": "Scorpion", "titulo": "Guardião do Shirai Ryu", "reino": "Earthrealm", "artefato": "Kunai e escorpião", "icone": "🦂", "wiki": "https://mortalkombat.fandom.com/wiki/Scorpion", "curiosidades": ["Em MK11, Scorpion é Hanzo Hasashi; em MK1, o manto de Scorpion é assumido por Kuai Liang.", "A troca de identidade em MK1 também muda parentescos, motivações e o conflito com Bi-Han."], "eras": [("MK11", "mk-foto-099-scorpion.jpg", "Hanzo Hasashi, fogo, vingança e Shirai Ryu."), ("MK1", "mk-foto-056-mk1-scorpion.jpg", "Kuai Liang em uma Nova Era reimaginada.")], "post_ideia": "Quiz: quem veste o manto de Scorpion em cada linha do tempo?"},
    "sub-zero": {"nome": "Sub-Zero", "titulo": "Grão-Mestre Lin Kuei", "reino": "Earthrealm", "artefato": "Medalhão de gelo", "icone": "❄", "wiki": "https://mortalkombat.fandom.com/wiki/Sub-Zero", "curiosidades": ["Em MK11, o Sub-Zero é Kuai Liang; Bi-Han foi o Sub-Zero original.", "Em MK1, Bi-Han mantém o manto de Sub-Zero e entra em conflito ideológico com o irmão Kuai Liang, que se tornou Scorpion."], "eras": [("MK11", "mk-foto-038-kuai-liang-sub-zero-mk11.jpg", "Kuai Liang, irmão de Bi-Han."), ("MK1", "mk-foto-111-sub-zero-bi-han.jpg", "Bi-Han, irmão mais velho e ambicioso.")], "post_ideia": "Desafio de identidade: associe cada Sub-Zero ao seu nome verdadeiro."},
    "tanya": {"nome": "Tanya", "titulo": "Líder Umgadi", "reino": "Outworld", "artefato": "Bastão Umgadi", "icone": "✦", "wiki": "https://mortalkombat.fandom.com/wiki/Tanya/Current_Timeline", "curiosidades": ["Em MK1, Tanya protege a família real como guerreira Umgadi.", "O romance secreto com Mileena é cânone em MK1; Taleena é o nome usado pelo fandom para o ship."], "eras": [("MK1", "mk-foto-114-tanya-mk1.jpg", "Guardiã da família real e parceira de Mileena na Nova Era.")], "post_ideia": "Tanya escreve sobre o conflito entre dever, votos Umgadi e afeto por Mileena."},
    "sindel": {"nome": "Sindel", "titulo": "Imperatriz de Outworld", "reino": "Outworld", "artefato": "Coroa e grito sônico", "icone": "♛", "wiki": "https://mortalkombat.fandom.com/wiki/Sindel", "curiosidades": ["Em MK11/Aftermath, Sindel é apresentada como vilã aliada a Shao Kahn.", "Em MK1, Sindel é mãe das gêmeas Mileena e Kitana, com postura mais protetora e política."], "eras": [("MK11", "mk-foto-106-sindel-mk11.jpg", "Rainha vilã e aliada de Shao Kahn."), ("MK1", "mk-foto-107-sindel.jpg", "Imperatriz e mãe das gêmeas da Nova Era.")], "post_ideia": "Sindel responde: duas eras, duas mães e duas histórias de Outworld."},
    "shang-tsung": {"nome": "Shang Tsung", "titulo": "Feiticeiro das almas", "reino": "Outworld", "artefato": "Ampulheta das almas", "icone": "🐍", "wiki": "https://mortalkombat.fandom.com/wiki/Shang_Tsung", "curiosidades": ["Na continuidade anterior, Shang Tsung está ligado à criação de Mileena nas flesh pits.", "A formulação segura é clone/híbrida criada nas flesh pits com material de Kitana e traços Tarkatanos."], "eras": [("MK11", "mk-foto-103-shang-tsung.jpg", "Feiticeiro, manipulador e mestre das almas."), ("MK1", "mk-foto-102-shang-tsung-2.jpg", "Versão reimaginada e ambiciosa da Nova Era.")], "post_ideia": "Shang Tsung tenta contar a origem de Mileena, mas os outros corrigem suas meias-verdades."},
}


def _variant(base, nome, titulo, era, imagem, wiki=None, extra=None):
    profile = dict(CORE_PROFILES[base])
    profile.update({"nome": nome, "titulo": titulo, "eras": [(era, imagem, titulo)], "wiki": wiki or profile["wiki"]})
    profile["curiosidades"] = list(profile["curiosidades"]) + ([extra] if extra else [])
    return profile


VARIANT_PROFILES = {
    "hanzo-hashashi-scorpion-mk11": _variant("scorpion", "Hanzo Hasashi / Scorpion", "Scorpion de MK11", "MK11", "mk-foto-099-scorpion.jpg", "https://mortalkombat.fandom.com/wiki/Hanzo_Hasashi", "Identidade: Hanzo Hasashi. Nesta continuidade, Kuai Liang é o Sub-Zero vivo.") ,
    "kuai-liang-sub-zero-mk11": _variant("sub-zero", "Kuai Liang / Sub-Zero", "Sub-Zero de MK11", "MK11", "mk-foto-038-kuai-liang-sub-zero-mk11.jpg", "https://mortalkombat.fandom.com/wiki/Kuai_Liang", "Identidade: Kuai Liang. Hanzo Hasashi é o Scorpion desta era."),
    "bi-han-sub-zero-mk11": _variant("sub-zero", "Bi-Han / Sub-Zero original", "Sub-Zero original da era anterior", "MK11 / continuidade anterior", "mk-foto-111-sub-zero-bi-han.jpg", "https://mortalkombat.fandom.com/wiki/Bi-Han", "Bi-Han foi o primeiro Sub-Zero e não deve ser confundido com Kuai Liang."),
    "kuai-liang-scorpion-mk1": _variant("scorpion", "Kuai Liang / Scorpion", "Scorpion da Nova Era", "MK1", "mk-foto-056-mk1-scorpion.jpg", "https://mortalkombat.fandom.com/wiki/Kuai_Liang/Current_Timeline", "Na Nova Era de Liu Kang, Kuai Liang assume o manto de Scorpion."),
    "bi-han-sub-zero-mk1": _variant("sub-zero", "Bi-Han / Sub-Zero", "Sub-Zero da Nova Era", "MK1", "mk-foto-111-sub-zero-bi-han.jpg", "https://mortalkombat.fandom.com/wiki/Bi-Han/Current_Timeline", "Na Nova Era, Bi-Han continua sendo o Sub-Zero e é irmão de Kuai Liang."),
    "kitana-revenant-mkx": _variant("kitana", "Kitana Revenant", "Kitana morta-viva", "MKX / Revenant", "mk-foto-032-kitana-revenant.jpg", "https://mortalkombat.fandom.com/wiki/Kitana/Alternate_Timeline", "Versão Revenant: não é a mesma Kitana viva de MK1."),
    "kitana-revenant-mk11": _variant("kitana", "Kitana Revenant", "Kitana morta-viva de MK11", "MK11 / Revenant", "mk-foto-032-kitana-revenant.jpg", "https://mortalkombat.fandom.com/wiki/Kitana/Alternate_Timeline", "Versão morta-viva ligada ao Netherrealm."),
    "liu-kang-revenant-mkx": _variant("liu-kang", "Liu Kang Revenant", "Liu Kang Revenant de MKX", "MKX / Revenant", "mk-foto-046-liu-kang-revenant.jpg", "https://mortalkombat.fandom.com/wiki/Liu_Kang/Alternate_Timeline", "Versão Revenant ligada ao Netherrealm; não é o Liu Kang Zumbi nem o Deus do Fogo."),
    "liu-kang-revenant-mk11": _variant("liu-kang", "Liu Kang Revenant", "Liu Kang Revenant de MK11", "MK11 / Revenant", "mk-foto-046-liu-kang-revenant.jpg", "https://mortalkombat.fandom.com/wiki/Liu_Kang/Alternate_Timeline", "Versão corrompida e antagonista; não confundir com Liu Kang Zumbi ou com o Deus do Fogo."),
    "liu-kang-zumbi": _variant("liu-kang", "Liu Kang Zumbi", "Liu Kang Zumbi", "Linha do tempo zumbi", "mk-foto-047-liu-kang-zumbi.jpg", "https://mortalkombat.fandom.com/wiki/Liu_Kang/Alternate_Timeline", "Esta é a versão Zumbi, separada do Revenant e do Deus do Fogo."),
}

VARIANT_PROFILES.update({
    "kitana-mk11": _variant("kitana", "Kitana / MK11", "Kitana da linha do tempo de MK11", "MK11", "mk-foto-030-kitana-mk-11.jpg", "https://mortalkombat.fandom.com/wiki/Kitana", "Nesta versão, Kitana é filha de Sindel e foi criada por Shao Kahn."),
    "kitana-mk1": _variant("kitana", "Kitana / MK1", "Kitana da Nova Era", "MK1", "mk-foto-031-kitana-mk1.jpg", "https://mortalkombat.fandom.com/wiki/Kitana/Current_Timeline", "Nesta versão, Kitana é irmã gêmea mais nova de Mileena."),
    "liu-kang-mk1": _variant("liu-kang", "Liu Kang / Deus do Fogo", "Liu Kang da Nova Era", "MK1", "mk-foto-048-liu-kang.jpg", "https://mortalkombat.fandom.com/wiki/Liu_Kang/Current_Timeline", "É o criador da Nova Era, não o Liu Kang Revenant."),
    "liu-kang-classic": _variant("liu-kang", "Liu Kang / Campeão", "Liu Kang campeão do Plano Terreno", "Era clássica", "mk-foto-048-liu-kang.jpg", "https://mortalkombat.fandom.com/wiki/Liu_Kang", "Perfil do campeão clássico; não reúne as versões Zumbi, Revenant ou Deus do Fogo."),
    "imperatriz-mileena": _variant("mileena", "Imperatriz Mileena", "Imperatriz de Outworld", "MK1 / Nova Era", "mk-foto-019-imperatriz-mileena.jpg", "https://mortalkombat.fandom.com/wiki/Mileena/Current_Timeline", "Esta é a Mileena da Nova Era como imperatriz; não é a clone de Kitana de MK11."),
})

DEFAULT_ARTIFACTS = {"jade": ("Bastão de Jade", "✦"), "johnny cage": ("Óculos de Johnny", "⌁"), "kenshi": ("Espada Sento", "⚔"), "kung lao": ("Chapéu Shaolin", "◉"), "raiden": ("Relâmpago", "ϟ"), "sonya blade": ("Rádio das Special Forces", "⌁"), "shao kahn": ("Martelo de guerra", "♜"), "mileena": ("Sais tarkatanos", "⚔"), "frost": ("Núcleo criônico", "❄")}

CHARACTER_MOTIFS = {
    "kitana": {"key": "kitana", "cor": "#4fb8c4", "glow": "#286b8c", "simbolo": "🪭", "codinome": "A LÂMINA AZUL DE EDENIA", "assinatura": "Elegância que corta", "descricao": "Leques de aço, estratégia e uma lealdade que atravessa qualquer linha do tempo.", "tecnicas": ["Leques de aço", "Vento de Edenia", "Estratégia real"]},
    "mileena": {"key": "mileena", "cor": "#d24b98", "glow": "#8b245f", "simbolo": "⚔", "codinome": "A HERDEIRA TARKATANA", "assinatura": "Sorriso antes do caos", "descricao": "Entre o trono, o Tarkat e a rivalidade com Kitana, cada post de Mileena é uma provocação.", "tecnicas": ["Sais tarkatanos", "Teleporte", "Fúria de Outworld"]},
    "liu-kang": {"key": "liu-kang", "cor": "#e4773f", "glow": "#a62b27", "simbolo": "🐉", "codinome": "O DEUS DO FOGO", "assinatura": "Fogo que cria mundos", "descricao": "O dragão de fogo representa criação, responsabilidade e a coragem de reescrever o destino.", "tecnicas": ["Dragão de fogo", "Punhos Shaolin", "Cronologia"]},
    "scorpion": {"key": "scorpion", "cor": "#e08a3d", "glow": "#9e2e23", "simbolo": "🦂", "codinome": "GET OVER HERE!", "assinatura": "A chama não se apaga", "descricao": "Kunai, fogo e honra: Hanzo ou Kuai Liang, o manto sempre carrega uma história diferente.", "tecnicas": ["Kunai e corrente", "Fogo infernal", "Shirai Ryu"]},
    "sub-zero": {"key": "sub-zero", "cor": "#69bde7", "glow": "#245e9b", "simbolo": "❄", "codinome": "LIN KUEI // ICE", "assinatura": "Disciplina congelada", "descricao": "Bi-Han e Kuai Liang dividem o gelo, mas não dividem a mesma ambição nem o mesmo destino.", "tecnicas": ["Criomancia", "Lin Kuei", "Clone de gelo"]},
    "tanya": {"key": "tanya", "cor": "#c59ae8", "glow": "#673a8a", "simbolo": "✦", "codinome": "A LÂMINA UMGADI", "assinatura": "Dever acima do medo", "descricao": "A guardiã de Mileena transforma voto, afeto e proteção em uma força silenciosa.", "tecnicas": ["Bastão Umgadi", "Acrobacia", "Guarda real"]},
    "sindel": {"key": "sindel", "cor": "#d88bd2", "glow": "#7b326c", "simbolo": "♛", "codinome": "A VOZ DE OUTWORLD", "assinatura": "Um grito derruba impérios", "descricao": "A coroa de Sindel pesa diferente em cada era, mas sua voz nunca deixa de comandar o campo.", "tecnicas": ["Grito sônico", "Cabelos vivos", "Coroa de Outworld"]},
    "shang-tsung": {"key": "shang-tsung", "cor": "#9bce63", "glow": "#386d37", "simbolo": "🐍", "codinome": "MESTRE DAS ALMAS", "assinatura": "Confie em ninguém", "descricao": "Toda verdade pode ser uma transformação quando Shang Tsung está contando a história.", "tecnicas": ["Metamorfose", "Magia das almas", "Manipulação"]},
}


def motif_for_profile(slug, profile):
    for key, motif in CHARACTER_MOTIFS.items():
        if slug == key or slug.startswith(key + "-") or key in slug:
            return motif
    return {"key": "default", "cor": "#e44d59", "glow": "#7d2638", "simbolo": profile.get("icone", "✦"), "codinome": "REGISTRO KOMBAT ZONE", "assinatura": "Cada reino tem sua própria história", "descricao": "Um perfil catalogado pela comunidade de fãs de Mortal Kombat.", "tecnicas": [profile.get("artefato", "Relíquia"), profile.get("reino", "Reino"), "Lore"]}


def profile_slug_for_name(name):
    key = (name or "").casefold().strip()
    aliases = {"scorpion / hanzo hasashi": "hanzo-hashashi-scorpion-mk11", "sub-zero / kuai liang": "kuai-liang-sub-zero-mk11", "sub-zero / bi-han": "bi-han-sub-zero-mk1", "bi-han sub-zero": "bi-han-sub-zero-mk1", "scorpion / kuai liang": "kuai-liang-scorpion-mk1", "kuai liang scorpion": "kuai-liang-scorpion-mk1", "kitana revenant": "kitana-revenant-mk11", "kitana nova era": "kitana-mk1", "liu kang": "liu-kang-classic", "liu kang revenant": "liu-kang-revenant-mk11", "zumbi liu kang": "liu-kang-zumbi", "deus do fogo liu kang": "liu-kang-mk1"}
    return aliases.get(key, key.replace(" ", "-").replace("/", "-"))


def _profile_for(personagem):
    slug = profile_slug_for_name(personagem.nome)
    if slug in VARIANT_PROFILES:
        return slug, VARIANT_PROFILES[slug]
    if slug in CORE_PROFILES:
        return slug, CORE_PROFILES[slug]
    key = personagem.nome.casefold()
    for core_slug, profile in CORE_PROFILES.items():
        if key == core_slug or key == profile["nome"].casefold():
            return core_slug, profile
    artifact, icon = DEFAULT_ARTIFACTS.get(key, (f"Relíquia de {personagem.nome}", "✦"))
    return slug, {"nome": personagem.nome, "titulo": personagem.titulo, "reino": personagem.reino, "artefato": artifact, "icone": icon, "wiki": f"https://mortalkombat.fandom.com/wiki/{personagem.nome.replace(' ', '_')}", "curiosidades": [f"Perfil catalogado da Kombat Zone: {personagem.descricao or personagem.titulo}.", "Use a página da comunidade para comparar esta versão com outras linhas do tempo."], "eras": [("Perfil da comunidade", None, personagem.titulo)], "post_ideia": f"{personagem.nome} conta uma curiosidade sobre seu reino."}


def _community_image(personagem, posts, used_images):
    """Escolhe uma imagem vertical/real para o cartão da Central de Lore."""
    static_root = Path(__file__).resolve().parent.parent / "static"
    candidates = []

    for post in posts:
        if not post.imagem:
            continue
        relative = post.imagem.removeprefix("static/")
        if (static_root / relative).is_file():
            candidates.append(relative)

    asset = asset_for_name(personagem.nome)
    if (static_root / "characters" / asset).is_file():
        candidates.append(f"characters/{asset}")

    for candidate in candidates:
        if candidate not in used_images:
            used_images.add(candidate)
            return candidate

    for asset_path in sorted((static_root / "characters").glob("*")):
        if asset_path.suffix.lower() not in {".jpg", ".jpeg", ".png", ".webp"}:
            continue
        if asset_path.name == "mortalkombatlogo.png":
            continue
        fallback = f"characters/{asset_path.name}"
        if fallback not in used_images:
            used_images.add(fallback)
            return fallback

    if candidates:
        return candidates[0]
    return None


def _community_characters():
    """Retorna um cartão único por personagem com ao menos uma publicação."""
    characters = []
    seen = set()
    used_images = set()

    people = (
        Personagem.query.join(Post, Post.personagem_id == Personagem.id)
        .distinct()
        .order_by(Personagem.nome.asc())
        .all()
    )

    for personagem in people:
        identity = " ".join((personagem.nome or "").casefold().split())
        if not identity or identity in seen:
            continue
        seen.add(identity)

        posts = (
            Post.query.filter_by(personagem_id=personagem.id)
            .order_by(Post.data_post.desc(), Post.id.desc())
            .all()
        )
        slug, profile = _profile_for(personagem)
        characters.append(
            {
                "nome": personagem.nome,
                "titulo": personagem.titulo,
                "reino": personagem.reino,
                "slug": slug,
                "imagem": _community_image(personagem, posts, used_images),
                "icone": profile.get("icone", "✦"),
                "post_count": len(posts),
                "motif": motif_for_profile(slug, profile),
            }
        )

    return characters


def init_app(app):
    app.jinja_env.globals["profile_slug_for_name"] = profile_slug_for_name

    @app.route("/personagem/<slug>")
    def personagem_perfil(slug):
        if slug == "liu-kang":
            slug = "liu-kang-classic"
        profile = VARIANT_PROFILES.get(slug) or CORE_PROFILES.get(slug)
        personagem = None
        for item in Personagem.query.all():
            current_slug, candidate = _profile_for(item)
            if current_slug == slug:
                personagem, profile = item, profile or candidate
                break
        if not profile:
            from flask import abort
            abort(404)
        posts = []
        if personagem:
            posts = (Post.query.filter_by(personagem_id=personagem.id)
                     .order_by(Post.data_post.desc(), Post.id.desc())
                     .limit(18).all())
        uid = session.get("usuario_id")
        curtidas = {item.post_id for item in Curtida.query.filter_by(usuario_id=uid).all()} if uid else set()
        reposts = {item.post_id for item in Repost.query.filter_by(usuario_id=uid).all()} if uid else set()
        return render_template("personagem.html", profile=profile, personagem=personagem,
                               slug=slug, motif=motif_for_profile(slug, profile), posts=posts,
                               curtidas=curtidas, reposts=reposts)

    @app.route("/desafios")
    def desafios():
        return render_template("desafios.html", characters=_community_characters())

    @app.route("/arsenal")
    def arsenal():
        return render_template("arsenal.html")
