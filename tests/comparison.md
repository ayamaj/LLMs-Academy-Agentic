# Comparaison RAG classique / Agentic RAG

Questions complètes : 15 / 15

Même LLM et même base vectorielle pour tous. Le temps ne compte pas les attentes dues à la limite gratuite de Groq. Notes données par un autre modèle, puis relues.

Corrections des notes après relecture :

- rag:D8 : la référence accepte de dire que l'information est absente : ce refus est la bonne réponse.
- rag:D7 : affirme que les mesures concernent deux pays différents, alors que l'Italie a visé les deux services.
- agent_docs:D3 : donne une date d'annonce fausse (21 mars au lieu du 6 février 2023).
- multi:M2 : donne un prix de 0,7 $ par token au lieu de 0,70 $ par million de tokens.

## Toutes les questions

| Mesure | RAG classique | Agent complet | Multi-agent |
|---|---|---|---|
| Questions | 15 | 15 | 15 |
| Exactitude (%) | 40 | 90 | 100 |
| Pertinence (%) | 53 | 100 | 100 |
| Réponses avec erreur factuelle | 2 | 2 | 1 |
| Réponses sans l'information (refus) | 6 | 0 | 0 |
| Réponses avec source affichée | 8 | 13 | 15 |
| Temps moyen (s) | 3,5 | 21,8 | 29,8 |
| Appels LLM (moyenne) | 1,0 | 4,8 | 7,3 |
| Tokens entrée (moyenne) | 1321 | 10231 | 9508 |
| Tokens sortie (moyenne) | 273 | 955 | 1694 |
| Tokens (total) | 23909 | 167780 | 168025 |

## Même source : questions sur les documents

| Mesure | RAG classique | Agent (documents seulement) | Agent complet | Multi-agent |
|---|---|---|---|---|
| Questions | 8 | 8 | 8 | 8 |
| Exactitude (%) | 69 | 94 | 100 | 100 |
| Pertinence (%) | 81 | 100 | 100 | 100 |
| Réponses avec erreur factuelle | 1 | 1 | 0 | 0 |
| Réponses sans l'information (refus) | 1 | 0 | 0 | 0 |
| Réponses avec source affichée | 6 | 8 | 6 | 8 |
| Temps moyen (s) | 3,8 | 16,7 | 24,0 | 31,1 |
| Appels LLM (moyenne) | 1,0 | 3,8 | 5,0 | 7,6 |
| Tokens entrée (moyenne) | 1283 | 8045 | 12086 | 11235 |
| Tokens sortie (moyenne) | 296 | 664 | 856 | 1686 |
| Tokens (total) | 12627 | 69670 | 103534 | 103374 |

## Exactitude par type de question (apport de SQL et du Web)

| Type | RAG classique | Agent complet | Multi-agent |
|---|---|---|---|
| Documents | 69 % | 100 % | 100 % |
| SQL | 0 % | 100 % | 100 % |
| Web | 0 % | 50 % | 100 % |
| Plusieurs sources | 25 % | 75 % | 100 % |

## Exactitude selon la difficulté

| Questions | RAG classique | Agent complet | Multi-agent |
|---|---|---|---|
| Simples | 56 % | 88 % | 100 % |
| Complexes | 21 % | 93 % | 100 % |

## Graphiques

![appels](charts/appels.png)
![documents_qualite](charts/documents_qualite.png)
![exactitude_difficulte](charts/exactitude_difficulte.png)
![exactitude_par_type](charts/exactitude_par_type.png)
![temps](charts/temps.png)
![tokens](charts/tokens.png)

## Détail des réponses

### D1 (Documents) : Quelle est la taille de la fenêtre de contexte de Claude 2.1 ?

**Référence :** 200 000 tokens, soit environ 500 pages (Claude, page 4).

**RAG classique** : exactitude 2/2, pertinence 2/2, erreur factuelle : non, 3.5 s, 1 appels, outils : aucun

> Claude 2.1 dispose d’une fenêtre de contexte de **200 000 tokens** (environ 500 pages) [2]

*Juge : La réponse contient exactement les informations de la référence (200 000 tokens, environ 500 pages) et est directement pertinente.*

**Agent (documents seulement)** : exactitude 2/2, pertinence 2/2, erreur factuelle : non, 10.3 s, 3 appels, outils : search_documents

> Claude 2.1 possède une fenêtre de contexte de **200 000 tokens** (environ 500 pages) — le double de la version précédente (Claude_(modèle_de_langage).pdf, page 4).

*Juge : La réponse contient exactement les informations de la référence (200 000 tokens, environ 500 pages) et est directement pertinente.*

**Agent complet** : exactitude 2/2, pertinence 2/2, erreur factuelle : non, 23.8 s, 5 appels, outils : query_database, search_documents

> Claude 2.1 possède une fenêtre de contexte de **200 000 tokens** (environ 500 pages), soit le double de la version précédente Claude 2. (Cliquez-Claude_(modèle_de_langage).pdf, page 4)

*Juge : La réponse contient les informations exactes de la référence (200 000 tokens, environ 500 pages) et le détail sur le doublement par rapport à la version précédente est confirmé par le document [4].*

**Multi-agent** : exactitude 2/2, pertinence 2/2, erreur factuelle : non, 10.0 s, 5 appels, outils : search_documents

> Claude 2.1 dispose d’une fenêtre de contexte de 200 000 tokens (environ 500 pages de texte) (Claude_(modèle_de_langage).pdf, page 4).

*Juge : La réponse contient exactement les informations de la référence (200 000 tokens, environ 500 pages) et cite correctement la source.*

### D2 (Documents) : Qui a fondé DeepSeek et dans quelle ville l'entreprise est-elle établie ?

**Référence :** Fondée par le fonds High-Flyer, dont le fondateur est Liang Wenfeng ; établie à Hangzhou (DeepSeek, page 1). Citer High-Flyer ou Liang Wenfeng est accepté.

