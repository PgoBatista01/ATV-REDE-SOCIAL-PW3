from flask import render_template
from models.database import Personagem


CORE_PROFILES = {
    "kitana": {
        "nome": "Kitana",
        "titulo": "Princesa de Edenia",
        "reino": "Edenia",
        "artefato": "Leques de aço",
        "icone": "🪭",
        "wiki": "https://mortalkombat.fandom.com/wiki/Kitana",
        "curiosidades": [
            "Em MK11, Kitana é filha de Sindel e foi criada por Shao Kahn.",
            "Na Nova Era de MK1, Kitana é irmã gêmea mais nova de Mileena e protege o segredo de Tarkat.",
            "Kitana Revenant é uma versão morta-viva de outra continuidade; ela não deve ser misturada com a princesa viva de MK1.",
        ],
        "eras": [
            ("MK11", "kitana-mk-11.jpg", "Princesa, guerreira e Kahn de Outworld na linha do tempo de Kronika."),
            ("MK1", "kitana-mk1.jpg", "Irmã gêmea de Mileena e princesa da Nova Era."),
            ("Revenant", "revenant-liu-kang-kitana.jpg", "Versão morta-viva ligada ao Netherrealm; use como continuidade separada."),
        ],
        "post_ideia": "Kitana explica ao fandom por que a irmã que ela protege muda de origem conforme a linha do tempo.",
    },
    "mileena": {
        "nome": "Mileena",
        "titulo": "Imperatriz de Outworld / Princesa Tarkat",
        "reino": "Outworld",
        "artefato": "Sais tarkatanos",
        "icone": "⚔",
        "wiki": "https://mortalkombat.fandom.com/wiki/Mileena",
        "curiosidades": [
            "Em MK11, Mileena é clone/híbrida de Kitana, criada por Shang Tsung nas flesh pits a mando de Shao Kahn.",
            "Em MK1, Mileena é a irmã gêmea biológica mais velha de Kitana, filha de Sindel e Jerrod.",
            "A Tarkat de MK1 é uma doença dessa continuidade; ela não deve ser usada para explicar automaticamente o visual de Mileena em MK11.",
        ],
        "eras": [
            ("MK11", "mileena.jpg", "Clone de Kitana e rival pelo trono de Outworld."),
            ("MK1", "mileena.jpg", "Herdeira afetada por Tarkat e irmã mais velha de Kitana."),
        ],
        "post_ideia": "Mileena conta a diferença entre ser criada nas flesh pits e nascer como herdeira de Sindel.",
    },
    "liu-kang": {
        "nome": "Liu Kang",
        "titulo": "Deus do Fogo",
        "reino": "Earthrealm",
        "artefato": "Dragão de fogo",
        "icone": "🐉",
        "wiki": "https://mortalkombat.fandom.com/wiki/Liu_Kang",
        "curiosidades": [
            "Liu Kang e Kitana têm um romance recorrente nas continuidades clássica e anterior à Nova Era.",
            "Liu Kang Revenant é uma versão corrompida e antagonista, não o mesmo personagem que o Deus do Fogo.",
            "Em MK1, Liu Kang reescreve o universo como Deus do Fogo, mas a Kitana nativa da Nova Era não deve ser confundida com uma Kitana Titã de outra linha do tempo.",
        ],
        "eras": [
            ("MK11", "liu-kang-2.jpg", "Campeão vivo e, depois, Deus do Fogo."),
            ("MK1", "liu-kang.jpg", "Criador da Nova Era e protetor dos reinos."),
            ("Revenant", "liu-kang-zumbi.jpg", "Soberano morto-vivo do Netherrealm em continuidade alternativa."),
        ],
        "post_ideia": "Liu Kang narra como o fogo pode ser criação, destino e responsabilidade.",
    },
    "scorpion": {
        "nome": "Scorpion",
        "titulo": "Guardião do Shirai Ryu",
        "reino": "Earthrealm",
        "artefato": "Kunai e escorpião",
        "icone": "🦂",
        "wiki": "https://mortalkombat.fandom.com/wiki/Scorpion",
        "curiosidades": [
            "Em MK11, Scorpion é Hanzo Hasashi; em MK1, o manto de Scorpion é assumido por Kuai Liang.",
            "A troca de identidade em MK1 não é um detalhe de roupa: muda parentescos, motivações e o conflito com Bi-Han.",
        ],
        "eras": [("MK11", "mk1-scorpion.jpg", "Hanzo Hasashi, fogo, vingança e Shirai Ryu."), ("MK1", "mk1-scorpion.jpg", "Kuai Liang em uma Nova Era reimaginada.")],
        "post_ideia": "Quiz: quem veste o manto de Scorpion em cada linha do tempo?",
    },
    "sub-zero": {
        "nome": "Sub-Zero",
        "titulo": "Grão-Mestre Lin Kuei",
        "reino": "Earthrealm",
        "artefato": "Medalhão de gelo",
        "icone": "❄",
        "wiki": "https://mortalkombat.fandom.com/wiki/Sub-Zero",
        "curiosidades": [
            "Em MK11, o Sub-Zero é Kuai Liang; Bi-Han foi o Sub-Zero original.",
            "Em MK1, Bi-Han mantém o manto de Sub-Zero e entra em conflito ideológico com o irmão Kuai Liang, que se tornou Scorpion.",
        ],
        "eras": [("MK11", "kuai-liang-sub-zero-mk11.jpg", "Kuai Liang, irmão de Bi-Han."), ("MK1", "sub-zero-bi-han.jpg", "Bi-Han, irmão mais velho e ambicioso.")],
        "post_ideia": "Desafio de identidade: associe cada Sub-Zero ao seu nome verdadeiro.",
    },
    "tanya": {
        "nome": "Tanya",
        "titulo": "Líder Umgadi",
        "reino": "Outworld",
        "artefato": "Bastão Umgadi",
        "icone": "✦",
        "wiki": "https://mortalkombat.fandom.com/wiki/Tanya/Current_Timeline",
        "curiosidades": [
            "Em MK1, Tanya protege a família real como guerreira Umgadi.",
            "O romance secreto com Mileena é cânone em MK1; Taleena é o nome usado pelo fandom para o ship.",
        ],
        "eras": [("MK1", "tanya-mk1.jpg", "Guardiã da família real e parceira de Mileena na Nova Era.")],
        "post_ideia": "Tanya escreve sobre o conflito entre dever, votos Umgadi e afeto por Mileena.",
    },
    "sindel": {
        "nome": "Sindel",
        "titulo": "Imperatriz de Outworld",
        "reino": "Outworld",
        "artefato": "Coroa e grito sônico",
        "icone": "♛",
        "wiki": "https://mortalkombat.fandom.com/wiki/Sindel",
        "curiosidades": [
            "Em MK11/Aftermath, Sindel é apresentada como vilã aliada a Shao Kahn.",
            "Em MK1, Sindel é mãe das gêmeas Mileena e Kitana, com uma postura mais protetora e política.",
        ],
        "eras": [("MK11", "sindel-mk11.jpg", "Rainha vilã e aliada de Shao Kahn."), ("MK1", "sindel.jpg", "Imperatriz e mãe das gêmeas da Nova Era.")],
        "post_ideia": "Sindel responde: duas eras, duas mães e duas histórias de Outworld.",
    },
    "shang-tsung": {
        "nome": "Shang Tsung",
        "titulo": "Feiticeiro das almas",
        "reino": "Outworld",
        "artefato": "Ampulheta das almas",
        "icone": "🐍",
        "wiki": "https://mortalkombat.fandom.com/wiki/Shang_Tsung",
        "curiosidades": [
            "Na continuidade anterior, Shang Tsung está ligado à criação de Mileena nas flesh pits.",
            "Não use a frase ‘Kitana foi feita dos ossos de carne de Shang Tsung’: a formulação segura é clone/híbrida criada nas flesh pits com material de Kitana e traços Tarkatanos.",
        ],
        "eras": [("MK11", "shang-tsung.jpg", "Feiticeiro, manipulador e mestre das almas."), ("MK1", "shang-tsung-2.jpg", "Versão reimaginada e ambiciosa da Nova Era.")],
        "post_ideia": "Shang Tsung tenta contar a origem de Mileena, mas os outros personagens corrigem suas meias-verdades.",
    },
}

