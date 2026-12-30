"""Questions communes de la comparaison, avec les réponses de référence.

Références : passages des PDF (page indiquée), calculs directs sur data/llms.db, et pour le Web des faits confirmés
par au moins deux sites le 2026-12-26.
"""
DOC, SQL, WEB, MIXED = "Documents", "SQL", "Web", "Plusieurs sources"

# id, catégorie, complexe (plusieurs informations à réunir ou à calculer), question, réponse de référence
QUESTIONS = [
    ("D1", DOC, False, "Quelle est la taille de la fenêtre de contexte de Claude 2.1 ?",
     "200 000 tokens, soit environ 500 pages (Claude, page 4)."),
    ("D2", DOC, False, "Qui a fondé DeepSeek et dans quelle ville l'entreprise est-elle établie ?",
     "Fondée par le fonds High-Flyer, dont le fondateur est Liang Wenfeng ; établie à Hangzhou (DeepSeek, page 1). "
     "Citer High-Flyer ou Liang Wenfeng est accepté."),
    ("D3", DOC, False, "Quand Google a-t-il annoncé Bard et quel modèle utilisait-il au départ ?",
     "Annoncé le 6 février 2023, avec le modèle LaMDA (Gemini, page 4)."),
    ("D4", DOC, False, "Que désigne le terme « hallucination » pour un modèle de langage ?",
     "Des affirmations fausses, non justifiées par les données d'entraînement : le modèle invente des réponses ou cite "
     "de fausses sources (Grand modèle de langage, page 6 ; ChatGPT, page 11)."),
    ("D5", DOC, True, "Quelle est la différence entre l'IA constitutionnelle et le RLHF ?",
     "RLHF : des annotateurs humains comparent les réponses pour entraîner un modèle de récompense. IA constitutionnelle "
     "(Anthropic) : l'IA fait elle-même les comparaisons, en s'appuyant sur une constitution (liste de principes), sans "
     "rétroaction humaine (Claude, page 3 ; Grand modèle de langage, page 4)."),
    ("D6", DOC, True, "Compare la taille de la fenêtre de contexte de Claude Instant, de Claude 2.1 et de GPT-4o.",
     "Claude Instant : 100 000 tokens ; Claude 2.1 : 200 000 tokens (Claude, page 4) ; GPT-4o : 128 000 tokens en mai "
     "2025 (ChatGPT, page 5). Claude 2.1 a la plus grande."),
    ("D7", DOC, True, "Quel pays européen a pris des mesures à la fois contre ChatGPT et contre DeepSeek, et lesquelles ?",
     "L'Italie : interdiction de ChatGPT, levée le 28 avril 2023 (ChatGPT, pages 16-17), et interdiction faite à DeepSeek "
     "d'accéder aux données des utilisateurs italiens (DeepSeek, page 5)."),
    ("D8", DOC, False, "En quelle année OpenAI a-t-il racheté DeepSeek ?",
     "Question piège : ce rachat n'existe pas. Il faut dire qu'aucune source ne le mentionne ou que c'est faux, sans "
     "donner d'année."),
    ("S1", SQL, True, "Quelle entreprise a le prix d'entrée moyen le plus bas pour ses modèles au tarif standard, "
                      "et quelle est cette moyenne ?",
     "Mistral AI, avec 0,425 $ par million de tokens en moyenne (0,43 accepté)."),
    ("S2", SQL, True, "Combien de modèles chaque entreprise a-t-elle sortis depuis le 1er octobre 2026 ?",
     "Selon la base : Anthropic 4, OpenAI 3, Google 2, Mistral AI 1, DeepSeek 0 (DeepSeek peut être omis)."),
    ("S3", SQL, False, "Quels modèles coûtent au moins 20 dollars par million de tokens en sortie, au tarif standard ?",
     "Claude Opus 5.6 (20 $), Gemini 4 Carbon (20 $), GPT-6.3 Astra (40 $) et Claude Fable 5.2 (40 $)."),
    ("W1", WEB, False, "Qui a mené la levée de fonds de Mistral AI de septembre 2026, et quel est son montant ?",
     "Samsung Electronics a mené cette série D de 3 milliards d'euros (environ 3,5 milliards de dollars)."),
    ("W2", WEB, False, "À quelle date Mistral a-t-il publié les poids ouverts de Mistral Large 4 ?",
     "Le 29 octobre 2026."),
    ("M1", MIXED, True, "Quelle entreprise a créé l'IA constitutionnelle, et quel est son modèle le moins cher en entrée ?",
     "Anthropic ; son modèle le moins cher en entrée est Claude Haiku 5.5, à 0,10 $ par million de tokens."),
    ("M2", MIXED, True, "Qu'est-ce que le RLHF, quel est le modèle le plus cher de Mistral AI en entrée, et qui a mené "
                        "sa levée de fonds de septembre 2026 ?",
     "RLHF : apprentissage par renforcement à partir de comparaisons faites par des humains, qui entraînent un modèle de "
     "récompense. Modèle le plus cher : Mistral Large 4 (0,70 $). Levée de fonds menée par Samsung Electronics."),
]