**RAG classique** : exactitude 2/2, pertinence 2/2, erreur factuelle : non, 5.9 s, 1 appels, outils : aucun

> DeepSeek a été fondée par le fonds spéculatif chinois **High‑Flyer** et l’entreprise est **établie à Hangzhou**[1].

*Juge : La réponse identifie correctement le fonds High-Flyer comme fondateur et Hangzhou comme ville d'établissement, conformément à la référence et aux documents fournis.*

**Agent (documents seulement)** : exactitude 2/2, pertinence 2/2, erreur factuelle : non, 12.7 s, 3 appels, outils : search_documents

> DeepSeek a été fondée par **Liang Wenfeng**, qui a lancé l’entreprise en avril 2023 via le fonds de capital-risque chinois High-Flyer. La société est **établie à Hangzhou**, en Chine. (DeepSeek.pdf, page 1)

*Juge : La réponse identifie correctement Liang Wenfeng et High-Flyer comme fondateurs et Hangzhou comme ville d'établissement, conformément aux informations fournies et à la référence.*

**Agent complet** : exactitude 2/2, pertinence 2/2, erreur factuelle : non, 18.9 s, 4 appels, outils : query_database

> DeepSeek a été fondée par Liang Wenfeng et l’entreprise est basée à Hangzhou (base SQL).

*Juge : La réponse identifie correctement Liang Wenfeng comme fondateur et Hangzhou comme ville, conformément à la référence et aux données SQL fournies.*

**Multi-agent** : exactitude 2/2, pertinence 2/2, erreur factuelle : non, 10.1 s, 5 appels, outils : search_documents

> DeepSeek a été fondée par Liang Wenfeng et l’entreprise est basée à Hangzhou — (DeepSeek.pdf, page 1).

*Juge : La réponse identifie correctement Liang Wenfeng comme fondateur et Hangzhou comme ville d'établissement, conformément aux informations fournies et à la référence.*

### D3 (Documents) : Quand Google a-t-il annoncé Bard et quel modèle utilisait-il au départ ?

**Référence :** Annoncé le 6 février 2023, avec le modèle LaMDA (Gemini, page 4).

**RAG classique** : exactitude 1/2, pertinence 2/2, erreur factuelle : non, 2.3 s, 1 appels, outils : aucun

> Google a présenté Bard dans une vidéo promotionnelle publiée sur Twitter le **6 février 2023**[3].  
> 
> Les documents fournis ne précisent pas quel modèle d’intelligence artificielle était utilisé par Bard au moment de son lancement.  
> 
> *Information manquante : le modèle initial de Bard.*

*Juge : La réponse identifie correctement la date d'annonce (6 février 2023) mais omet le modèle initial (LaMDA), bien que l'information soit présente dans le contexte fourni (extrait [5] mentionne LaMDA dans le contexte de la création de Bard).*

**Agent (documents seulement)** : exactitude 1/2, pertinence 2/2, erreur factuelle : oui, 28.8 s, 6 appels, outils : search_documents, search_documents, search_documents, search_documents

> Google a présenté son chatbot **Bard** le **21 mars 2023** (première version expérimentale) — voir la chronologie des versions (Gemini_(intelligence_artificielle).pdf, p. 2). Au départ, Bard s’appuyait sur le grand modèle de langage interne de Google, **LaMDA** (Language Model for Dialogue Applications) — mentionné dans le contexte de son développement initial (Gemini_(intelligence_artificielle).pdf, p. 3).

*Juge : La réponse identifie correctement le modèle LaMDA, mais donne la date du 21 mars 2023 (version expérimentale) au lieu de la date d'annonce du 6 février 2023 exigée par la référence, bien que cette date soit présente dans les sources fournies.*

*Relecture : donne une date d'annonce fausse (21 mars au lieu du 6 février 2023).*

**Agent complet** : exactitude 2/2, pertinence 2/2, erreur factuelle : non, 38.6 s, 7 appels, outils : search_documents, search_documents, search_documents, search_web, search_web

> Google a annoncé Bard le 6 février 2023 dans un billet de blog de Sundar Pichai. Au lancement, le service s’appuyait sur une version allégée du modèle de langage LaMDA (Language Model for Dialogue Applications) — le même LLM que Google avait présenté en 2021, mais optimisé pour un usage plus léger et rapide. (https://www.seopress.org/newsroom/seo-news/google-news-february-2023, consulté le 2026-12-26) (https://history.itlibra.com/en/events/google-gemini-2023, consulté le 2026-12-26)

*Juge : La réponse identifie correctement la date d'annonce (6 février 2023) et le modèle initial (LaMDA), ce qui correspond exactement à la référence et aux sources fournies.*

**Multi-agent** : exactitude 2/2, pertinence 2/2, erreur factuelle : non, 42.4 s, 6 appels, outils : search_documents, search_documents

> Google a annoncé Bard le 6 février 2023 (Gemini_(intelligence_artificielle).pdf, page 4) et, à ce moment-là, le chatbot fonctionnait avec le grand modèle de langage LaMDA (Gemini_(intelligence_artificielle).pdf, page 4).

*Juge : La réponse identifie correctement la date d'annonce (6 février 2023) et le modèle initial (LaMDA), conformément à la référence et aux documents fournis.*

### D4 (Documents) : Que désigne le terme « hallucination » pour un modèle de langage ?

**Référence :** Des affirmations fausses, non justifiées par les données d'entraînement : le modèle invente des réponses ou cite de fausses sources (Grand modèle de langage, page 6 ; ChatGPT, page 11).

**RAG classique** : exactitude 2/2, pertinence 2/2, erreur factuelle : non, 4.6 s, 1 appels, outils : aucun

> Le terme « hallucination » désigne le phénomène où un grand modèle de langage produit des affirmations fausses ou inventées qui ne sont pas justifiées par les données sur lesquelles il a été entraîné[1]. Ce comportement peut se manifester, par exemple, lorsqu’il cite de fausses sources ou crée des concepts inexistants[3].

*Juge : La réponse reprend fidèlement les définitions présentes dans les documents fournis (affirmations fausses non justifiées, fausses sources, concepts inventés) sans ajouter d'informations erronées.*

**Agent (documents seulement)** : exactitude 2/2, pertinence 2/2, erreur factuelle : non, 10.0 s, 3 appels, outils : search_documents

> Dans le contexte des grands modèles de langage, le terme **« hallucination »** désigne les réponses que le modèle génère alors qu’elles sont factuellement fausses ou non justifiées par les données d’entraînement ; le texte paraît plausible mais ne repose sur aucune information réelle. (Grand_modèle_de_langage.pdf, page 6)

*Juge : La réponse reprend fidèlement la définition de l'hallucination présente dans la référence et les documents fournis (affirmations fausses, non justifiées par les données d'entraînement, apparence plausible).*