DEFAULT_ARTIFACTS = {
    "jade": ("Bastão de Jade", "✦"), "johnny cage": ("Óculos de Johnny", "⌁"), "kenshi": ("Espada Sento", "⚔"),
    "kung lao": ("Chapéu Shaolin", "◉"), "raiden": ("Relâmpago", "ϟ"), "sonya blade": ("Rádio das Special Forces", "⌁"),
    "shao kahn": ("Martelo de guerra", "♜"), "mileena": ("Sais tarkatanos", "⚔"), "frost": ("Núcleo criônico", "❄"),
}


def _profile_for(personagem):
    key = personagem.nome.casefold()
    for slug, profile in CORE_PROFILES.items():
        if slug in key or profile["nome"].casefold() in key:
            return slug, profile
    artifact, icon = DEFAULT_ARTIFACTS.get(key, (f"Relíquia de {personagem.nome}", "✦"))
    slug = key.replace(" ", "-").replace("/", "-")
    return slug, {
        "nome": personagem.nome, "titulo": personagem.titulo, "reino": personagem.reino,
        "artefato": artifact, "icone": icon,
        "wiki": f"https://mortalkombat.fandom.com/wiki/{personagem.nome.replace(' ', '_')}",
        "curiosidades": [f"Perfil catalogado da Kombat Zone: {personagem.descricao or personagem.titulo}.", "Use a página da comunidade para comparar esta versão com outras linhas do tempo."],
        "eras": [("Perfil da comunidade", None, personagem.titulo)],
        "post_ideia": f"{personagem.nome} conta uma curiosidade sobre seu reino.",
    }


def init_app(app):
    @app.route("/personagem/<slug>")
    def personagem_perfil(slug):
        personagem = None
        profile = CORE_PROFILES.get(slug)
        if not profile:
            for core_slug, candidate in CORE_PROFILES.items():
                if slug.startswith(core_slug):
                    profile = candidate
                    break
        for item in Personagem.query.all():
            current_slug, _ = _profile_for(item)
            if current_slug == slug:
                personagem = item
                break
        if not profile and personagem:
            _, profile = _profile_for(personagem)
        if not profile:
            from flask import abort
            abort(404)
        return render_template("personagem.html", profile=profile, personagem=personagem, slug=slug)

    @app.route("/desafios")
    def desafios():
        return render_template("desafios.html", profiles=list(CORE_PROFILES.values()))
