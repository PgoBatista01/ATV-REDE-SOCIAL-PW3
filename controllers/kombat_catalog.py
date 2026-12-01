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

IDEAS_100 = [{'character': 'Scorpion',
  'handle': 'HanzoHasashi_Official',
  'format': 'Instagram (Foto)',
  'idea': "Instagram (Foto): Foto de um churrasco super passado do ponto. Legenda: 'Fui tentar grelhar uma picanha e "
          "usei o Hellfire sem querer. Alguém aceita carvão? 🔥🥩 #ShiraiRyu #ChurrascoDoInferno'",
  'caption': 'Fui tentar grelhar uma picanha e usei o Hellfire sem querer. Alguém aceita carvão? 🔥🥩 #ShiraiRyu '
             '#ChurrascoDoInferno',
  'character_index': 1},
 {'character': 'Scorpion',
  'handle': 'HanzoHasashi_Official',
  'format': 'X (Twitter)',
  'idea': "X (Twitter): Tweet: 'GET OVER HERE! (Eu chamando o entregador do iFood que passou direto pela minha rua).'",
  'caption': 'GET OVER HERE! (Eu chamando o entregador do iFood que passou direto pela minha rua).',
  'character_index': 2},
 {'character': 'Scorpion',
  'handle': 'HanzoHasashi_Official',
  'format': 'TikTok (Reels)',
  'idea': 'TikTok (Reels): Tutorial de culinária picante testando as pimentas mais fortes do mundo sem suar uma gota. '
          "'Isso aqui tem gosto de água com açúcar.'",
  'caption': 'Isso aqui tem gosto de água com açúcar.',
  'character_index': 3},
 {'character': 'Scorpion',
  'handle': 'HanzoHasashi_Official',
  'format': 'Instagram (Stories)',
  'idea': "Instagram (Stories): Enquete: 'O que irrita mais? [ ] O Wi-Fi cair na ranked [ ] O Quan Chi mentindo de "
          "novo'",
  'caption': 'O que irrita mais? [ ] O Wi-Fi cair na ranked [ ] O Quan Chi mentindo de novo',
  'character_index': 4},
 {'character': 'Sub-Zero',
  'handle': 'KuaiLiang_LinKuei',
  'format': 'Instagram (Reels)',
  'idea': "Instagram (Reels): Rotina matinal às 4h30 da manhã entrando numa banheira de gelo feita por ele mesmo. 'Sem "
          "desculpas. O foco traz a disciplina. ❄️🧊 #MindsetLinKuei'",
  'caption': 'Sem desculpas. O foco traz a disciplina. ❄️🧊 #MindsetLinKuei',
  'character_index': 1},
 {'character': 'Sub-Zero',
  'handle': 'KuaiLiang_LinKuei',
  'format': 'X (Twitter)',
  'idea': "X (Twitter): Tweet: 'O verão no Plano Terreno é insuportável. Estou aceitando freelas para gelar bebidas em "
          "festas.'",
  'caption': 'O verão no Plano Terreno é insuportável. Estou aceitando freelas para gelar bebidas em festas.',
  'character_index': 2},
 {'character': 'Sub-Zero',
  'handle': 'KuaiLiang_LinKuei',
  'format': 'TikTok',
  'idea': "TikTok: Trend 'O que tem na minha geladeira' mostrando apenas cubos de gelo, água gelada e cabeças de "
          'bonecos de treino congeladas.',
  'caption': 'O que tem na minha geladeira',
  'character_index': 3},
 {'character': 'Sub-Zero',
  'handle': 'KuaiLiang_LinKuei',
  'format': 'Instagram (Foto)',
  'idea': "Instagram (Foto): Foto tentando tirar uma selfie sorrindo, mas com a cara totalmente séria de sempre. 'Dia "
          "incrível com o clã.'",
  'caption': 'Dia incrível com o clã.',
  'character_index': 4},
 {'character': 'Johnny Cage',
  'handle': 'JohnnyCageReal',
  'format': 'Instagram (Foto)',
  'idea': "Instagram (Foto): Selfie no espelho da academia mostrando o abdômen e os óculos de US$ 500. 'Salvando o "
          "Plano Terreno às 14h, estreia do meu filme às 20h. 😎🎬 #SemDublê'",
  'caption': 'Salvando o Plano Terreno às 14h, estreia do meu filme às 20h. 😎🎬 #SemDublê',
  'character_index': 1},
 {'character': 'Johnny Cage',
  'handle': 'JohnnyCageReal',
  'format': 'TikTok',
  'idea': 'TikTok: Dancinha viral no meio de uma invasão da Exoterra enquanto o Raiden briga lá no fundo.',
  'caption': 'Dancinha viral no meio de uma invasão da Exoterra enquanto o Raiden briga lá no fundo.',
  'character_index': 2},
 {'character': 'Johnny Cage',
  'handle': 'JohnnyCageReal',
  'format': 'X (Twitter)',
  'idea': "X (Twitter): Tweet: 'Acabei de receber o roteiro de Ninja Mime 4. Vai ganhar o Oscar, podem printar.'",
  'caption': 'Acabei de receber o roteiro de Ninja Mime 4. Vai ganhar o Oscar, podem printar.',
  'character_index': 3},
 {'character': 'Johnny Cage',
  'handle': 'JohnnyCageReal',
  'format': 'Instagram (Stories)',
  'idea': "Instagram (Stories): Caixinha de perguntas: 'Me pergunte qualquer coisa sobre atuação, artes marciais ou "
          "como ser absurdamente bonito.'",
  'caption': 'Me pergunte qualquer coisa sobre atuação, artes marciais ou como ser absurdamente bonito.',
  'character_index': 4},
 {'character': 'Kitana',
  'handle': 'PrincesaKitana_Edenia',
  'format': 'Instagram (Carrossel)',
  'idea': "Instagram (Carrossel): Fotos elegantes no palácio de Edenia segurando seus leques. 'Dias de luta, dias de "
          "realeza. Renovando a diplomacia do reino. ✨🪭 #EdeniaVive'",
  'caption': 'Dias de luta, dias de realeza. Renovando a diplomacia do reino. ✨🪭 #EdeniaVive',
  'character_index': 1},
 {'character': 'Kitana',
  'handle': 'PrincesaKitana_Edenia',
  'format': 'TikTok',
  'idea': 'TikTok: Tutorial de maquiagem e cabelo impecáveis que não desmancham nem depois de 3 rounds seguidos.',
  'caption': 'Tutorial de maquiagem e cabelo impecáveis que não desmancham nem depois de 3 rounds seguidos.',
  'character_index': 2},
 {'character': 'Kitana',
  'handle': 'PrincesaKitana_Edenia',
  'format': 'X (Twitter)',
  'idea': "X (Twitter): Tweet: 'Ser princesa é 10% usar coroa e 90% tentar impedir minha mãe e minha irmã de começarem "
          "uma guerra.'",
  'caption': 'Ser princesa é 10% usar coroa e 90% tentar impedir minha mãe e minha irmã de começarem uma guerra.',
  'character_index': 3},
 {'character': 'Kitana',
  'handle': 'PrincesaKitana_Edenia',
  'format': 'Instagram (Foto)',
  'idea': "Instagram (Foto): Foto de casal fofa com o Liu Kang no pôr do sol. 'Meu campeão favorito. ❤️🐉'",
  'caption': 'Meu campeão favorito. ❤️🐉',
  'character_index': 4},
 {'character': 'Mileena',
  'handle': 'Mileena_Oficial',
  'format': 'Instagram (Foto)',
  'idea': "Instagram (Foto): Foto usando filtro de cachorrinho para esconder a boca. 'Me sentindo fofa hoje, talvez "
          "devore alguém mais tarde, não sei 💖🦷✨ #IrmãFavorita'",
  'caption': 'Me sentindo fofa hoje, talvez devore alguém mais tarde, não sei 💖🦷✨ #IrmãFavorita',
  'character_index': 1},
 {'character': 'Mileena',
  'handle': 'Mileena_Oficial',
  'format': 'TikTok',
  'idea': "TikTok: Review de batons de longa duração: 'Testando se aguenta depois de dar uma mordida num tarkatâneo. "
          "Nota 4/10, borrou tudo.'",
  'caption': 'Testando se aguenta depois de dar uma mordida num tarkatâneo. Nota 4/10, borrou tudo.',
  'character_index': 2},
 {'character': 'Mileena',
  'handle': 'Mileena_Oficial',
  'format': 'X (Twitter)',
  'idea': "X (Twitter): Tweet em caixa alta: 'POR QUE TODO MUNDO SÓ FALA DA KITANA?! EU TAMBÉM SOU PRINCESA!'",
  'caption': 'POR QUE TODO MUNDO SÓ FALA DA KITANA?! EU TAMBÉM SOU PRINCESA!',
  'character_index': 3},
 {'character': 'Mileena',
  'handle': 'Mileena_Oficial',
  'format': 'Instagram (Stories)',
  'idea': "Instagram (Stories): Foto do prato de comida no restaurante: 'Pediram mal passada, eu pedi viva ainda.'",
  'caption': 'Pediram mal passada, eu pedi viva ainda.',
  'character_index': 4},
 {'character': 'Raiden',
  'handle': 'DeusDoTrovao',
  'format': 'X (Twitter)',
  'idea': "X (Twitter): Tweet: 'Devo consultar os Deuses Ancestrais antes de decidir o que pedir no almoço hoje.' (5 "
          "min depois): 'Eles não responderam. Vou pedir pizza.'",
  'caption': 'Devo consultar os Deuses Ancestrais antes de decidir o que pedir no almoço hoje. Eles não responderam. '
             'Vou pedir pizza.',
  'character_index': 1},
 {'character': 'Raiden',
  'handle': 'DeusDoTrovao',
  'format': 'Instagram (Foto)',
  'idea': "Instagram (Foto): Foto com o chapéu cônico iluminado por raios. 'Carregando a bateria do celular no modo "
          "turbo. ⚡📱 #EnergiaLimpa'",
  'caption': 'Carregando a bateria do celular no modo turbo. ⚡📱 #EnergiaLimpa',
  'character_index': 2},
 {'character': 'Raiden',
  'handle': 'DeusDoTrovao',
  'format': 'TikTok',
  'idea': "TikTok: Vídeo tentando entender como funciona um aplicativo de banco. 'Por que os Deuses Ancestrais "
          "inventaram o Pix?'",
  'caption': 'Por que os Deuses Ancestrais inventaram o Pix?',
  'character_index': 3},
 {'character': 'Raiden',
  'handle': 'DeusDoTrovao',
  'format': 'LinkedIn',
  'idea': "LinkedIn: Post sério: '5 lições sobre liderança e gestão de crises que aprendi defendendo o Plano Terreno "
          "nos últimos milênios.'",
  'caption': '5 lições sobre liderança e gestão de crises que aprendi defendendo o Plano Terreno nos últimos milênios.',
  'character_index': 4},
 {'character': 'Liu Kang',
  'handle': 'LiuKang_Campeao',
  'format': 'Instagram (Foto)',
  'idea': "Instagram (Foto): Foto meditando no topo de uma montanha ao nascer do sol. 'O equilíbrio interior é a maior "
          "arma contra as trevas. 🐉🔥 #Shaolin #Foco'",
  'caption': 'O equilíbrio interior é a maior arma contra as trevas. 🐉🔥 #Shaolin #Foco',
  'character_index': 1},
 {'character': 'Liu Kang',
  'handle': 'LiuKang_Campeao',
  'format': 'TikTok',
  'idea': 'TikTok: Vídeo fazendo bicicleta no ar (Bicycle Kick) na academia e deixando os outros alunos assustados.',
  'caption': 'Vídeo fazendo bicicleta no ar (Bicycle Kick) na academia e deixando os outros alunos assustados.',
  'character_index': 2},
 {'character': 'Liu Kang',
  'handle': 'LiuKang_Campeao',
  'format': 'X (Twitter)',
  'idea': "X (Twitter): Tweet: 'Agradeço o apoio de todos no torneio, mas por favor parem de pedir para eu acender a "
          "churrasqueira com as mãos.'",
  'caption': 'Agradeço o apoio de todos no torneio, mas por favor parem de pedir para eu acender a churrasqueira com '
             'as mãos.',
  'character_index': 3},
 {'character': 'Liu Kang',
  'handle': 'LiuKang_Campeao',
  'format': 'Instagram (Reels)',
  'idea': 'Instagram (Reels): Treino de cardio intenso com trilha sonora motivacional e frases de sabedoria chinesa.',
  'caption': 'Treino de cardio intenso com trilha sonora motivacional e frases de sabedoria chinesa.',
  'character_index': 4},
 {'character': 'Kung Lao',
  'handle': 'KungLao_O_Melhor',
  'format': 'Instagram (Foto)',
  'idea': "Instagram (Foto): Selfie fazendo pose enquanto gira o chapéu no dedo. 'O verdadeiro campeão usa chapéu. "
          "Chora menos, @LiuKang_Campeao. 😎🎩 #LâminaAfiada'",
  'caption': 'O verdadeiro campeão usa chapéu. Chora menos, @LiuKang_Campeao. 😎🎩 #LâminaAfiada',
  'character_index': 1},
 {'character': 'Kung Lao',
  'handle': 'KungLao_O_Melhor',
  'format': 'TikTok',
  'idea': "TikTok: Trend 'Arrume-se comigo' onde ele passa 20 minutos escolhendo exatamente o mesmo modelo de chapéu.",
  'caption': 'Arrume-se comigo',
  'character_index': 2},
 {'character': 'Kung Lao',
  'handle': 'KungLao_O_Melhor',
  'format': 'X (Twitter)',
  'idea': "X (Twitter): Tweet: 'Eu derrotei o Shang Tsung e o Quan Chi juntos, só pra constar. Ninguém lembra disso "
          "porque não tenho poderes de fogo.'",
  'caption': 'Eu derrotei o Shang Tsung e o Quan Chi juntos, só pra constar. Ninguém lembra disso porque não tenho '
             'poderes de fogo.',
  'character_index': 3},
 {'character': 'Kung Lao',
  'handle': 'KungLao_O_Melhor',
  'format': 'Instagram (Stories)',
  'idea': "Instagram (Stories): Foto cortando uma melancia no meio com o chapéu: 'Utensílio doméstico multifuncional.'",
  'caption': 'Utensílio doméstico multifuncional.',
  'character_index': 4},
 {'character': 'Sonya Blade',
  'handle': 'Gen_SonyaBlade',
  'format': 'Instagram (Foto)',
  'idea': "Instagram (Foto): Foto séria no quartel-general com uma caneca de café preto. 'São 6h da manhã, já prendi "
          "dois membros do Dragão Negro e o Johnny ainda não pagou a pensão. ☕🪖'",
  'caption': 'São 6h da manhã, já prendi dois membros do Dragão Negro e o Johnny ainda não pagou a pensão. ☕🪖',
  'character_index': 1},
 {'character': 'Sonya Blade',
  'handle': 'Gen_SonyaBlade',
  'format': 'X (Twitter)',
  'idea': "X (Twitter): Tweet: 'Se eu tiver que preencher mais um relatório burocrático antes de invadir a Exoterra, "
          "eu vou surtar.'",
  'caption': 'Se eu tiver que preencher mais um relatório burocrático antes de invadir a Exoterra, eu vou surtar.',
  'character_index': 2},
 {'character': 'Sonya Blade',
  'handle': 'Gen_SonyaBlade',
  'format': 'LinkedIn',
  'idea': "LinkedIn: Artigo: 'Gestão de equipes de alta performance sob pressão extrema: o dia a dia nas Forças "
          "Especiais.'",
  'caption': 'Gestão de equipes de alta performance sob pressão extrema: o dia a dia nas Forças Especiais.',
  'character_index': 3},
 {'character': 'Sonya Blade',
  'handle': 'Gen_SonyaBlade',
  'format': 'Instagram (Stories)',
  'idea': 'Instagram (Stories): Print de conversa ignorando 15 mensagens seguidas do Johnny Cage.',
  'caption': 'Print de conversa ignorando 15 mensagens seguidas do Johnny Cage.',
  'character_index': 4},
 {'character': 'Jax Briggs',
  'handle': 'MajorJax',
  'format': 'TikTok',
  'idea': "TikTok: Vídeo levantando 300kg no supino com uma mão só. 'Galera perguntando o segredo da hipertrofia... É "
          "só dedicação (e titânio). 💪🦾'",
  'caption': 'Galera perguntando o segredo da hipertrofia... É só dedicação (e titânio). 💪🦾',
  'character_index': 1},
 {'character': 'Jax Briggs',
  'handle': 'MajorJax',
  'format': 'Instagram (Foto)',
  'idea': "Instagram (Foto): Foto fazendo churrasco no quintal com a família. 'Domingo de folga longe dos portais "
          "dimensionais. 🍔☀️ #Paizão'",
  'caption': 'Domingo de folga longe dos portais dimensionais. 🍔☀️ #Paizão',
  'character_index': 2},
 {'character': 'Jax Briggs',
  'handle': 'MajorJax',
  'format': 'X (Twitter)',
  'idea': "X (Twitter): Tweet: 'Alguém sabe onde vende óleo lubrificante WD-40 em galão de 20 litros? Meu cotovelo "
          "esquerdo está rangendo.'",
  'caption': 'Alguém sabe onde vende óleo lubrificante WD-40 em galão de 20 litros? Meu cotovelo esquerdo está '
             'rangendo.',
  'character_index': 3},
 {'character': 'Jax Briggs',
  'handle': 'MajorJax',
  'format': 'Instagram (Reels)',
  'idea': 'Instagram (Reels): Tutorial de como passar no detector de metais do aeroporto sem demorar 3 horas.',
  'caption': 'Tutorial de como passar no detector de metais do aeroporto sem demorar 3 horas.',
  'character_index': 4},
 {'character': 'Shao Kahn',
  'handle': 'ImperadorShaoKahn',
  'format': 'X (Twitter)',
  'idea': "X (Twitter): Tweet em caps lock: 'VOCÊS SÃO FRACOS. VOCÊS SÃO PATÉTICOS. E O WI-FI DE OUTWORLD CAIU DE "
          "NOVO. QUEM É O RESPONSÁVEL?!'",
  'caption': 'VOCÊS SÃO FRACOS. VOCÊS SÃO PATÉTICOS. E O WI-FI DE OUTWORLD CAIU DE NOVO. QUEM É O RESPONSÁVEL?!',
  'character_index': 1},
 {'character': 'Shao Kahn',
  'handle': 'ImperadorShaoKahn',
  'format': 'Instagram (Foto)',
  'idea': "Instagram (Foto): Selfie segurando seu martelo gigante na academia. 'Dia de destruir crânios e bater "
          "recorde pessoal. 🔨💀 #Imperador'",
  'caption': 'Dia de destruir crânios e bater recorde pessoal. 🔨💀 #Imperador',
  'character_index': 2},
 {'character': 'Shao Kahn',
  'handle': 'ImperadorShaoKahn',
  'format': 'TikTok',
  'idea': "TikTok: Reagindo a vídeos de governantes do Plano Terreno: 'Vocês chamam isso de conquista? Amadores.'",
  'caption': 'Vocês chamam isso de conquista? Amadores.',
  'character_index': 3},
 {'character': 'Shao Kahn',
  'handle': 'ImperadorShaoKahn',
  'format': 'Instagram (Stories)',
  'idea': "Instagram (Stories): Enquete: 'Qual reino devo anexar na próxima terça-feira? [ ] Plano Terreno [ ] Edenia "
          "de novo'",
  'caption': 'Qual reino devo anexar na próxima terça-feira? [ ] Plano Terreno [ ] Edenia de novo',
  'character_index': 4},
 {'character': 'Shang Tsung',
  'handle': 'FeiticeiroShang',
  'format': 'LinkedIn',
  'idea': "LinkedIn: Post estilo coach: 'Quer ter o conhecimento e a energia de mil pessoas diferentes? Descubra como "
          "absorver o potencial dos seus concorrentes! 🧙\u200d♂️💚 #SuaAlmaÉMinha'",
  'caption': 'Quer ter o conhecimento e a energia de mil pessoas diferentes? Descubra como absorver o potencial dos '
             'seus concorrentes! 🧙\u200d♂️💚 #SuaAlmaÉMinha',
  'character_index': 1},
 {'character': 'Shang Tsung',
  'handle': 'FeiticeiroShang',
  'format': 'TikTok',
  'idea': 'TikTok: Trend de transformação: trocando de roupa e de rosto a cada batida da música.',
  'caption': 'Trend de transformação: trocando de roupa e de rosto a cada batida da música.',
  'character_index': 2},
 {'character': 'Shang Tsung',
  'handle': 'FeiticeiroShang',
  'format': 'Instagram (Foto)',
  'idea': "Instagram (Foto): Foto na sua ilha particular tomando um drink. 'Trabalhe enquanto eles lutam no torneio. "
          "🏝️🍸 #IlhaDoShang'",
  'caption': 'Trabalhe enquanto eles lutam no torneio. 🏝️🍸 #IlhaDoShang',
  'character_index': 3},
 {'character': 'Shang Tsung',
  'handle': 'FeiticeiroShang',
  'format': 'X (Twitter)',
  'idea': "X (Twitter): Tweet: 'Gente, parem de me marcar em memes de velhice. Eu rejuveneço quando eu quiser!'",
  'caption': 'Gente, parem de me marcar em memes de velhice. Eu rejuveneço quando eu quiser!',
  'character_index': 4},
 {'character': 'Baraka',
  'handle': 'Baraka_Tarkata',
  'format': 'TikTok',
  'idea': "TikTok: Vídeo de culinária cortando legumes na velocidade da luz com as lâminas dos braços. 'MasterChef "
          "Exoterra. 🥩🔪 #VidaTarkatanea'",
  'caption': 'MasterChef Exoterra. 🥩🔪 #VidaTarkatanea',
  'character_index': 1},
 {'character': 'Baraka',
  'handle': 'Baraka_Tarkata',
  'format': 'Instagram (Foto)',
  'idea': "Instagram (Foto): Foto sorrindo bem aberto no dentista. 'Limpeza semestral em dia! O doutor quase desmaiou, "
          "mas deu tudo certo. 😁🦷'",
  'caption': 'Limpeza semestral em dia! O doutor quase desmaiou, mas deu tudo certo. 😁🦷',
  'character_index': 2},
 {'character': 'Baraka',
  'handle': 'Baraka_Tarkata',
  'format': 'X (Twitter)',
  'idea': "X (Twitter): Tweet: 'Comprei uma camisa de manga longa hoje. Rasgou em 4 segundos. Preconceito contra "
          "tarkatâneos!'",
  'caption': 'Comprei uma camisa de manga longa hoje. Rasgou em 4 segundos. Preconceito contra tarkatâneos!',
  'character_index': 3},
 {'character': 'Baraka',
  'handle': 'Baraka_Tarkata',
  'format': 'Instagram (Stories)',
  'idea': "Instagram (Stories): Review de restaurantes de rodízio de carne: 'Me expulsaram depois do 45º espeto. "
          "Péssimo atendimento.'",
  'caption': 'Me expulsaram depois do 45º espeto. Péssimo atendimento.',
  'character_index': 4},
 {'character': 'Kano',
  'handle': 'Kano_BlackDragon',
  'format': 'Instagram (Stories)',
  'idea': "Instagram (Stories): Propaganda duvidosa: 'Quer ganhar dinheiro fácil vendendo armamento ilegal entre "
          "reinos? Arrasta pra cima e entra no meu curso VIP! 👁️💰'",
  'caption': 'Quer ganhar dinheiro fácil vendendo armamento ilegal entre reinos? Arrasta pra cima e entra no meu curso '
             'VIP! 👁️💰',
  'character_index': 1},
 {'character': 'Kano',
  'handle': 'Kano_BlackDragon',
  'format': 'TikTok',
  'idea': 'TikTok: Vídeo bebendo cerveja e arrotando enquanto dá dicas de sobrevivência no deserto australiano.',
  'caption': 'Vídeo bebendo cerveja e arrotando enquanto dá dicas de sobrevivência no deserto australiano.',
  'character_index': 2},
 {'character': 'Kano',
  'handle': 'Kano_BlackDragon',
  'format': 'X (Twitter)',
  'idea': "X (Twitter): Tweet: 'A Sonya vive dizendo que me odeia, mas não tira o meu nome da boca. Isso é amor "
          "incubado, certeza.'",
  'caption': 'A Sonya vive dizendo que me odeia, mas não tira o meu nome da boca. Isso é amor incubado, certeza.',
  'character_index': 3},
 {'character': 'Kano',
  'handle': 'Kano_BlackDragon',
  'format': 'Instagram (Foto)',
  'idea': "Instagram (Foto): Selfie no espelho apontando o laser vermelho do olho para estourar pipoca. 'Tecnologia de "
          "ponta.'",
  'caption': 'Tecnologia de ponta.',
  'character_index': 4},
 {'character': 'Reptile',
  'handle': 'Syzoth_Zaterra',
  'format': 'Instagram (Foto)',
  'idea': "Instagram (Foto): Foto de uma parede completamente vazia. 'Eu e os de verdade curtindo o fim de semana! 🦎🌿 "
          "#Invisível #Camuflagem'",
  'caption': 'Eu e os de verdade curtindo o fim de semana! 🦎🌿 #Invisível #Camuflagem',
  'character_index': 1},
 {'character': 'Reptile',
  'handle': 'Syzoth_Zaterra',
  'format': 'TikTok',
  'idea': 'TikTok: Vídeo comendo moscas no ar com a língua em câmera lenta.',
  'caption': 'Vídeo comendo moscas no ar com a língua em câmera lenta.',
  'character_index': 2},
 {'character': 'Reptile',
  'handle': 'Syzoth_Zaterra',
  'format': 'X (Twitter)',
  'idea': "X (Twitter): Tweet: 'Ninguém nunca me convida para as festas da Exoterra... Ah, espera, eu estava lá o "
          "tempo todo, vocês só não me viram.'",
  'caption': 'Ninguém nunca me convida para as festas da Exoterra... Ah, espera, eu estava lá o tempo todo, vocês só '
             'não me viram.',
  'character_index': 3},
 {'character': 'Reptile',
  'handle': 'Syzoth_Zaterra',
  'format': 'Instagram (Stories)',
  'idea': "Instagram (Stories): Foto tomando sol numa pedra quente: 'Recarregando as energias de sangue frio. ☀️'",
  'caption': 'Recarregando as energias de sangue frio. ☀️',
  'character_index': 4},
 {'character': 'Noob Saibot',
  'handle': 'BiHan_Sombras',
  'format': 'Instagram (Foto)',
  'idea': "Instagram (Foto): Foto totalmente preta. 'Ninguém entende a escuridão que habita minha alma... Exceto eu "
          "mesmo. Literalmente. 🖤👤 #GóticoSuave'",
  'caption': 'Ninguém entende a escuridão que habita minha alma... Exceto eu mesmo. Literalmente. 🖤👤 #GóticoSuave',
  'character_index': 1},
 {'character': 'Noob Saibot',
  'handle': 'BiHan_Sombras',
  'format': 'TikTok',
  'idea': "TikTok: Trend 'Eu e meu melhor amigo' fazendo dancinha sincronizada com o próprio clone de sombra.",
  'caption': 'Eu e meu melhor amigo',
  'character_index': 2},
 {'character': 'Noob Saibot',
  'handle': 'BiHan_Sombras',
  'format': 'X (Twitter)',
  'idea': "X (Twitter): Tweet: 'Meu irmão fica postando foto de gelo e motivação. Que vergonha alheia.'",
  'caption': 'Meu irmão fica postando foto de gelo e motivação. Que vergonha alheia.',
  'character_index': 3},
 {'character': 'Noob Saibot',
  'handle': 'BiHan_Sombras',
  'format': 'Instagram (Stories)',
  'idea': 'Instagram (Stories): Playlist do Spotify só com rock gótico e metal depressivo dos anos 2000.',
  'caption': 'Playlist do Spotify só com rock gótico e metal depressivo dos anos 2000.',
  'character_index': 4},
 {'character': 'Jade',
  'handle': 'Jade_GuardaReal',
  'format': 'Instagram (Foto)',
  'idea': "Instagram (Foto): Foto nos bastidores arrumando a coroa da Kitana. 'Melhor amiga, guarda-costas e estilista "
          "nas horas vagas. 💚✨ #AmizadeVerdadeira'",
  'caption': 'Melhor amiga, guarda-costas e estilista nas horas vagas. 💚✨ #AmizadeVerdadeira',
  'character_index': 1},
 {'character': 'Jade',
  'handle': 'Jade_GuardaReal',
  'format': 'TikTok',
  'idea': 'TikTok: Vídeo fazendo acrobacias impressionantes no bastão (Pole Dance marcial) na sala de treino.',
  'caption': 'Vídeo fazendo acrobacias impressionantes no bastão (Pole Dance marcial) na sala de treino.',
  'character_index': 2},
 {'character': 'Jade',
  'handle': 'Jade_GuardaReal',
  'format': 'X (Twitter)',
  'idea': "X (Twitter): Tweet: 'Se algum guerreiro chegar perto da princesa com segundas intenções hoje, vai conhecer "
          "meu bastão de perto.'",
  'caption': 'Se algum guerreiro chegar perto da princesa com segundas intenções hoje, vai conhecer meu bastão de '
             'perto.',
  'character_index': 3},
 {'character': 'Jade',
  'handle': 'Jade_GuardaReal',
  'format': 'Instagram (Stories)',
  'idea': "Instagram (Stories): Foto tomando chá com o Kotal Kahn: 'Encontro tranquilo.'",
  'caption': 'Encontro tranquilo.',
  'character_index': 4},
 {'character': 'Sindel',
  'handle': 'RainhaSindel',
  'format': 'TikTok',
  'idea': 'TikTok: Vídeo cantando no karaokê e estourando todas as taças de cristal e os vidros do bar com um grito '
          "agudo. 'Sextou! 🎤🔊👑'",
  'caption': 'Sextou! 🎤🔊👑',
  'character_index': 1},
 {'character': 'Sindel',
  'handle': 'RainhaSindel',
  'format': 'Instagram (Carrossel)',
  'idea': "Instagram (Carrossel): Ensaio fotográfico mostrando o cabelo gigantesco impecável. 'Hidratação com lágrimas "
          "dos inimigos. 💇\u200d♀️✨ #Diva'",
  'caption': 'Hidratação com lágrimas dos inimigos. 💇\u200d♀️✨ #Diva',
  'character_index': 2},
 {'character': 'Sindel',
  'handle': 'RainhaSindel',
  'format': 'X (Twitter)',
  'idea': "X (Twitter): Tweet: 'Ser mãe solteira de duas filhas que vivem tentando se matar não é fácil, mas eu "
          "continuo fabulosa.'",
  'caption': 'Ser mãe solteira de duas filhas que vivem tentando se matar não é fácil, mas eu continuo fabulosa.',
  'character_index': 3},
 {'character': 'Sindel',
  'handle': 'RainhaSindel',
  'format': 'Instagram (Stories)',
  'idea': "Instagram (Stories): Publi de secador de cabelo super potente: 'O único que dá conta do volume.'",
  'caption': 'O único que dá conta do volume.',
  'character_index': 4},
 {'character': 'Goro',
  'handle': 'PrincipeGoro_Shokan',
  'format': 'Instagram (Foto)',
  'idea': "Instagram (Foto): Foto segurando um café, o celular, um livro e um halter ao mesmo tempo. 'A vida é mais "
          "fácil quando você é multitarefa. 👑💪💪'",
  'caption': 'A vida é mais fácil quando você é multitarefa. 👑💪💪',
  'character_index': 1},
 {'character': 'Goro',
  'handle': 'PrincipeGoro_Shokan',
  'format': 'TikTok',
  'idea': 'TikTok: Tocando bateria no nível impossível usando os quatro braços.',
  'caption': 'Tocando bateria no nível impossível usando os quatro braços.',
  'character_index': 2},
 {'character': 'Goro',
  'handle': 'PrincipeGoro_Shokan',
  'format': 'X (Twitter)',
  'idea': "X (Twitter): Tweet: 'Alguém conhece um alfaiate bom? Mandar fazer camisa sob medida com quatro mangas está "
          "acabando com o tesouro Shokan.'",
  'caption': 'Alguém conhece um alfaiate bom? Mandar fazer camisa sob medida com quatro mangas está acabando com o '
             'tesouro Shokan.',
  'character_index': 3},
 {'character': 'Goro',
  'handle': 'PrincipeGoro_Shokan',
  'format': 'Instagram (Stories)',
  'idea': 'Instagram (Stories): Foto jogando videogame contra si mesmo no modo multiplayer.',
  'caption': 'Foto jogando videogame contra si mesmo no modo multiplayer.',
  'character_index': 4},
 {'character': 'Cassie Cage',
  'handle': 'CassieCage_SF',
  'format': 'Instagram (Foto)',
  'idea': 'Instagram (Foto): Selfie fazendo careta e mascando chiclete com uma explosão gigante acontecendo atrás '
          "dela. 'Dia normal no trabalho. ✌️🫧💥 #TalPaiTalFilha'",
  'caption': 'Dia normal no trabalho. ✌️🫧💥 #TalPaiTalFilha',
  'character_index': 1},
 {'character': 'Cassie Cage',
  'handle': 'CassieCage_SF',
  'format': 'TikTok',
  'idea': 'TikTok: Fazendo dublagem engraçada imitando os sermões da mãe (Sonya) e as poses do pai (Johnny).',
  'caption': 'Fazendo dublagem engraçada imitando os sermões da mãe (Sonya) e as poses do pai (Johnny).',
  'character_index': 2},
 {'character': 'Cassie Cage',
  'handle': 'CassieCage_SF',
  'format': 'X (Twitter)',
  'idea': "X (Twitter): Tweet: 'Acabei de salvar o mundo e meu pai já quer vender os direitos da história pra "
          "Netflix.'",
  'caption': 'Acabei de salvar o mundo e meu pai já quer vender os direitos da história pra Netflix.',
  'character_index': 3},
 {'character': 'Cassie Cage',
  'handle': 'CassieCage_SF',
  'format': 'Instagram (Stories)',
  'idea': 'Instagram (Stories): Foto da tela do celular rachada depois de usar para bater num demônio.',
  'caption': 'Foto da tela do celular rachada depois de usar para bater num demônio.',
  'character_index': 4},
 {'character': 'Ermac',
  'handle': 'NosSomosErmac',
  'format': 'Instagram (Stories)',
  'idea': "Instagram (Stories): Enquete: 'Nós não conseguimos decidir o que jantar hoje. Ajudem a gente (somos uns 10 "
          "mil aqui dentro): [ ] Hambúrguer [ ] Sushi'",
  'caption': 'Nós não conseguimos decidir o que jantar hoje. Ajudem a gente (somos uns 10 mil aqui dentro): [ ] '
             'Hambúrguer [ ] Sushi',
  'character_index': 1},
 {'character': 'Ermac',
  'handle': 'NosSomosErmac',
  'format': 'X (Twitter)',
  'idea': "X (Twitter): Tweet: 'Nós somos muitos, mas nenhum de nós lembra onde deixamos as chaves de casa.'",
  'caption': 'Nós somos muitos, mas nenhum de nós lembra onde deixamos as chaves de casa.',
  'character_index': 2},
 {'character': 'Ermac',
  'handle': 'NosSomosErmac',
  'format': 'TikTok',
  'idea': 'TikTok: Vídeo discutindo consigo mesmo em várias vozes diferentes sobre qual filme assistir.',
  'caption': 'Vídeo discutindo consigo mesmo em várias vozes diferentes sobre qual filme assistir.',
  'character_index': 3},
 {'character': 'Ermac',
  'handle': 'NosSomosErmac',
  'format': 'Instagram (Foto)',
  'idea': "Instagram (Foto): Selfie flutuando no meio da sala. 'Economizando na sola do sapato. 🔴✨'",
  'caption': 'Economizando na sola do sapato. 🔴✨',
  'character_index': 4},
 {'character': 'Kabal',
  'handle': 'Kabal_Velocidade',
  'format': 'TikTok',
  'idea': "TikTok: Vídeo correndo uma maratona de 42km em 3 segundos. 'Fácil demais. 💨🏃\u200d♂️ #CardioEmDia'",
  'caption': 'Fácil demais. 💨🏃\u200d♂️ #CardioEmDia',
  'character_index': 1},
 {'character': 'Kabal',
  'handle': 'Kabal_Velocidade',
  'format': 'Instagram (Foto)',
  'idea': "Instagram (Foto): Foto trabalhando como entregador express. 'Sua encomenda chega antes mesmo de você clicar "
          "em comprar.'",
  'caption': 'Sua encomenda chega antes mesmo de você clicar em comprar.',
  'character_index': 2},
 {'character': 'Kabal',
  'handle': 'Kabal_Velocidade',
  'format': 'X (Twitter)',
  'idea': "X (Twitter): Tweet: 'Fui multado por excesso de velocidade hoje. Eu estava a pé na calçada.'",
  'caption': 'Fui multado por excesso de velocidade hoje. Eu estava a pé na calçada.',
  'character_index': 3},
 {'character': 'Kabal',
  'handle': 'Kabal_Velocidade',
  'format': 'Instagram (Stories)',
  'idea': "Instagram (Stories): Review de máscaras de oxigênio: 'Estilosa e funcional.'",
  'caption': 'Estilosa e funcional.',
  'character_index': 4},
 {'character': 'Smoke',
  'handle': 'TomasVrbada_Smoke',
  'format': 'Instagram (Foto)',
  'idea': "Instagram (Foto): Foto num churrasco onde a fumaça está indo toda na direção dele. 'Onde há fumaça, há "
          "fogo... e eu também. 💨🔥'",
  'caption': 'Onde há fumaça, há fogo... e eu também. 💨🔥',
  'character_index': 1},
 {'character': 'Smoke',
  'handle': 'TomasVrbada_Smoke',
  'format': 'TikTok',
  'idea': 'TikTok: Truques de mágica desaparecendo numa nuvem de fumaça quando o Sub-Zero pede para ele lavar a louça.',
  'caption': 'Truques de mágica desaparecendo numa nuvem de fumaça quando o Sub-Zero pede para ele lavar a louça.',
  'character_index': 2},
 {'character': 'Smoke',
  'handle': 'TomasVrbada_Smoke',
  'format': 'X (Twitter)',
  'idea': "X (Twitter): Tweet: 'Não, eu não uso vape. Isso é natural, parem de perguntar.'",
  'caption': 'Não, eu não uso vape. Isso é natural, parem de perguntar.',
  'character_index': 3},
 {'character': 'Smoke',
  'handle': 'TomasVrbada_Smoke',
  'format': 'Instagram (Stories)',
  'idea': "Instagram (Stories): Foto com o Kuai Liang: 'Irmãos de clã! 🥷🩶'",
  'caption': 'Irmãos de clã! 🥷🩶',
  'character_index': 4},
 {'character': 'Kenshi',
  'handle': 'Kenshi_Takahashi',
  'format': 'X (Twitter)',
  'idea': "X (Twitter): Tweet: 'As pessoas ficam me mandando memes em imagem sem descrição. Muito engraçado, pessoal. "
          "🕶️⚔️'",
  'caption': 'As pessoas ficam me mandando memes em imagem sem descrição. Muito engraçado, pessoal. 🕶️⚔️',
  'character_index': 1},
 {'character': 'Kenshi',
  'handle': 'Kenshi_Takahashi',
  'format': 'TikTok',
  'idea': 'TikTok: Vídeo cortando frutas no ar de olhos vendados com a espada Sento enquanto os espíritos dão dicas.',
  'caption': 'Vídeo cortando frutas no ar de olhos vendados com a espada Sento enquanto os espíritos dão dicas.',
  'character_index': 2},
 {'character': 'Kenshi',
  'handle': 'Kenshi_Takahashi',
  'format': 'Instagram (Foto)',
  'idea': "Instagram (Foto): Foto elegante de terno e venda vermelha. 'O verdadeiro guerreiro enxerga além das "
          "aparências.'",
  'caption': 'O verdadeiro guerreiro enxerga além das aparências.',
  'character_index': 3},
 {'character': 'Kenshi',
  'handle': 'Kenshi_Takahashi',
  'format': 'Instagram (Stories)',
  'idea': "Instagram (Stories): Caixinha de perguntas: 'Sim, eu sei que você está fazendo careta na minha frente, a "
          "Sento me contou.'",
  'caption': 'Sim, eu sei que você está fazendo careta na minha frente, a Sento me contou.',
  'character_index': 4},
 {'character': 'Erron Black',
  'handle': 'ErronBlack_Pistoleiro',
  'format': 'Instagram (Foto)',
  'idea': "Instagram (Foto): Foto em preto e branco no deserto com o chapéu de cowboy e os revólveres. 'A justiça tem "
          "calibre .45. 🤠🔫 #VelhoOeste'",
  'caption': 'A justiça tem calibre .45. 🤠🔫 #VelhoOeste',
  'character_index': 1},
 {'character': 'Erron Black',
  'handle': 'ErronBlack_Pistoleiro',
  'format': 'TikTok',
  'idea': 'TikTok: Vídeo girando as armas nos dedos em câmera lenta ao som de música country.',
  'caption': 'Vídeo girando as armas nos dedos em câmera lenta ao som de música country.',
  'character_index': 2},
 {'character': 'Erron Black',
  'handle': 'ErronBlack_Pistoleiro',
  'format': 'X (Twitter)',
  'idea': "X (Twitter): Tweet: 'Aceito trabalhos de mercenário. Pagamento adiantado em ouro ou moedas da Exoterra. Não "
          "aceito cheque.'",
  'caption': 'Aceito trabalhos de mercenário. Pagamento adiantado em ouro ou moedas da Exoterra. Não aceito cheque.',
  'character_index': 3},
 {'character': 'Erron Black',
  'handle': 'ErronBlack_Pistoleiro',
  'format': 'Instagram (Stories)',
  'idea': "Instagram (Stories): Foto polindo as balas com nomes gravados: 'Essa aqui já tem dono.'",
  'caption': 'Essa aqui já tem dono.',
  'character_index': 4}]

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