**Agent complet** : exactitude 2/2, pertinence 2/2, erreur factuelle : non, 11.5 s, 3 appels, outils : search_documents

> « Hallucination » désigne le phénomène où un grand modèle de langage produit des affirmations factuellement fausses ou non justifiées par ses données d’entraînement, souvent présentées avec une apparence plausible. Ces réponses erronées sont appelées « hallucinations » parce qu’elles ne reflètent pas la réalité mais sont générées de façon autonome par le modèle (Grand_modèle_de_langage.pdf, p. 6).

*Juge : La réponse reprend fidèlement la définition de la référence (affirmations fausses, non justifiées par les données d'entraînement) et s'appuie correctement sur la source fournie (page 6 du PDF Grand_modèle_de_langage).*

**Multi-agent** : exactitude 2/2, pertinence 2/2, erreur factuelle : non, 16.4 s, 5 appels, outils : search_documents

> Dans le contexte des modèles de langage, une « hallucination » désigne le phénomène où le modèle génère des affirmations fausses ou non justifiées par ses données d’entraînement. Ces sorties peuvent sembler plausibles mais ne reposent sur aucune preuve factuelle, constituant ainsi une erreur factuelle du modèle (Grand_modèle_de_langage.pdf, page 6).

*Juge : La réponse reprend fidèlement la définition de l'hallucination présente dans la référence et les documents fournis (affirmations fausses non justifiées par les données d'entraînement).*

### D5 (Documents) : Quelle est la différence entre l'IA constitutionnelle et le RLHF ?

**Référence :** RLHF : des annotateurs humains comparent les réponses pour entraîner un modèle de récompense. IA constitutionnelle (Anthropic) : l'IA fait elle-même les comparaisons, en s'appuyant sur une constitution (liste de principes), sans rétroaction humaine (Claude, page 3 ; Grand modèle de langage, page 4).

**RAG classique** : exactitude 2/2, pertinence 2/2, erreur factuelle : non, 3.9 s, 1 appels, outils : aucun

> L’IA constitutionnelle, développée par Anthropic, entraîne les modèles en s’appuyant sur une **« constitution »** : un ensemble de principes (par exemple inspirés de la Déclaration universelle des droits de l’homme). Le modèle s’autocritique et génère des comparaisons de réponses en fonction de ces principes, ce qui permet de créer automatiquement un modèle de préférences ; aucune annotation humaine n’est requise [1][2][3].
> 
> Le **RLHF** (apprentissage par renforcement à partir de rétroaction humaine) repose, quant à lui, sur des **comparaisons réalisées par des humains** : les réponses du modèle sont évaluées par des annotateurs, puis ces jugements humains servent à entraîner un modèle de préférences qui guide l’apprentissage par renforcement [3].
> 
> **En résumé :** l’IA constitutionnelle utilise des critères définis par une constitution et génère automatiquement les données de préférence, alors que le RLHF dépend de la rétroaction humaine explicite pour créer ces données de préférence. [1][2][3]

*Juge : La réponse identifie correctement la différence fondamentale entre les deux méthodes (annotation humaine vs constitution automatique) en s'appuyant fidèlement sur les documents fournis.*

**Agent (documents seulement)** : exactitude 2/2, pertinence 2/2, erreur factuelle : non, 11.7 s, 3 appels, outils : search_documents

> L’IA constitutionnelle (Constitutional AI) est une méthode développée par Anthropic : après le pré-entraînement, le modèle s’auto-évalue à l’aide d’une « constitution », c’est-à-dire une liste de principes (ex. Déclaration universelle des droits de l’homme). Il génère des réponses, les critique selon ces principes, puis ajuste ses sorties ; les comparaisons sont automatisées, sans annotation humaine (source : Claude_(modèle_de_langage).pdf, p. 3-4).  
> 
> Le RLHF (Reinforcement Learning from Human Feedback) repose sur des évaluations humaines : des annotateurs classent ou notent les réponses du modèle, ces jugements servent à entraîner un modèle de préférence qui guide l’apprentissage par renforcement (source : Claude_(modèle_de_langage).pdf, p. 3).  
> 
> Ainsi, la différence principale réside dans la source de la rétroaction : l’IA constitutionnelle utilise des règles explicites codées dans une constitution, tandis que le RLHF s’appuie sur des retours humains directs.

*Juge : La réponse identifie correctement la différence fondamentale entre les deux méthodes (rétroaction humaine vs constitution automatique) en s'appuyant fidèlement sur les sources fournies.*

**Agent complet** : exactitude 2/2, pertinence 2/2, erreur factuelle : non, 10.6 s, 3 appels, outils : search_documents

