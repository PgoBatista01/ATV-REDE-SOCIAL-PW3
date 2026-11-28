from __future__ import annotations

import hashlib

CHECKLIST_POSTS = [
  {
    "num": 1,
    "personagem": "Scorpion / Hanzo Hasashi",
    "handle": "HanzoHasashi_Official",
    "material": "Instagram (Feed) — Foto estética de churrasco ou lareira."
  },
  {
    "num": 2,
    "personagem": "Sub-Zero / Kuai Liang",
    "handle": "KuaiLiang_LinKuei",
    "material": "Reels / TikTok — Vídeo da rotina matinal minimalista."
  },
  {
    "num": 3,
    "personagem": "Johnny Cage",
    "handle": "JohnnyCageReal",
    "material": "Instagram (Feed) — Selfie no espelho da academia com óculos escuros de US$ 500."
  },
  {
    "num": 4,
    "personagem": "Sonya Blade",
    "handle": "Gen_SonyaBlade",
    "material": "Instagram (Feed) — Foto séria no quartel-general com uma caneca de café preto."
  },
  {
    "num": 5,
    "personagem": "Raiden",
    "handle": "DeusDoTrovao",
    "material": "X (Twitter) — Thread urgente sobre decisões cotidianas."
  },
  {
    "num": 6,
    "personagem": "Liu Kang",
    "handle": "LiuKang_Campeao",
    "material": "Instagram (Feed) — Foto meditando no topo de uma montanha ao nascer do sol."
  },
  {
    "num": 7,
    "personagem": "Kung Lao",
    "handle": "KungLao_O_Melhor",
    "material": "Instagram (Feed) — Selfie fazendo pose enquanto gira o chapéu no dedo."
  },
  {
    "num": 8,
    "personagem": "Kitana",
    "handle": "PrincesaKitana_Edenia",
    "material": "Instagram (Carrossel) — Fotos elegantes no palácio de Edenia com um leque na mão."
  },
  {
    "num": 9,
    "personagem": "Mileena",
    "handle": "Mileena_Oficial",
    "material": "Instagram (Stories) — Foto com filtro fofo de cachorrinho tentando esconder a boca."
  },
  {
    "num": 10,
    "personagem": "Jade",
    "handle": "Jade_GuardaReal",
    "material": "Instagram (Feed) — Foto de bastidores ajudando a arrumar o cabelo da Kitana."
  },
  {
    "num": 11,
    "personagem": "Jax Briggs",
    "handle": "MajorJax",
    "material": "TikTok — Vídeo mostrando treino de braços na academia levantando peso absurdo."
  },
  {
    "num": 12,
    "personagem": "Kano",
    "handle": "Kano_BlackDragon",
    "material": "Instagram (Stories) — Propaganda duvidosa de curso/produto pirata."
  },
  {
    "num": 13,
    "personagem": "Reptile / Syzoth",
    "handle": "Syzoth_Zaterra",
    "material": "Instagram (Feed) — Foto completamente vazia de uma parede ou floresta."
  },
  {
    "num": 14,
    "personagem": "Baraka",
    "handle": "Baraka_Tarkata",
    "material": "TikTok — Review de restaurante ou tutorial de culinária."
  },
  {
    "num": 15,
    "personagem": "Shang Tsung",
    "handle": "FeiticeiroShang",
    "material": "LinkedIn — Post estilo coach corporativo."
  },
  {
    "num": 16,
    "personagem": "Shao Kahn",
    "handle": "ImperadorShaoKahn",
    "material": "X (Twitter) — Tweet em caixa alta estilo tiozão bravo."
  },
  {
    "num": 17,
    "personagem": "Goro",
    "handle": "PrincipeGoro_Shokan",
    "material": "Instagram (Feed) — Foto segurando café, celular, halter e livro ao mesmo tempo."
  },
  {
    "num": 18,
    "personagem": "Kintaro",
    "handle": "Kintaro_Tigre",
    "material": "Instagram (Feed) — Foto dormindo no sol igual um gato gigante."
  },
  {
    "num": 19,
    "personagem": "Motaro",
    "handle": "Motaro_Centauro",
    "material": "X (Twitter) — Reclamação sobre transporte público e escadas."
  },
  {
    "num": 20,
    "personagem": "Sindel",
    "handle": "RainhaSindel",
    "material": "TikTok — Vídeo cantando no karaokê e estourando o microfone."
  },
  {
    "num": 21,
    "personagem": "Noob Saibot",
    "handle": "BiHan_Sombras",
    "material": "Instagram (Feed) — Foto totalmente preta com legenda melancólica."
  },
  {
    "num": 22,
    "personagem": "Smoke / Tomas",
    "handle": "OndeHaFumaca",
    "material": "TikTok — Trend de transição usando fumaça."
  },
  {
    "num": 23,
    "personagem": "Cyrax",
    "handle": "LK4D4_Cyrax",
    "material": "X (Twitter) — Desabafo sobre atualizações de sistema."
  },
  {
    "num": 24,
    "personagem": "Sektor",
    "handle": "LK9T9_Sektor",
    "material": "LinkedIn — Post sobre automação e eficiência."
  },
  {
    "num": 25,
    "personagem": "Ermac",
    "handle": "NosSomosErmac",
    "material": "Instagram (Stories) — Enquete nos Stories."
  },
  {
    "num": 26,
    "personagem": "Rain",
    "handle": "PrincipeRain_Edenia",
    "material": "Instagram (Feed) — Foto na piscina de borda infinita em dia de tempestade."
  },
  {
    "num": 27,
    "personagem": "Kabal",
    "handle": "Kabal_Velocidade",
    "material": "Strava / Instagram — Print de corrida de 42 km feita em 12 segundos."
  },
  {
    "num": 28,
    "personagem": "Nightwolf",
    "handle": "Matoka_Nightwolf",
    "material": "Instagram (Feed) — Foto com lobo espiritual na floresta."
  },
  {
    "num": 29,
    "personagem": "Stryker",
    "handle": "Oficial_Stryker",
    "material": "X (Twitter) — Tweet indignado no meio do apocalipse."
  },
  {
    "num": 30,
    "personagem": "Sheeva",
    "handle": "RainhaSheeva",
    "material": "Instagram (Feed) — Foto na academia fazendo supino com 4 halteres."
  },
  {
    "num": 31,
    "personagem": "Chameleon & Khameleon",
    "handle": "Ninjas_Ocultos",
    "material": "Instagram (Feed) — Foto mudando de cor a cada segundo."
  },
  {
    "num": 32,
    "personagem": "Quan Chi",
    "handle": "Feiticeiro_QuanChi",
    "material": "LinkedIn — Post sobre recrutamento de talentos."
  },
  {
    "num": 33,
    "personagem": "Shinnok",
    "handle": "LordeShinnok",
    "material": "X (Twitter) — Reclamação de pai/filho sobre os Deuses Ancestrais."
  },
  {
    "num": 34,
    "personagem": "Fujin",
    "handle": "DeusDoVento",
    "material": "TikTok — Vídeo voando e fazendo manobras no ar."
  },
  {
    "num": 35,
    "personagem": "Kenshi",
    "handle": "Kenshi_Sento",
    "material": "Instagram (Feed) — Foto segurando a espada Sento em um templo."
  },
  {
    "num": 36,
    "personagem": "Bo' Rai Cho",
    "handle": "Mestre_BoRaiCho",
    "material": "TikTok — Review de bebidas e comidas típicas da Exoterra."
  },
  {
    "num": 37,
    "personagem": "Frost",
    "handle": "Frost_LinKuei",
    "material": "X (Twitter) — Tweet reclamando de falta de reconhecimento."
  },
  {
    "num": 38,
    "personagem": "Nitara",
    "handle": "Nitara_Vaeternus",
    "material": "Instagram (Feed) — Selfie noturna com filtro gótico."
  },
  {
    "num": 39,
    "personagem": "Havik",
    "handle": "ClerigoDoKaos",
    "material": "X (Twitter) — Post completamente aleatório e sem sentido."
  },
  {
    "num": 40,
    "personagem": "Hotaru",
    "handle": "Comandante_Hotaru",
    "material": "LinkedIn — Textão sobre regras e organização."
  },
  {
    "num": 41,
    "personagem": "Ashrah",
    "handle": "Ashrah_Kriss",
    "material": "Instagram (Feed) — Foto da espada brilhando após derrotar demônios."
  },
  {
    "num": 42,
    "personagem": "Onaga",
    "handle": "ReiDragao_Onaga",
    "material": "Instagram (Feed) — Foto sentado no trono da Exoterra."
  },
  {
    "num": 43,
    "personagem": "Shujinko",
    "handle": "Jovem_Shujinko",
    "material": "Instagram (Stories) — Foto em viagem por todos os reinos."
  },
  {
    "num": 44,
    "personagem": "Li Mei",
    "handle": "LiMei_SunDo",
    "material": "Instagram (Feed) — Foto patrulhando as ruas."
  },
  {
    "num": 45,
    "personagem": "Tanya",
    "handle": "Tanya_Edenia",
    "material": "X (Twitter) — Tweet misterioso sobre alianças."
  },
  {
    "num": 46,
    "personagem": "Reiko",
    "handle": "General_Reiko",
    "material": "Instagram (Feed) — Foto escondido no quarto do Shao Kahn usando o elmo dele."
  },
  {
    "num": 47,
    "personagem": "Drahmin & Moloch",
    "handle": "Dupla_Oni",
    "material": "TikTok — Vídeo de melhores amigos no Submundo."
  },
  {
    "num": 48,
    "personagem": "Hsu Hao",
    "handle": "HsuHao_RedDragon",
    "material": "X (Twitter) — Tweet triste porque ninguém lembra dele."
  },
  {
    "num": 49,
    "personagem": "Mavado",
    "handle": "Mavado_RedDragon",
    "material": "Instagram (Feed) — Foto com ganchos elásticos."
  },
  {
    "num": 50,
    "personagem": "Kira & Kobra",
    "handle": "Novos_BlackDragon",
    "material": "Instagram (Feed) — Selfie em dupla."
  },
  {
    "num": 51,
    "personagem": "Sareena",
    "handle": "Sareena_Livre",
    "material": "Instagram (Feed) — Foto tomando café com Bi- Han / Sub-Zero."
  },
  {
    "num": 52,
    "personagem": "Taven & Daegon",
    "handle": "FilhosDeArgus",
    "material": "X (Twitter) — Briga de irmãos nos comentários."
  },
  {
    "num": 53,
    "personagem": "Meat",
    "handle": "Carne_Viva",
    "material": "Instagram (Feed) — Foto na academia sem pele."
  },
  {
    "num": 54,
    "personagem": "Blaze",
    "handle": "Elemental_Blaze",
    "material": "Instagram (Feed) — Foto no topo da pirâmide de Armageddon."
  },
  {
    "num": 55,
    "personagem": "Mokap",
    "handle": "Carlos_Mokap",
    "material": "TikTok — Vídeo mostrando os bastidores com bolinhas de captura de movimento."
  },
  {
    "num": 56,
    "personagem": "Cassie Cage",
    "handle": "CassieCage_SF",
    "material": "Instagram (Stories) — Selfie mascando chiclete com explosões ao fundo."
  },
  {
    "num": 57,
    "personagem": "Jacqui Briggs",
    "handle": "Jacqui_SF",
    "material": "Instagram (Feed) — Foto equipando as manoplas tecnológicas."
  },
  {
    "num": 58,
    "personagem": "Takeda Takahashi",
    "handle": "Takeda_ShiraiRyu",
    "material": "Instagram (Feed) — Foto com chicotes de plasma."
  },
  {
    "num": 59,
    "personagem": "Kung Jin",
    "handle": "KungJin_Arqueiro",
    "material": "X (Twitter) — Tweet sarcástico sobre a família."
  },
  {
    "num": 60,
    "personagem": "Kotal Kahn",
    "handle": "Imperador_Kotal",
    "material": "Instagram (Feed) — Foto tomando sol no topo da pirâmide."
  },
  {
    "num": 61,
    "personagem": "D'Vorah",
    "handle": "Enxame_DVorah",
    "material": "Instagram (Feed) — Foto close de insetos na floresta."
  },
  {
    "num": 62,
    "personagem": "Erron Black",
    "handle": "Pistoleiro_Erron",
    "material": "Instagram (Feed) — Foto em preto e branco no deserto com revólveres."
  },
  {
    "num": 63,
    "personagem": "Ferra / Torr",
    "handle": "FerraTorr_Dupla",
    "material": "TikTok — Vídeo da Ferra nas costas do Torr."
  },
  {
    "num": 64,
    "personagem": "Triborg",
    "handle": "Triborg_LK",
    "material": "LinkedIn — Post sobre fusão de sistemas."
  },
  {
    "num": 65,
    "personagem": "Skarlet",
    "handle": "Skarlet_Sangue",
    "material": "Instagram (Feed) — Foto estética tomando uma taça de líquido vermelho."
  },
  {
    "num": 66,
    "personagem": "Geras",
    "handle": "Geras_Tempo",
    "material": "X (Twitter) — Tweet filosófico sobre o tempo."
  },
  {
    "num": 67,
    "personagem": "Cetrion",
    "handle": "Deusa_Cetrion",
    "material": "Instagram (Feed) — Foto rodeada por flores, água e luz solar."
  },
  {
    "num": 68,
    "personagem": "Kollector",
    "handle": "Kollector_Tributos",
    "material": "OLX / Marketplace — Anúncio vendendo itens roubados de outros lutadores."
  },
  {
    "num": 69,
    "personagem": "Kronika",
    "handle": "GuardiaDoTempo",
    "material": "X (Twitter) — Tweet surtando com o Raiden e o Liu Kang."
  },
  {
    "num": 70,
    "personagem": "Deus do Fogo Liu Kang",
    "handle": "LiuKang_Guardiao",
    "material": "Instagram (Feed) — Foto contemplando a Ampulheta e o universo criado."
  },
  {
    "num": 71,
    "personagem": "Raiden Fazendeiro",
    "handle": "Raiden_Fengjian",
    "material": "Instagram (Feed) — Foto colhendo repolhos na vila de Fengjian."
  },
  {
    "num": 72,
    "personagem": "Kung Lao Nova Era",
    "handle": "KungLao_Fengjian",
    "material": "TikTok — Vídeo fazendo truques com o chapéu na casa de chá."
  },
  {
    "num": 73,
    "personagem": "Madame Bo",
    "handle": "MadameBo_CasaDeCha",
    "material": "Instagram (Feed) — Foto servindo chá com olhar severo."
  },
  {
    "num": 74,
    "personagem": "Johnny Cage Influenciador",
    "handle": "JohnnyCage_MK1",
    "material": "TikTok — Vídeo fazendo dancinha viral com Kenshi e Kung Lao no fundo."
  },
  {
    "num": 75,
    "personagem": "Kenshi Ex-Yakuza",
    "handle": "Kenshi_Takahashi",
    "material": "Instagram (Feed) — Foto de terno elegante em Tóquio."
  },
  {
    "num": 76,
    "personagem": "Bi-Han Sub-Zero",
    "handle": "BiHan_GraoMestre",
    "material": "X (Twitter) — Tweet frio e ambicioso sobre o Lin Kuei."
  },
  {
    "num": 77,
    "personagem": "Kuai Liang Scorpion",
    "handle": "KuaiLiang_ShiraiRyu",
    "material": "Instagram (Feed) — Foto no novo templo Shirai Ryu ao lado da Harumi."
  },
  {
    "num": 78,
    "personagem": "Tomas Smoke",
    "handle": "Tomas_LinKuei",
    "material": "Instagram (Stories) — Foto treinando com Kuai Liang."
  },
  {
    "num": 79,
    "personagem": "Imperatriz Mileena",
    "handle": "Imperatriz_Mileena",
    "material": "Instagram (Feed) — Foto oficial no trono da Exoterra com Kitana ao lado."
  },
  {
    "num": 80,
    "personagem": "Kitana Nova Era",
    "handle": "Princesa_KitanaMK1",
    "material": "Instagram (Feed) — Foto como general dos exércitos da Exoterra."
  },
  {
    "num": 81,
    "personagem": "Rainha Sindel Nova Era",
    "handle": "Sindel_Imperatriz",
    "material": "Instagram (Feed) — Retrato real majestoso em Sun Do."
  },
  {
    "num": 82,
    "personagem": "General Shao",
    "handle": "General_Shao",
    "material": "X (Twitter) — Tweet militarista reclamando das decisões da Sindel."
  },
  {
    "num": 83,
    "personagem": "Syzoth Reptile Humano",
    "handle": "Syzoth_Zaterra",
    "material": "Instagram (Feed) — Selfie tímida ao lado da Ashrah."
  },
  {
    "num": 84,
    "personagem": "Baraka Nova Era",
    "handle": "Baraka_Comerciante",
    "material": "X (Twitter) — Tweet emocional sobre sua história."
  },
  {
    "num": 85,
    "personagem": "Shang Tsung Charlatão",
    "handle": "Elixires_Shang",
    "material": "TikTok — Vídeo vendendo poções falsas na rua."
  },
  {
    "num": 86,
    "personagem": "Sektor Armadura",
    "handle": "Sektor_MK1",
    "material": "Instagram (Feed) — Foto ajustando sua armadura tecnológica vermelha."
  },
  {
    "num": 87,
    "personagem": "Cyrax Armadura",
    "handle": "Cyrax_MK1",
    "material": "X (Twitter) — Tweet refletindo sobre honra e escolhas."
  },
  {
    "num": 88,
    "personagem": "Noob Saibot Corrompido",
    "handle": "BiHan_Kaos",
    "material": "Instagram (Feed) — Foto sombria após a transformação pelo Titã Havik."
  },
  {
    "num": 89,
    "personagem": "Titã Shang Tsung",
    "handle": "Tita_ShangTsung",
    "material": "X (Twitter) — Tweet arrogante sobre sua própria linha do tempo."
  },
  {
    "num": 90,
    "personagem": "Titã Havik",
    "handle": "Tita_Havik",
    "material": "TikTok — Vídeo destruindo várias linhas do tempo ao mesmo tempo."
  },
  {
    "num": 91,
    "personagem": "Janet Cage",
    "handle": "JanetCage_Real",
    "material": "Instagram (Feed) — Selfie fazendo o mesmo gesto do Johnny Cage."
  },
  {
    "num": 92,
    "personagem": "Floyd O Ninja Rosa",
    "handle": "Floyd_Secreto",
    "material": "Instagram (Feed) — Foto misteriosa com filtro rosa neon."
  },
  {
    "num": 93,
    "personagem": "Dark Raiden",
    "handle": "Raiden_Implacavel",
    "material": "X (Twitter) — Tweet sombrio com amuleto rachado."
  },
  {
    "num": 94,
    "personagem": "Revenant Liu Kang & Kitana",
    "handle": "Imperadores_Submundo",
    "material": "Instagram (Feed) — Foto sombria no trono do Submundo."
  },
  {
    "num": 95,
    "personagem": "Cyber Sub-Zero",
    "handle": "LK52O_KuaiLiang",
    "material": "X (Twitter) — Tweet lutando contra a programação."
  },
  {
    "num": 96,
    "personagem": "Zumbi Liu Kang",
    "handle": "LiuKang_Correntes",
    "material": "Instagram (Feed) — Foto com correntes no escuro."
  },
  {
    "num": 97,
    "personagem": "Ninja Mime",
    "handle": "NinjaMime_Oficial",
    "material": "TikTok — Vídeo preso dentro de uma caixa invisível."
  },
  {
    "num": 98,
    "personagem": "O Grande Kung Lao",
    "handle": "Grande_KungLao",
    "material": "Instagram (Feed) — Foto clássica de 500 anos atrás."
  },
  {
    "num": 99,
    "personagem": "Argus & Delia",
    "handle": "Deuses_Edenia",
    "material": "X (Twitter) — Thread discutindo sobre o futuro dos filhos."
  },
  {
    "num": 100,
    "personagem": "Cole Young",
    "handle": "ColeYoung_MMA",
    "material": "Instagram (Feed) — Foto mostrando a marca de dragão no peito."
  },
  {
    "num": 101,
    "personagem": "Art Lean",
    "handle": "ArtLean_Torneio",
    "material": "X (Twitter) — Tweet antes de enfrentar o Goro."
  },
  {
    "num": 102,
    "personagem": "Siro & Taja",
    "handle": "Defensores_Conquest",
    "material": "Instagram (Feed) — Foto treinando com o Grande Kung Lao."
  },
  {
    "num": 103,
    "personagem": "Hydro",
    "handle": "Hydro_LinKuei",
    "material": "Instagram (Feed) — Foto manipulando água com armadura azul."
  },
  {
    "num": 104,
    "personagem": "Hornbuckle & Torch",
    "handle": "Fundo_Do_Pit",
    "material": "TikTok — Vídeo dançando na ponte ao fundo enquanto dois lutadores brigam."
  }
]