CROSS_POST_CAPTIONS = {
    9: "Feliz aniversário, irmã. Encontrei uma foto sua de outra era e precisei postar. Linhas do tempo mudam, mas a família continua sendo família. 💙💜",
    35: "Meu filho Takeda cresceu, mas ainda reconheço o garoto que treinava ao meu lado. Feliz aniversário, pai — e não tente cortar o bolo com a Sento. 🗡️💛",
    80: "Feliz aniversário, irmã. Duas filhas de Sindel, duas histórias e uma foto que atravessou as eras. 🪭💜",
}
RELATION_POST_ASSETS = {
    ("Mileena", 1): "mk-foto-030-kitana-mk-11.jpg",
    ("Kenshi", 1): "mk-foto-113-takeda-takahashi.jpg",
}
RELATION_POST_CAPTIONS = {
    ("Mileena", 1): CROSS_POST_CAPTIONS[9],
    ("Kenshi", 1): CROSS_POST_CAPTIONS[35],
}
for _item in CHECKLIST_POSTS:
    if _item["num"] in CROSS_POST_CAPTIONS:
        _item["caption"] = CROSS_POST_CAPTIONS[_item["num"]]

# Assets reais presentes em static/characters; variantes usam a arte correta disponível.
ALIASES = [
    (("kameos",), "mk-foto-026-kameos-mk1.jpg"),
    (("cyber sub-zero",), "mk-foto-070-mortal-kombat-cyber-mk-foto-112-sub-zero.jpg"),
    (("revenant kitana",), "mk-foto-032-kitana-revenant.jpg"),
    (("revenant liu kang",), "revenant-liu-kang-mk-foto-033-kitana.jpg"),
    (("liu kang revenant",), "mk-foto-046-liu-kang-revenant.jpg"),
    (("kitana revenant",), "mk-foto-032-kitana-revenant.jpg"),
    (("zumbi liu kang",), "mk-foto-047-liu-kang-zumbi.jpg"),
    (("dark raiden",), "mk-foto-006-d-a-r-k-r-a-i-d-e-n.jpg"),
    (("deus do fogo liu kang",), "mk-foto-045-liu-kang-2.jpg"),
    (("imperatriz mileena",), "mk-foto-019-imperatriz-mk-foto-051-mileena.jpg"),
    (("kitana nova era", "princesa kitana mk1"), "mk-foto-031-kitana-mk1.jpg"),
    (("rainha sindel nova era",), "mk-foto-107-sindel.jpg"),
    (("kung lao",), "mk-foto-043-kung-lao.jpg"),
    (("liu kang",), "mk-foto-048-liu-kang.jpg"),
    (("shang tsung",), "mk-foto-103-shang-tsung.jpg"),
    (("shao kahn", "general shao"), "mk-foto-105-shao-kahn.jpg"),
    (("kuai liang sub-zero", "sub-zero / kuai liang"), "mk-foto-038-kuai-liang-sub-zero-mk11.jpg"),
    (("bi-han sub-zero", "sub-zero / bi-han"), "mk-foto-111-sub-zero-bi-han.jpg"),
    (("sub-zero",), "mk-foto-038-kuai-liang-sub-zero-mk11.jpg"),
    (("kuai liang scorpion", "scorpion / kuai liang"), "mk-foto-056-mk1-mk-foto-099-scorpion.jpg"),
    (("scorpion",), "mk-foto-099-scorpion.jpg"),
    (("janet cage",), "mk-foto-022-janet-cage-mk-foto-061-mortal-kombat-1.jpg"),
    (("ninja mime",), "mk-foto-024-johnny-cage-ninja-mime-mk11.jpg"),
    (("johnny cage",), "mk-foto-025-johnny-cage.jpg"),
    (("sonya",), "mk-foto-109-sonya-blade.jpg"),
    (("raiden",), "mk-foto-094-raiden.jpg"),
    (("kitana / mk11",), "mk-foto-030-kitana-mk-11.jpg"),
    (("kitana / mk1",), "mk-foto-031-kitana-mk1.jpg"),
    (("kitana",), "mk-foto-031-kitana-mk1.jpg"),
    (("mileena",), "mk-foto-051-mileena.jpg"),
    (("jade",), "mk-foto-021-jade.jpg"),
    (("kenshi",), "mk-foto-029-kenshi.jpg"),
    (("kano",), "mk-foto-027-kano.jpg"),
    # Syzoth/Reptile deve usar a forma humana de MK1; não usar a arte de lagarto
    # nem os assets de Chameleon/Khameleon para o perfil ou para os posts.
    (("reptile", "syzoth"), "reptile-mk-foto-061-mortal-kombat-1.jpg"),
    (("baraka",), "mk-foto-054-mk1-baraka.jpg"),
    (("goro",), "mk-foto-015-goro.jpg"),
    (("motaro",), "mk-foto-072-motaro.jpg"),
    (("sindel",), "mk-foto-106-sindel-mk11.jpg"),
    (("cyrax",), "mk-foto-005-cyrax.jpg"),
    (("sektor",), "mk-foto-100-sektor-mk1.jpg"),
    (("stryker",), "mk-foto-110-stryker.jpg"),
    (("quan chi",), "mk-foto-093-quan-chi-mk1.jpg"),
    (("frost",), "mk-foto-014-frost.jpg"),
    (("nitara",), "mk-foto-073-nitara-mk1.jpg"),
    (("havik",), "mk-foto-016-havik-icon-27.jpg"),
    (("hotaru",), "mk-foto-017-hotaru.jpg"),
    (("ashrah",), "mk-foto-053-mk1-ashrah.jpg"),
    (("shujinko",), "mk-foto-071-mortal-kombat-shujinko.jpg"),
    (("li mei",), "mk-foto-044-li-mei-the-first-constable-mk1.jpg"),
    (("tanya",), "mk-foto-114-tanya-mk1.jpg"),
    (("reiko",), "mk-foto-095-reiko-mortal-kombat-1-twitter-creditos-rainyjady.jpg"),
    (("drahmin",), "mk-foto-011-drahmin-mortal-kombat.jpg"),
    (("hsu hao",), "mk-foto-018-hsu-hao-mortal-kombat.jpg"),
    (("blaze",), "mk-foto-001-blaze-vs-mode.jpg"),
    (("jacqui",), "mk-foto-020-jacqui-briggs-mortal-kombat.jpg"),
    (("takeda",), "mk-foto-113-takeda-takahashi.jpg"),
    (("kung jin",), "mk-foto-040-kung-jin.jpg"),
    (("kotal",), "mk-foto-036-kotal-kahn.jpg"),
    (("d'vorah", "dvorah"), "mk-foto-012-dvorah.jpg"),
    (("erron black",), "mk-foto-068-mortal-kombat-11-erron-black.jpg"),
    (("skarlet",), "mk-foto-108-skarlet.jpg"),
    (("geras",), "mk-foto-055-mk1-geras.jpg"),
    (("cetrion",), "mk-foto-003-cetrion.jpg"),
    (("kollector",), "mk-foto-035-kollector-mortal-kombat-11-twitter-creditos-rainyjady.jpg"),
    (("kronika",), "mk-foto-037-kronika-by-shyngyskhan.jpg"),
    (("floyd",), "mk-foto-013-floyd-mk1.jpg"),
    (("cole young",), "mk-foto-004-cole-young.jpg"),
]
FALLBACKS = [
    "mk-foto-077-personagem-extra-077.jpg", "mk-foto-075-personagem-extra-075.jpg", "mk-foto-076-personagem-extra-076.jpg",
    "mk-foto-079-personagem-extra-079.jpg", "mk-foto-080-personagem-extra-080.jpg", "mk-foto-081-personagem-extra-081.jpg",
    "mk-foto-082-personagem-extra-082.jpg", "mk-foto-083-personagem-extra-083.jpg", "mk-foto-084-personagem-extra-084.jpg",
    "mk-foto-085-personagem-extra-085.jpg", "mk-foto-086-personagem-extra-086.jpg", "mk-foto-087-personagem-extra-087.jpg",
    "mk-foto-088-personagem-extra-088.jpg", "mk-foto-089-personagem-extra-089.jpg", "mk-foto-090-personagem-extra-090.jpg",
    "mk-foto-091-personagem-extra-091.jpg", "mk-foto-092-personagem-extra-092.jpg", "mk-foto-010-download.jpg",
]

def asset_for_name(name: str) -> str:
    value = name.casefold()
    for tokens, asset in ALIASES:
        if any(token in value for token in tokens):
            return asset
    digest = int(hashlib.sha1(value.encode()).hexdigest()[:8], 16)
    return FALLBACKS[digest % len(FALLBACKS)]


POST_ASSETS = {
    6: "mk-foto-031-kitana-mk1.jpg",
    8: "mileena-mk-foto-031-kitana-mk1.jpg",
    9: "mk-foto-030-kitana-mk-11.jpg",
    35: "mk-foto-113-takeda-takahashi.jpg",
    20: "mileena-mk-foto-031-kitana-mk1.jpg",
    70: "mk-foto-031-kitana-mk1.jpg",
    79: "mk-foto-019-imperatriz-mk-foto-051-mileena.jpg",
    80: "mileena-mk-foto-031-kitana-mk1.jpg",
    81: "mileena-mk-foto-031-kitana-mk1.jpg",
    94: "mk-foto-046-liu-kang-revenant.jpg",
    96: "revenant-liu-kang-mk-foto-033-kitana.jpg",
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