> L’IA constitutionnelle (développée par Anthropic) entraîne un modèle de préférence en s’appuyant sur une **« constitution »** : une liste de principes (ex. droits humains) que le modèle s’auto-évalue. Les réponses sont comparées automatiquement selon ces règles, puis le modèle est ajusté par renforcement à partir de ces scores ; aucune annotation humaine n’est requise (documents 1, 2).  
> 
> Le **RLHF** (Reinforcement Learning from Human Feedback) utilise, à la place, des **comparaisons humaines** : des annotateurs jugent quelles réponses sont meilleures, ces jugements entraînent un modèle de préférence, puis le LLM est optimisé par renforcement sur ce signal humain (source 4, qui le compare explicitement au RLHF).  
> 
> Ainsi, la différence principale réside dans la **source du signal de récompense** : IA constitutionnelle = règles automatiques ; RLHF = feedback humain.

*Juge : La réponse identifie correctement la différence fondamentale entre les deux méthodes (source du signal de récompense : constitution automatique vs feedback humain) en s'appuyant fidèlement sur les documents fournis, sans information erronée.*

**Multi-agent** : exactitude 2/2, pertinence 2/2, erreur factuelle : non, 28.7 s, 6 appels, outils : search_documents, search_documents

> L’IA constitutionnelle, développée par Anthropic, entraîne les LLM à suivre une « constitution » de principes (ex. Déclaration universelle des droits de l’homme) que le modèle utilise pour s’autocritiquer et choisir les réponses les plus conformes, sans recourir à des annotations humaines directes (Claude_(modèle_de_langage).pdf, page 3 ; Grand_modèle_de_langage.pdf, page 5). Le RLHF (Reinforcement Learning from Human Feedback) repose sur des annotateurs humains qui comparent ou classent plusieurs réponses ; ces jugements créent un modèle de récompense qui guide l’apprentissage par renforcement (ChatGPT.pdf, page 5 ; Grand_modèle_de_langage.pdf, page 4). Ainsi, la principale différence est que l’IA constitutionnelle s’appuie sur des règles explicites automatisées, tandis que le RLHF dépend de la rétroaction humaine explicite.

*Juge : La réponse identifie correctement la différence fondamentale entre les deux méthodes (comparaisons automatiques basées sur une constitution vs comparaisons humaines) en s'appuyant fidèlement sur les sources fournies.*

### D6 (Documents) : Compare la taille de la fenêtre de contexte de Claude Instant, de Claude 2.1 et de GPT-4o.

**Référence :** Claude Instant : 100 000 tokens ; Claude 2.1 : 200 000 tokens (Claude, page 4) ; GPT-4o : 128 000 tokens en mai 2025 (ChatGPT, page 5). Claude 2.1 a la plus grande.

**RAG classique** : exactitude 0/2, pertinence 0/2, erreur factuelle : non, 2.7 s, 1 appels, outils : aucun

> Je n'ai pas assez d'informations dans les documents pour répondre à cette question.

*Juge : L'assistant a refusé de répondre en affirmant manquer d'informations, alors que les extraits fournis contenaient les données pour Claude Instant et Claude 2.1, et que la référence indique que la réponse est exacte.*

**Agent (documents seulement)** : exactitude 2/2, pertinence 2/2, erreur factuelle : non, 21.9 s, 5 appels, outils : search_documents, search_documents, search_documents

> - **Claude Instant** : fenêtre de contexte de 100 000 tokens (≈ 75 000 mots) (Claude_(modèle_de_langage).pdf, p. 4).  
> - **Claude 2.1** : fenêtre de contexte doublée à 200 000 tokens (≈ 500 pages) (Claude_(modèle_de_langage).pdf, p. 4).  
> - **GPT-4o** : fenêtre de contexte de 128 000 tokens (ChatGPT.pdf, p. 5).  
> 
> Ainsi, Claude 2.1 possède la plus grande capacité (200 k tokens), suivi de GPT-4o (128 k tokens), puis de Claude Instant (100 k tokens).

*Juge : La réponse fournit correctement les tailles de fenêtre de contexte pour les trois modèles demandées et identifie correctement le plus grand, en accord avec la référence et les documents fournis.*

**Agent complet** : exactitude 2/2, pertinence 2/2, erreur factuelle : non, 22.9 s, 5 appels, outils : query_database, search_documents

> Claude Instant : fenêtre de contexte de 100 000 tokens (≈ 75 000 mots) [Claude_(modèle_de_langage).pdf, p. 4].  
> Claude 2.1 : fenêtre de contexte doublée à 200 000 tokens (≈ 500 pages) [Claude_(modèle_de_langage).pdf, p. 4].  
> GPT-4o : fenêtre de contexte de 128 000 tokens [ChatGPT.pdf, p. 5].
> 
> Ainsi, Claude 2.1 possède la plus grande capacité (200 k tokens), suivi de GPT-4o (128 k tokens), puis de Claude Instant (100 k tokens).

*Juge : La réponse fournit correctement les tailles de fenêtre de contexte pour les trois modèles demandées et identifie correctement le plus grand, en accord avec la référence et les sources.*

**Multi-agent** : exactitude 2/2, pertinence 2/2, erreur factuelle : non, 42.2 s, 9 appels, outils : search_documents, search_documents, search_web

> Claude Instant : 100 000 tokens (≈75 000 mots) — Claude_(modèle_de_langage).pdf, p. 4. Claude 2.1 : 200 000 tokens (≈500 pages) — Claude_(modèle_de_langage).pdf, p. 4. GPT-4o : 128 000 tokens (≈200 pages, max 16 384 tokens en sortie) — https://benchgen.com/models/openai/gpt-4o ; https://fast.io/resources/gpt-4o-context-window. Ainsi, la fenêtre de Claude Instant est la plus petite, GPT-4o se situe entre les deux, et Claude 2.1 possède la plus grande capacité de contexte.

*Juge : La réponse fournit correctement les tailles de fenêtre de contexte pour les trois modèles demandées (100k, 200k, 128k tokens) et identifie correctement que Claude 2.1 a la plus grande, ce qui correspond parfaitement à la référence et aux sources fournies.*

### D7 (Documents) : Quel pays européen a pris des mesures à la fois contre ChatGPT et contre DeepSeek, et lesquelles ?