SOURCE_OVERRIDES = {
    70: ("Deus do Fogo Liu Kang", "DeusDoFogo_LiuKang", "Instagram / X — Foto de um pôr do sol perfeito sobre a Academia Wu Shi.", "Reescrevi os destinos de bilhões de almas para que houvesse paz... e vocês ainda brigam nos comentários. Tenham paciência, mortais. 🔥⏳ #NovaEra #PazNoPlanoTerreno"),
    71: ("Raiden Fazendeiro", "Raiden_Fazendeiro", "Instagram / TikTok — Selfie simples na plantação de repolhos de Fengjian antes de ir treinar.", "De colhendo repolhos com o Kung Lao a campeão do torneio da Exoterra. A vida muda rápido quando o Liu Kang aparece na sua porta! ⚡🥬 #Humildade #Fengjian"),
    72: ("Kung Lao Nova Era", "KungLao_OFavorito", "TikTok / Reels — Vídeo tentando fazer manobras radicais com o chapéu antes mesmo de ganhar poderes.", "O Liu Kang escolheu o Raiden pra ser o campeão, mas todo mundo sabe quem é o verdadeiro protagonista de Fengjian. 😎🎩 #FocoNoChapéu #Original"),
    73: ("Madame Bo", "MadameBo_Cha", "TikTok / Instagram — Vídeo preparando chá na casa de chá de Fengjian enquanto dá uma bronca no Kung Lao.", "Se não lavarem a louça depois do treino, vão levar vassourada de novo. Não importa se são campeões do Plano Terreno! 🍵🧹 #RespeitaAVó #ChaDeFengjian"),
    74: ("Johnny Cage Influenciador", "JohnnyCage_Real", "Instagram Reels — Tour pela mansão vazia depois que a ex-esposa levou tudo no divórcio.", "Perdi os móveis, perdi o carro, mas o carisma continua intacto! Aliás, tem um ninja de gelo e um cara de fogo na minha sala agora?! 😎🎬 #Caged #SemDublê"),
    75: ("Kenshi Ex-Yakuza", "Kenshi_Sento", "Instagram — Foto estilosa usando terno azul e segurando a espada Sento recém-recuperada.", "Não preciso enxergar para saber que esse terno ficou impecável. Obrigado ao @JohnnyCage_Real pelo empréstimo da jaqueta naquela missão. 🗡️🕶️ #HonraTakahashi"),
    76: ("Bi-Han Sub-Zero", "BiHan_LinKuei", "X (Twitter) / LinkedIn — Foto séria no templo congelado com cara de poucos amigos.", "O Lin Kuei não vai mais ficar nas sombras servindo de babá pro Liu Kang. É hora de liderar. E não, eu não vou sorrir pra foto. ❄️👑 #Ambição #LinKuei"),
    77: ("Kuai Liang Scorpion", "KuaiLiang_ShiraiRyu", "Instagram — Foto treinando com correntes em chamas ao lado da esposa Harumi.", "Meu irmão escolheu a ganância, então eu escolhi a honra. Nasce hoje o clã Shirai Ryu! 🔥🦂 #NovoComeço #Honra #ShiraiRyu"),
    78: ("Tomas Smoke", "Tomas_Fumaca", "Instagram Stories — Selfie fazendo sinal de paz ao lado do Kuai Liang.", "Não tenho sangue Lin Kuei e não tenho poderes mágicos, mas na base da bomba de fumaça e karambit eu resolvo! 💨🗡️ #IrmãoDeConsideração #ShiraiRyu"),
    79: ("Imperatriz Mileena", "Imperatriz_Mileena", "Instagram — Foto oficial no trono da Exoterra, usando máscara elegante para esconder o Tarkat.", "Governar a Exoterra exige força, sabedoria e uma equipe médica muito discreta. Pela glória do nosso reino! 👑💜 #Imperatriz #ExoterraUnida"),
    80: ("Kitana Nova Era", "Kitana_Exoterra", "Instagram — Foto ao lado de Mileena em um evento diplomático.", "Sempre ao lado da minha irmã. Juntas manteremos o legado de nossa mãe e a paz com o Plano Terreno. 🪭💙 #IrmãsReais #Lealdade"),
    81: ("Rainha Sindel Nova Era", "Sindel_RainhaMae", "Instagram — Retrato majestoso no palácio antes do torneio.", "Uma rainha protege suas filhas e seu povo acima de qualquer intriga do General Shao. ✨👑 #Realeza #Exoterra"),
    82: ("General Shao", "GeneralShao_Oficial", "X (Twitter) — Tweet indignado após uma reunião do conselho.", "A Imperatriz confia demais nos terráqueos e naquele feiticeiro charlatão! A Exoterra precisa de um líder de verdade! 🪓🛡️ #ForçaBruta #ExoterraPrimeiro"),
    41: ("Ashrah", "Ashrah_Kris", "Instagram — Foto da espada Kris brilhando a cada boa ação realizada.", "Mais um demônio derrotado, mais uma mancha escura sumindo da minha alma. O caminho da luz é longo, mas vale a pena! ✨🗡️ #Redenção #Submundo"),
    44: ("Li Mei", "LiMei_SunDo", "X (Twitter) — Aviso de utilidade pública da guarda da capital.", "Pessoal de Sun Do: favor não soltar fogos de artifício mágicos perto do festival da Imperatriz. Já temos problemas demais hoje! 🏮🚨 #SegurançaSunDo"),
    45: ("Tanya", "Tanya_Umgadi", "Instagram — Foto de guarda na porta dos aposentos reais com sua lança dourada.", "Juramento feito, dever cumprido. Ninguém toca na família real enquanto as Umgadi estiverem de pé. 🟡⚔️ #Umgadi #ProteçãoReal"),
    46: ("Reiko", "Reiko_Soldado", "Instagram / TikTok — Vídeo levantando pesos absurdos no quartel do exército imperial.", "Treino pesado todos os dias para honrar o General Shao. Sem magia, só força bruta e lealdade! 💪🩸 #SoldadoPerfeito #Exoterra"),
    32: ("Quan Chi", "QuanChi_Necromante", "Instagram — Selfie pálida após absorver magia das almas.", "Saí das minas de carvão direto para a alta feitiçaria. Nunca deixe ninguém dizer que você não pode roubar umas almas por aí! 💀🟢 #GlowUpSombrio"),
    38: ("Nitara", "Nitara_Vampira", "Instagram (Noturno) — Selfie no telhado à noite com asas abertas sob a lua cheia.", "Tudo o que faço é para salvar meu povo da fome em Vaeternus... mas não vou negar que a noite está ótima. 🦇🩸 #Vaeternus #CriaturaDaNoite"),
    39: ("Havik", "Havik_KaosTotal", "TikTok — Vídeo arrancando o próprio braço para usar como bastão e rindo.", "Cansado das regras chatas de Seido? Quebre o sistema (e alguns ossos também)! Viva o Kaos! 🤪💥 #Anarquia #SemRegras"),
    66: ("Geras", "Geras_Eterno", "X (Twitter) — Post filosófico observando as linhas do tempo.", "Já vi bilhões de futuros possíveis, e em todos eles o Johnny Cage esquece de pagar o aluguel. ⏳🏜️ #GuardiãoDoTempo #NovaEra"),
    83: ("Syzoth Reptile Humano", "Syzoth_Zaterra", "TikTok / Instagram — Vídeo mudando rapidamente da forma humana para a forma de lagarto gigante e voltando.", "Passei a vida inteira sendo excluído em Zaterra por saber virar humano... agora tenho amigos no Plano Terreno e uma namorada demônio! 🦎💚 #Aceitação #NovaEra"),
    84: ("Baraka Nova Era", "Baraka_Tarkat", "X (Twitter) — Desabafo sincero sobre a vida na colônia.", "Eu era um mercador respeitado até pegar essa maldita doença de Tarkat. Pelo menos o Liu Kang e o Syzoth não nos tratam como monstros. ⚔️🩹 #Sobrevivência"),
    85: ("Shang Tsung Charlatão", "ShangTsung_Elixir", "Instagram / TikTok — Vídeo estilo vendedor de curso/produto milagroso na feira da Exoterra.", "Cansado de dores nas costas? Meu Elixir Vital cura tudo na hora! (Resultados não garantidos se você não tiver alma). 🧪🐍 #Empreendedorismo #Exoterra"),
    86: ("Sektor Armadura", "Sektor_LinKuei", "LinkedIn / Instagram — Foto da nova armadura vermelha de alta tecnologia sendo polida.", "Ciência e disciplina superam qualquer magia antiga. Totalmente leal à visão do Grão-Mestre Bi-Han! 🚀🔴 #TecnologiaLinKuei #Inovação"),
    87: ("Cyrax Armadura", "Cyrax_Guerreira", "X (Twitter) — Post reflexivo após descobrir os planos ocultos do Bi-Han.", "Acreditei que estávamos lutando pela honra do clã, não por traição. Hora de recalibrar minhas escolhas. 🟡⚡ #HonraAcimaDeTudo #NovaEra"),
    88: ("Noob Saibot Corrompido", "BiHan_Kaos", "Instagram — Foto sombria cercado de clones de sombras do abismo.", "O Titã Havik tentou me transformar em sua arma, mas a escuridão agora obedece apenas a mim! 🖤👤 #PoderAbsoluto #NoobSaibot"),
    89: ("Titã Shang Tsung", "Tita_ShangTsung", "Instagram — Foto na frente da própria Ampulheta com sorriso maligno.", "Achou mesmo que eu não tinha vencido no meu universo, Liu Kang? Sua linha do tempo é a próxima da lista! ⏳😈 #MultiversoMK #Supremacia"),
    90: ("Titã Havik", "Tita_Havik", "X (Twitter) — Tweet totalmente caótico misturando letras e símbolos.", "FUSÃO DE LINHAS DO TEMPO CONCLUÍDA! AGORA TODO MUNDO VAI BRIGAR SEM MOTIVO NENHUM! HAHAHAHA! 🔥🌀 #ReinaOKaos"),
    91: ("Janet Cage", "JanetCage_Oficial", "Instagram — Selfie usando óculos escuros e fazendo pose de ação.", "Qualquer coisa que o Johnny faz, eu faço melhor e com mais estilo! 😎🎬 #MultiversoCage #SemDublê"),
    92: ("Floyd O Ninja Rosa", "Floyd_NinjaRosa", "Instagram Stories — Foto misteriosa aparecendo por 1 segundo e sumindo na tela.", "Vocês passaram meses procurando pistas para me achar... Apareci, dei um oi e já vou embora! 🌸🥷 #SegredoMK1 #NinjaRosa"),
    31: ("Kameos Clássicos", "Kameos_MK1", "TikTok — Vídeo entrando na luta por 3 segundos, dando um golpe e saindo correndo.", "Entrou, ajudou no combo, fez a pose clássica e foi embora. Melhor carga horária de trabalho da história! 🕹️💥 #KameoFighter #Nostalgia"),
}
for _item in CHECKLIST_POSTS:
    if _item["num"] in SOURCE_OVERRIDES:
        _name, _handle, _material, _caption = SOURCE_OVERRIDES[_item["num"]]
        _item.update(personagem=_name, handle=_handle, material=_material, caption=_caption, source_override=True)

