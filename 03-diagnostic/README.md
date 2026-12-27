# 03 - Diagnostic et comparaison (Python vs SWI-Prolog)

Comparaison du système expert de diagnostic PC (5 catégories, 16 règles `R1`–`R16`) sur le scénario **Démarrage / alimentation** (`Oui`, `Oui`) :

| Critère | Python (`rules.json` + interface) | SWI-Prolog (`diagnostic.pl`) |
| :--- | :--- | :--- |
| Paradigme | Impératif / orienté données | Déclaratif / logique (`forward_chain/1`) |
| État / mémoire | Variables & structures Python | Prédicats dynamiques (`assertz`, `retractall`, `fired/1`) |
| Diagnostic obtenu | Possible panne d'alimentation (`R1`) | Possible panne d'alimentation (`[r1]`) |

Les captures d'exécution correspondantes et le rapport PDF sont ajoutés dans ce dossier.