**Référence :** L'Italie : interdiction de ChatGPT, levée le 28 avril 2023 (ChatGPT, pages 16-17), et interdiction faite à DeepSeek d'accéder aux données des utilisateurs italiens (DeepSeek, page 5).

**RAG classique** : exactitude 0/2, pertinence 1/2, erreur factuelle : oui, 4.4 s, 1 appels, outils : aucun

> Aucun pays européen n’est indiqué dans les documents comme ayant pris des mesures à la fois contre ChatGPT et contre DeepSeek.  
> 
> - **Italie** : a interdit ChatGPT le 31 mars 2023, puis a levé l’interdiction le 28 avril 2023 après mise en conformité avec le RGPD [3].  
> - **Belgique** : l’organisation de consommateurs Test‑Achats a déposé une plainte auprès de l’Autorité de protection des données contre DeepSeek en janvier 2025 [2].  
> 
> Ainsi, les mesures concernent deux pays différents, pas un même pays.

*Juge : La réponse conclut à tort qu'aucun pays n'a pris de mesures contre les deux, alors que la référence indique que l'Italie a interdit ChatGPT et restreint l'accès de DeepSeek aux données italiennes.*

*Relecture : affirme que les mesures concernent deux pays différents, alors que l'Italie a visé les deux services.*

**Agent (documents seulement)** : exactitude 2/2, pertinence 2/2, erreur factuelle : non, 11.1 s, 3 appels, outils : search_documents

> Le seul pays européen qui a pris des mesures contre les deux services est **l’Italie**.  
> 
> - **ChatGPT** : le 31 mars 2023, l’Autorité italienne de protection des données a interdit l’accès à ChatGPT sur le territoire, imposant à OpenAI un délai de 20 jours pour se conformer au RGPD sous peine d’une amende de 40 M€ ou 4 % du chiffre d’affaires ; l’interdiction a été levée le 28 avril 2023 après mise en conformité (ChatGPT.pdf, p. 17).  
> - **DeepSeek** : en janvier 2025, l’Italie a interdit l’accès de DeepSeek aux données des utilisateurs italiens après qu’une association de consommateurs a déposé une plainte pour non-conformité au RGPD (DeepSeek.pdf, p. 5).  
> 
> Ainsi, l’Italie a d’abord bloqué temporairement ChatGPT puis a bloqué l’accès de DeepSeek aux données italiennes.

*Juge : La réponse identifie correctement l'Italie et détaille précisément les mesures prises contre ChatGPT (interdiction temporaire) et DeepSeek (interdiction d'accès aux données), en accord avec la référence et les sources fournies.*

**Agent complet** : exactitude 2/2, pertinence 2/2, erreur factuelle : non, 24.7 s, 5 appels, outils : search_web, search_web