# Assets reais presentes em static/characters; variantes usam a arte correta disponível.
ALIASES = [
    (("kameos",), "kameos-mk1.jpg"),
    (("cyber sub-zero",), "mortal-kombat-cyber-sub-zero.jpg"),
    (("revenant liu kang",), "revenant-liu-kang-kitana.jpg"),
    (("liu kang revenant",), "liu-kang-zumbi.jpg"),
    (("kitana revenant",), "kitana-mk1.jpg"),
    (("zumbi liu kang",), "liu-kang-zumbi.jpg"),
    (("dark raiden",), "d-a-r-k-r-a-i-d-e-n.jpg"),
    (("deus do fogo liu kang",), "liu-kang-2.jpg"),
    (("imperatriz mileena",), "mileena-kitana-mk1.jpg"),
    (("kitana nova era", "princesa kitana mk1"), "kitana-mk1.jpg"),
    (("rainha sindel nova era",), "sindel.jpg"),
    (("kung lao",), "kung-lao.jpg"),
    (("liu kang",), "liu-kang.jpg"),
    (("shang tsung",), "shang-tsung.jpg"),
    (("shao kahn", "general shao"), "shao-kahn.jpg"),
    (("sub-zero", "bi-han"), "sub-zero-bi-han.jpg"),
    (("scorpion",), "scorpion.jpg"),
    (("janet cage",), "janet-cage-mortal-kombat-1.jpg"),
    (("ninja mime",), "johnny-cage-ninja-mime-mk11.jpg"),
    (("johnny cage",), "johnny-cage.jpg"),
    (("sonya",), "sonya-blade.jpg"),
    (("raiden",), "raiden.jpg"),
    (("kitana",), "kitana-mk1.jpg"),
    (("mileena",), "mileena.jpg"),
    (("jade",), "jade.jpg"),
    (("kenshi",), "kenshi.jpg"),
    (("kano",), "kano.jpg"),
    (("reptile", "syzoth"), "reptile.jpg"),
    (("baraka",), "mk1-baraka.jpg"),
    (("goro",), "goro.jpg"),
    (("motaro",), "motaro.jpg"),
    (("sindel",), "sindel-mk11.jpg"),
    (("cyrax",), "cyrax.jpg"),
    (("sektor",), "sektor-mk1.jpg"),
    (("stryker",), "stryker.jpg"),
    (("quan chi",), "quan-chi-mk1.jpg"),
    (("frost",), "frost.jpg"),
    (("nitara",), "nitara-mk1.jpg"),
    (("havik",), "havik-icon-27.jpg"),
    (("hotaru",), "hotaru.jpg"),
    (("ashrah",), "mk1-ashrah.jpg"),
    (("shujinko",), "mortal-kombat-shujinko.jpg"),
    (("li mei",), "li-mei-the-first-constable-mk1.jpg"),
    (("tanya",), "tanya-mk1.jpg"),
    (("reiko",), "reiko-mortal-kombat-1-twitter-creditos-rainyjady.jpg"),
    (("drahmin",), "drahmin-mortal-kombat.jpg"),
    (("hsu hao",), "hsu-hao-mortal-kombat.jpg"),
    (("blaze",), "blaze-vs-mode.jpg"),
    (("jacqui",), "jacqui-briggs-mortal-kombat.jpg"),
    (("takeda",), "takeda-takahashi.jpg"),
    (("kung jin",), "kung-jin.jpg"),
    (("kotal",), "kotal-kahn.jpg"),
    (("d'vorah", "dvorah"), "dvorah.jpg"),
    (("erron black",), "mortal-kombat-11-erron-black.jpg"),
    (("skarlet",), "skarlet.jpg"),
    (("geras",), "mk1-geras.jpg"),
    (("cetrion",), "cetrion.jpg"),
    (("kollector",), "kollector-mortal-kombat-11-twitter-creditos-rainyjady.jpg"),
    (("kronika",), "kronika-by-shyngyskhan.jpg"),
    (("floyd",), "floyd-mk1.jpg"),
    (("cole young",), "cole-young.jpg"),
]
FALLBACKS = [
    "personagem-2b2d41ed.jpg", "personagem-19e60d05.jpg", "personagem-2782ee79.jpg",
    "personagem-40d542b4.jpg", "personagem-56fa409b.jpg", "personagem-65b94bb3.jpg",
    "personagem-8d161d01.jpg", "personagem-8e9eb038.jpg", "personagem-9f48991a.jpg",
    "personagem-a1102a4c.jpg", "personagem-a74729c1.jpg", "personagem-b3bc3ac2.jpg",
    "personagem-b99dbb2a.jpg", "personagem-bfb079f6.jpg", "personagem-c18e5898.jpg",
    "personagem-dc761e3c.jpg", "personagem-f0e87e8e.jpg", "download.jpg",
]

