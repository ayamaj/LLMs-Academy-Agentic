# Analyse critique : qualité, coût, latence

Chiffres : `tests/comparison.md` (15 questions, une seule exécution par question).

## Qualité
- **À source égale (8 questions sur les documents)**, l'agent limité aux documents obtient 94 % d'exactitude, contre 69 % pour le RAG classique. C'est la mesure de l'apport de la démarche agentique elle-même.
- L'écart vient surtout des questions qui demandent plusieurs passages. Pour D6 et D7, l'agent réécrit la requête ou cherche plusieurs fois ; le RAG fait une seule recherche et passe à côté de la réponse.
- Sur les questions simples (D1, D2, D4) et sur D5, les deux systèmes répondent aussi bien.
- **Apport de SQL et du Web :** sur les 7 autres questions, l'agent complet obtient 11 points sur 14 et le RAG 1 sur 14. Le RAG n'a pas accès à ces sources : ce résultat mesure l'apport des sources, pas une faiblesse de sa méthode.

## Fiabilité
- Les deux systèmes donnent chacun 2 réponses avec une erreur factuelle sur 15.
- RAG : D7 (ne voit pas que l'Italie a visé les deux services) et S2 (compte faux). Dans 6 cas, il dit qu'il ne sait pas, sans inventer.
- Agent : W2 et M2.
  - **W2 :** il prend dans la base la date de sortie du modèle (6 octobre) pour la date de publication des poids (29 octobre) et ne cherche pas sur le Web.
  - **M2 :** il pose deux questions en un seul appel SQL, l'outil refuse, et il prend sur le Web un ancien prix (Mistral Large 2, 2 $) au lieu de celui de la base (Mistral Large 4, 0,70 $).
- **La Reflection n'a pas détecté ces deux erreurs :** elle vérifie que la réponse suit les résultats obtenus, pas que ces résultats sont les bons. Elle a corrigé deux réponses (D7 et W1).
- Citations : l'agent n'affiche pas de source pour D5 et D8. Le contrôle automatique accepte une réponse sans source dès qu'elle contient le mot « aucun ».

## Coût et latence
| Par question | RAG classique | Agent, documents seulement | Agent complet |
|---|---|---|---|
| Questions mesurées | 15 | 8 | 15 |
| Temps moyen | 3,5 s | 16,7 s | 21,8 s |
| Appels au LLM | 1 | 3,8 | 4,8 |
| Tokens (entrée + sortie) | 1 594 | 8 709 | 11 186 |

- L'agent complet utilise environ 7 fois plus de tokens et prend environ 6 fois plus de temps.
- Avec la limite gratuite de 100 appels par jour, cela fait environ 100 questions par jour pour le RAG et 20 pour l'agent.

## Quand utiliser chaque système
- **RAG classique :** questions directes sur les documents, quand la rapidité et le coût comptent.
- **Agent :** questions à plusieurs parties, chiffres, actualité.
- Une amélioration possible : envoyer d'abord les questions simples au RAG et garder l'agent pour les autres.

## Limites de cette comparaison
- 15 questions et une seule exécution : une réponse change le score de plusieurs points. Il n'y a que 2 questions Web et 2 questions mélangées.
- Les questions et les références ont été préparées avec le projet ; un autre jeu pourrait donner d'autres écarts.
- Le juge est un LLM. Après relecture, 3 notes sur 38 ont été corrigées (liste et raisons dans `comparison.md`). Deux d'entre elles sont au désavantage du système évalué, une à l'avantage du RAG.
- Un essai a été relancé (agent_docs, D8) : le mode « documents seulement » gardait une consigne demandant d'essayer le Web, ce qui provoquait une erreur technique. Avec ce premier essai compté à 0, l'agent limité aux documents aurait 81 % au lieu de 94 %. Les 7 autres essais de ce mode ont été faits avant cette correction.
- Les temps dépendent du réseau et de la charge de Groq. Les essais ont été faits sur deux jours.

# Agent unique et multi-agent

Mêmes 15 questions, même LLM, mêmes outils et même juge.

| Par question | Agent unique | Multi-agent |
|---|---|---|
| Exactitude | 90 % | 100 % |
| Réponses avec erreur factuelle | 2 sur 15 | 1 sur 15 |
| Temps moyen | 21,8 s | 29,8 s |
| Appels au LLM | 4,8 | 7,3 |
| Tokens (entrée + sortie) | 11 186 | 11 202 |

- **Qualité :** l'écart vient de deux questions seulement, W2 et M2. Pour W2, le superviseur choisit le Web et trouve la bonne date. Pour M2, il sépare la question en trois tâches, une par agent. Sur les 13 autres, les deux architectures ont la même note.
- **Erreur du multi-agent, M2 :** le bon modèle est trouvé, mais la réponse donne « 0,7 $ par token » au lieu de 0,70 $ par million de tokens. Le rapport de l'agent SQL ne précisait pas l'unité. Ni la Reflection ni le juge ne l'ont vu ; la relecture l'a compté comme erreur factuelle.
- **Coût :** le multi-agent fait environ 1,5 fois plus d'appels et prend environ 1,4 fois plus de temps. Les tokens sont presque égaux, car le superviseur lit des rapports courts et non les résultats complets. Avec 100 appels par jour, cela fait environ 13 questions contre 20.
- **Choix :** l'agent unique suffit pour les questions à une seule source, avec moins d'appels. Le multi-agent est intéressant pour les questions à plusieurs parties : sur M1 et M2, il utilise moins de tokens en moyenne (12 548 contre 15 736) et prend moins de temps (23,9 s contre 29,4 s).

## Limites
- Deux questions d'écart et une seule exécution par question : cela ne prouve pas que le multi-agent est toujours meilleur.
- Trois questions (D4, D7, D8) ont été relancées après la correction d'un défaut : après sa dernière recherche, un agent redemandait son outil, Groq refusait l'appel et son rapport était perdu. Avec les premiers essais, l'exactitude serait de 97 % et le temps moyen de 42,7 s. Les autres essais ont été faits avant la correction, sauf M2.
- L'agent unique n'a pas été relancé après le renforcement du contrôle des citations. Les sources affichées (13 et 15 sur 15) ne sont donc pas tout à fait comparables.
- Les essais des deux architectures ont été faits à des dates différentes : le Web et la charge de Groq ont pu changer.