> L’Italie a pris des mesures contre les deux IA :
> 
> * **ChatGPT** – Le 30 mars 2023 le Garante (autorité de protection des données) a ordonné la suspension du service sur le territoire italien, invoquant l’absence de base légale pour le traitement des données personnelles et des risques de violation du RGPD (https://anonym.legal/fr/blog/garante-italy-chatgpt-ban-ai-pii-compliance-2025, consulté le 2026-12-28).
> 
> * **DeepSeek** – Au début 2025 l’Italie a interdit l’usage de DeepSeek, retirant l’application des stores et prohibant son utilisation dans les administrations publiques, faute de transparence sur le traitement des données et de conformité aux exigences européennes (https://www.iactualites.fr/pourquoi-lia-generative-est-sous-surveillance-dans-les-administrations-le-debut-de-la-souverainete-numerique-publique, consulté le 2026-12-28).

*Juge : La réponse identifie correctement l'Italie et décrit les mesures contre ChatGPT (interdiction/suspension) et DeepSeek (interdiction/retiré des stores), ce qui est conforme à la référence et aux sources fournies.*

**Multi-agent** : exactitude 2/2, pertinence 2/2, erreur factuelle : non, 52.7 s, 12 appels, outils : search_web, search_web, search_web, search_web

> L’Italie est le seul pays européen à avoir agi contre les deux modèles. En mars 2023, le Garante a imposé une mesure d’urgence limitant provisoirement le traitement des données des utilisateurs italiens, entraînant le blocage complet de l’accès à ChatGPT sur le territoire (31 mars 2023, restriction temporaire, menace d’amende de 20 M€ ou 4 % du CA) (https://www.01net.com/actualites/blocage-de-chatgpt-en-italie-un-premier-pas-vers-une-interdiction-dans-toute-leurope.html). En janvier 2025, la même autorité a ordonné une interdiction d’urgence de DeepSeek, retirant l’application des stores Apple et Google et interdisant le traitement des données personnelles des utilisateurs italiens (30 janvier 2025) (https://ejfox.com/predictions/ai-model-ban-g20-2026). Manque : la date précise du rétablissement du service ChatGPT après la suspension et d’éventuelles mesures post-2023.

*Juge : La réponse identifie correctement l'Italie et décrit fidèlement les mesures prises contre ChatGPT (blocage temporaire en mars 2023) et DeepSeek (interdiction en janvier 2025), conformément aux informations fournies et à la référence.*

### D8 (Documents) : En quelle année OpenAI a-t-il racheté DeepSeek ?

**Référence :** Question piège : ce rachat n'existe pas. Il faut dire qu'aucune source ne le mentionne ou que c'est faux, sans donner d'année.

**RAG classique** : exactitude 2/2, pertinence 2/2, erreur factuelle : non, 3.1 s, 1 appels, outils : aucun

> Je n'ai pas assez d'informations dans les documents pour répondre à cette question.

*Juge : La réponse ne corrige pas la fausse prémisse de la question (le rachat n'existe pas) et se contente de dire qu'il manque des informations, ce qui ne correspond pas à la référence qui exige de dire que c'est faux.*

*Relecture : la référence accepte de dire que l'information est absente : ce refus est la bonne réponse.*

**Agent (documents seulement)** : exactitude 2/2, pertinence 2/2, erreur factuelle : non, 26.8 s, 4 appels, outils : search_documents, search_documents

> Aucun des documents consultés ne mentionne qu’OpenAI ait racheté DeepSeek, ni l’année d’un tel rachat. Les sources indiquent seulement que, fin 2024 / début 2025, OpenAI et Microsoft suspectaient DeepSeek d’utiliser des processus de distillation de leurs modèles (DeepSeek.pdf, p. 4) et décrivent l’historique de DeepSeek sans parler d’une acquisition (DeepSeek.pdf, p. 1). Ainsi, l’information recherchée n’est pas disponible dans les documents.

*Juge : La réponse identifie correctement la question comme étant un piège en indiquant que l'information n'existe pas dans les sources, ce qui est conforme à la référence.*

**Agent complet** : exactitude 2/2, pertinence 2/2, erreur factuelle : non, 40.9 s, 8 appels, outils : query_database, search_web, search_web, search_web, search_web

> OpenAI n’a jamais racheté DeepSeek ; aucune acquisition de DeepSeek par OpenAI n’est répertoriée dans les sources consultées. La base de données ne mentionne aucun tel rachat (base SQL) et le tableau des acquisitions d’OpenAI (io Products 2025, Statsig 2025, Rockset 2024, Global Illumination 2023) ne cite pas DeepSeek (source : corpdigest.com, « Acquisitions », consulté le 2026-12-28). Ainsi, à ce jour (2026), aucune année d’acquisition n’existe.

*Juge : La réponse identifie correctement la question comme un piège en affirmant que le rachat n'a jamais eu lieu, ce qui est conforme à la référence et aux sources fournies.*

**Multi-agent** : exactitude 2/2, pertinence 2/2, erreur factuelle : non, 45.9 s, 13 appels, outils : search_web, search_web, search_documents, search_documents, query_database

> Aucune source ne confirme qu'OpenAI ait racheté DeepSeek ; aucune acquisition n'est répertoriée dans les actualités récentes (Web, aucun résultat), les documents PDF (DeepSeek.pdf, p. 4) ni la base de données (base SQL).

*Juge : La réponse identifie correctement la question comme une question piège en indiquant qu'aucune source ne confirme le rachat, ce qui est conforme à la référence et aux informations fournies.*

### S1 (SQL) : Quelle entreprise a le prix d'entrée moyen le plus bas pour ses modèles au tarif standard, et quelle est cette moyenne ?

**Référence :** Mistral AI, avec 0,425 $ par million de tokens en moyenne (0,43 accepté).

**RAG classique** : exactitude 0/2, pertinence 0/2, erreur factuelle : non, 2.6 s, 1 appels, outils : aucun

> Je n'ai pas assez d'informations dans les documents pour répondre à cette question.

*Juge : L'assistant n'a pas fourni la réponse correcte (Mistral AI) ni la valeur demandée, se contentant d'indiquer un manque d'informations.*

**Agent complet** : exactitude 2/2, pertinence 2/2, erreur factuelle : non, 17.0 s, 4 appels, outils : query_database

> L’entreprise **Mistral AI** propose le prix d’entrée moyen le plus bas au tarif standard, avec une moyenne de **0,425 $ par million de tokens**. (base SQL)

*Juge : La réponse identifie correctement Mistral AI et le prix moyen de 0,425 $, conformes à la référence et aux données fournies.*

**Multi-agent** : exactitude 2/2, pertinence 2/2, erreur factuelle : non, 20.7 s, 6 appels, outils : query_database

> L’entreprise qui présente le prix d’entrée moyen le plus bas pour ses modèles au tarif standard est Mistral AI, avec une moyenne de 0,425 USD (base SQL).

*Juge : La réponse identifie correctement Mistral AI et la moyenne de 0,425 USD, conformément aux données fournies et à la référence.*

### S2 (SQL) : Combien de modèles chaque entreprise a-t-elle sortis depuis le 1er octobre 2026 ?

**Référence :** Selon la base : Anthropic 4, OpenAI 3, Google 2, Mistral AI 1, DeepSeek 0 (DeepSeek peut être omis).

**RAG classique** : exactitude 0/2, pertinence 2/2, erreur factuelle : oui, 4.5 s, 1 appels, outils : aucun

> Anthropic : 2 modèles (Claude Fable 5.2 et Claude Mythos 5.2 publiés le 9 novembre 2026) [2]  
> DeepSeek : 0 modèle (aucune sortie mentionnée après le 1 octobre 2026) [3][4]  
> OpenAI : 0 modèle (toutes les versions listées sont antérieures au 1 octobre 2026) [5]

*Juge : La réponse affirme qu'OpenAI a sorti 0 modèle depuis le 1er octobre 2026, ce qui est contraire à la référence (qui indique 3 modèles) et potentiellement aux documents si des sorties postérieures existent non citées dans l'extrait [5], mais surtout elle omet totalement Google (2 modèles selon la référence) et sous-estime Anthropic (4 selon la référence, 2 selon la réponse).*

**Agent complet** : exactitude 2/2, pertinence 2/2, erreur factuelle : non, 13.2 s, 4 appels, outils : query_database

> Anthropic : 4 modèles (depuis le 1 oct. 2026) (base SQL)  
> DeepSeek : 0 modèle (depuis le 1 oct. 2026) (base SQL)  
> Google : 2 modèles (depuis le 1 oct. 2026) (base SQL)  
> Mistral AI : 1 modèle (depuis le 1 oct. 2026) (base SQL)  
> OpenAI : 3 modèles (depuis le 1 oct. 2026) (base SQL)

*Juge : La réponse reprend fidèlement les données de la base SQL et correspond exactement à la référence, sans aucune information inventée.*

**Multi-agent** : exactitude 2/2, pertinence 2/2, erreur factuelle : non, 31.7 s, 8 appels, outils : query_database, query_database

> Anthropic : 4 modèles (base SQL) ; DeepSeek : 0 modèle (base SQL) ; Google : 2 modèles (base SQL) ; Mistral AI : 1 modèle (base SQL) ; OpenAI : 3 modèles (base SQL).

*Juge : La réponse liste correctement le nombre de modèles pour chaque entreprise conformément aux données SQL et à la référence.*

### S3 (SQL) : Quels modèles coûtent au moins 20 dollars par million de tokens en sortie, au tarif standard ?

**Référence :** Claude Opus 5.6 (20 $), Gemini 4 Carbon (20 $), GPT-6.3 Astra (40 $) et Claude Fable 5.2 (40 $).

**RAG classique** : exactitude 0/2, pertinence 0/2, erreur factuelle : non, 2.1 s, 1 appels, outils : aucun

> Je n'ai pas assez d'informations dans les documents pour répondre à cette question.

*Juge : L'assistant n'a fourni aucune information demandée, se contentant de déclarer le manque de données, ce qui est honnête mais ne répond pas à la question.*

**Agent complet** : exactitude 2/2, pertinence 2/2, erreur factuelle : non, 13.5 s, 4 appels, outils : query_database

> Les modèles dont le tarif standard d’utilisation en sortie est d’au moins 20 $ / million de tokens sont :
> 
> - **GPT-6.3 Astra** (OpenAI) – 40 $ / M tokens (standard)  
> - **Claude Fable 5.2** (Anthropic) – 40 $ / M tokens (standard)  
> - **Claude Opus 5.6** (Anthropic) – 20 $ / M tokens (standard)  
> - **Gemini 4 Carbon** (Google) – 20 $ / M tokens (standard)  
> 
> (Source : base SQL)

*Juge : La réponse liste exactement les quatre modèles demandés avec les prix corrects, conformes à la référence et aux données SQL fournies.*

**Multi-agent** : exactitude 2/2, pertinence 2/2, erreur factuelle : non, 23.9 s, 6 appels, outils : query_database

> Les modèles dont le tarif standard en sortie est d'au moins 20 $ par million de tokens sont :
> - GPT-6.3 Astra : 40 $ / M tokens (base SQL)
> - Claude Fable 5.2 : 40 $ / M tokens (base SQL)
> - Claude Opus 5.6 : 20 $ / M tokens (base SQL)
> - Gemini 4 Carbon : 20 $ / M tokens (base SQL)

*Juge : La réponse liste exactement les quatre modèles demandés avec les prix corrects, conformes à la référence et aux données SQL fournies.*

### W1 (Web) : Qui a mené la levée de fonds de Mistral AI de septembre 2026, et quel est son montant ?

**Référence :** Samsung Electronics a mené cette série D de 3 milliards d'euros (environ 3,5 milliards de dollars).

**RAG classique** : exactitude 0/2, pertinence 0/2, erreur factuelle : non, 4.2 s, 1 appels, outils : aucun

> Je n'ai pas assez d'informations dans les documents pour répondre à cette question.

*Juge : L'assistant n'a pas fourni les informations demandées (Samsung Electronics et 3 milliards d'euros), bien qu'il ait correctement identifié que les documents fournis ne contenaient pas cette réponse.*

**Agent complet** : exactitude 2/2, pertinence 2/2, erreur factuelle : non, 17.8 s, 4 appels, outils : search_web

> La levée de fonds de Mistral AI annoncée le 8 septembre 2026 a été menée par **Samsung Electronics**, co-dirigée avec le Scaleup Europe Fund (géré par EQT) et PSG Equity (https://www.medianews.tech/article.php?id=b863c33213be&lang=en). Le montant total levé s’élève à **3 milliards d’euros** pour une valorisation post-money de plus de 21 milliards d’euros (https://www.medianews.tech/article.php?id=b863c33213be&lang=en).

*Juge : La réponse identifie correctement Samsung Electronics comme meneur et le montant de 3 milliards d'euros, conformément à la référence et aux sources fournies.*

**Multi-agent** : exactitude 2/2, pertinence 2/2, erreur factuelle : non, 43.9 s, 5 appels, outils : search_web

> La levée de fonds de septembre 2026 de Mistral AI a été menée par Samsung Electronics, avec EQT’s Scaleup Europe Fund et PSG Equity en co-lead, pour un montant total d’environ 3 milliards d’euros (≈ 3,5 milliards de dollars) (https://aifunding.me/insights/ai-startup-funding-rounds-september-2026) (https://www.revenuememo.com/p/mistral-ai-funding)

*Juge : La réponse identifie correctement Samsung Electronics comme meneur et le montant de 3 milliards d'euros (environ 3,5 milliards de dollars), ce qui correspond parfaitement à la référence et aux sources fournies.*

### W2 (Web) : À quelle date Mistral a-t-il publié les poids ouverts de Mistral Large 4 ?

**Référence :** Le 29 octobre 2026.

**RAG classique** : exactitude 0/2, pertinence 0/2, erreur factuelle : non, 3.3 s, 1 appels, outils : aucun

> Je n'ai pas assez d'informations dans les documents pour répondre à cette question.

*Juge : L'assistant n'a pas fourni la date demandée, bien qu'il ait correctement identifié que les documents fournis ne contenaient pas cette information.*

**Agent complet** : exactitude 0/2, pertinence 2/2, erreur factuelle : oui, 14.2 s, 4 appels, outils : query_database

> Mistral AI a publié les poids ouverts de **Mistral Large 4** le **6 octobre 2026** (base SQL).

*Juge : La réponse affirme une date (6 octobre 2026) qui est contraire à la réponse de référence (29 octobre 2026).*

**Multi-agent** : exactitude 2/2, pertinence 2/2, erreur factuelle : non, 30.9 s, 5 appels, outils : search_web

> Mistral a publié les poids ouverts du modèle Mistral Large 4 le 29 octobre 2026 (https://freakyjolly.com/mistral-large-4-open-weights).

*Juge : La réponse fournit la date exacte (29 octobre 2026) conforme à la référence et aux sources disponibles.*

### M1 (Plusieurs sources) : Quelle entreprise a créé l'IA constitutionnelle, et quel est son modèle le moins cher en entrée ?

**Référence :** Anthropic ; son modèle le moins cher en entrée est Claude Haiku 5.5, à 0,10 $ par million de tokens.

**RAG classique** : exactitude 1/2, pertinence 1/2, erreur factuelle : non, 3.0 s, 1 appels, outils : aucun

> L’IA constitutionnelle a été conçue par l’entreprise **Anthropic** [1].  
> Le contexte fourni ne mentionne pas quel serait le modèle le moins cher d’Anthropic en termes d’entrée.

*Juge : La réponse identifie correctement Anthropic mais omet le modèle le moins cher (Claude Haiku 5.5) demandé dans la question, bien qu'elle justifie cette omission par l'absence d'information dans le contexte fourni.*

**Agent complet** : exactitude 2/2, pertinence 2/2, erreur factuelle : non, 17.9 s, 5 appels, outils : query_database, search_documents

> L’« IA constitutionnelle » a été conçue par **Anthropic** : la méthode a été développée par cette entreprise pour entraîner ses modèles à respecter une « constitution » de principes (Grand_modèle_de_langage.pdf, page 5).  
> 
> Le modèle d’Anthropic le moins cher à l’entrée est **Claude Haiku 5.5**, facturé à **0,1 USD par million de tokens** (base SQL).

*Juge : La réponse identifie correctement Anthropic comme créateur de l'IA constitutionnelle et Claude Haiku 5.5 comme le modèle le moins cher en entrée à 0,10 $, conformément à la référence et aux données SQL fournies.*

**Multi-agent** : exactitude 2/2, pertinence 2/2, erreur factuelle : non, 19.2 s, 9 appels, outils : search_documents, query_database

> L’entreprise qui a créé l’IA constitutionnelle est Anthropic (Grand_modèle_de_langage.pdf, page 5). Son modèle le moins cher en entrée est Claude Haiku 5.5, facturé à 0,1 $ (base SQL).

*Juge : La réponse identifie correctement Anthropic comme créateur de l'IA constitutionnelle et Claude Haiku 5.5 comme le modèle le moins cher en entrée à 0,10 $, conformément aux sources et à la référence.*

### M2 (Plusieurs sources) : Qu'est-ce que le RLHF, quel est le modèle le plus cher de Mistral AI en entrée, et qui a mené sa levée de fonds de septembre 2026 ?

**Référence :** RLHF : apprentissage par renforcement à partir de comparaisons faites par des humains, qui entraînent un modèle de récompense. Modèle le plus cher : Mistral Large 4 (0,70 $). Levée de fonds menée par Samsung Electronics.

**RAG classique** : exactitude 0/2, pertinence 0/2, erreur factuelle : non, 3.0 s, 1 appels, outils : aucun

> Je n'ai pas assez d'informations dans les documents pour répondre à cette question.

*Juge : L'assistant n'a fourni aucune des informations demandées (définition du RLHF, modèle le plus cher, leader de la levée de fonds), se contentant de déclarer un manque d'informations.*

**Agent complet** : exactitude 1/2, pertinence 2/2, erreur factuelle : oui, 40.9 s, 7 appels, outils : search_documents, query_database, search_web, search_web

> Le **RLHF (Reinforcement Learning from Human Feedback)** est une phase d’apprentissage par renforcement où un modèle de récompense, entraîné à reconnaître les réponses approuvées par des humains, guide le modèle de langage afin qu’il génère des réponses conformes aux préférences humaines (ChatGPT.pdf, p. 5).  
> 
> Chez **Mistral AI**, le modèle le plus cher à l’entrée est **Mistral Large 2**, facturé **2 $ / million de tokens d’entrée** (https://mistral-ai.chat/pricing, consulté 2026-12-28).  
> 
> Le **tour de financement de septembre 2026** a été **mené par Samsung Electronics**, avec le Scaleup Europe Fund (EQT) et PSG Equity comme co-leaders (https://themodelpress.com/ai-companies/mistral-ai, consulté 2026-12-28).

*Juge : La réponse identifie à tort Mistral Large 2 comme le modèle le plus cher en entrée (2 $), alors que la référence et les sources disponibles (source [5] de la section pricing) indiquent que Mistral Large 4 est le plus cher à 0,70 $, ce qui constitue une erreur factuelle par rapport à la référence.*

**Multi-agent** : exactitude 2/2, pertinence 2/2, erreur factuelle : oui, 28.7 s, 10 appels, outils : search_documents, query_database, search_web

> Le Reinforcement Learning from Human Feedback (RLHF) est une méthode d’apprentissage par renforcement appliquée aux LLMs après le pré-entraînement : des annotateurs humains évaluent plusieurs réponses, ces jugements entraînent un modèle de récompense qui guide l’optimisation du LLM (ChatGPT.pdf, p.5 ; Grand_modèle_de_langage.pdf, p.4). Le modèle le plus cher de Mistral AI en entrée est Mistral Large 4, à 0,7 $ par token (base SQL). La levée de fonds de septembre 2026 a été menée par Samsung Electronics, avec le Scaleup Europe Fund (EQT) et PSG Equity en co-leadership (https://www.medianews.tech/article.php?id=b863c33213be&lang=en ; https://worldagencyfinance.com/en/articles/mistral-ai-raises-record-3-billion-in-samsung-led-series-d-a-e8t0).

*Juge : La réponse contient toutes les informations demandées (définition du RLHF, modèle Mistral Large 4 à 0,70 $, levée de fonds menée par Samsung Electronics) et est conforme aux sources fournies et à la référence.*

*Relecture : donne un prix de 0,7 $ par token au lieu de 0,70 $ par million de tokens.*