def asset_for_name(name: str) -> str:
    value = name.casefold()
    for tokens, asset in ALIASES:
        if any(token in value for token in tokens):
            return asset
    digest = int(hashlib.sha1(value.encode()).hexdigest()[:8], 16)
    return FALLBACKS[digest % len(FALLBACKS)]


POST_ASSETS = {
    6: "liu-kang.jpg",
    8: "kitana-mk1.jpg",
    20: "sindel-mk11.jpg",
    70: "liu-kang-2.jpg",
    79: "mileena-kitana-mk1.jpg",
    80: "kitana-mk1.jpg",
    81: "sindel.jpg",
    94: "liu-kang-zumbi.jpg",
    96: "liu-kang-zumbi.jpg",
}

SPECIAL_CAPTIONS = {
    6: "Silêncio, respiração e o primeiro raio de sol. O equilíbrio começa antes da batalha.",
    8: "Edenia sempre será minha casa. Leque em mãos, postura firme e olhos no horizonte. 💙",
    20: "Quando a música começa, até o microfone precisa se curvar. 🎤",
    70: "A Ampulheta está sob minha guarda. Cada reino, cada escolha e cada amanhecer merecem um futuro melhor. 🔥",
    79: "O trono é meu. Kitana ao meu lado, e Exoterra sob o meu comando. 👑",
    80: "General de Exoterra. Não preciso de uma coroa para proteger o meu povo. 💙",
    81: "Sun Do é o meu reino. Minha voz será ouvida em todos os cantos de Outworld. 👑",
    94: "No Submundo, reinamos juntos. A eternidade não apagou o vínculo entre nós. 🖤",
    96: "As correntes não me prendem. Elas apenas lembram os reinos do que eu me tornei. 🔥",
}


def asset_for_item(item: dict) -> str:
    return POST_ASSETS.get(item["num"], asset_for_name(item["personagem"]))



PROFILE_NAMES = {
    94: "Kitana Revenant",
}


def profile_name_for_item(item: dict) -> str:
    return PROFILE_NAMES.get(item["num"], item["personagem"])


def has_profile_asset(name: str) -> bool:
    return asset_for_name(name) not in FALLBACKS

def caption_for_item(item: dict) -> str:
    if item.get("caption"):
        return item["caption"]
    if item["num"] in SPECIAL_CAPTIONS:
        return SPECIAL_CAPTIONS[item["num"]]
    detail = item["material"].split(" — ", 1)[-1].strip().rstrip(".")
    prefixes = (
        "Foto ", "Fotos ", "Selfie ", "Vídeo ", "Tweet ", "Thread ", "Post ",
        "Print ", "Review ", "Propaganda ", "Reclamação ", "Enquete ",
        "Textão ", "Anúncio ", "Retrato ",
    )
    for prefix in prefixes:
        if detail.startswith(prefix):
            detail = detail[len(prefix):]
            break
    detail = detail[:1].upper() + detail[1:]
    return f"{detail}."


def section_for_number(number: int) -> tuple[str, str]:
    if number <= 31: return ("Clássicos", "#d84a32")
    if number <= 55: return ("Era 3D", "#8d6db0")
    if number <= 69: return ("Era Netherrealm", "#4e9aa2")
    if number <= 92: return ("Nova Era de Liu Kang", "#c28a45")
    return ("Linhas do tempo e lore", "#6c7fc4")
