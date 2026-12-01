# Productiv'IA, épisode 3 : fiches d'analyse et sources

Recherche faite le 1er décembre 2026, vers 9 h 30 (heure de l'Est). Premier épisode avec la ligne éditoriale ajustée : fenêtre de 6 mois, priorité à Claude Pro et à Microsoft 365 Premium, accent sur les finances personnelles.
Étiquettes : **FV** fait vérifié (source officielle lue), **DÉ** déclaration de l'éditeur, **RI** résultat indépendant, **CA** calcul, **HY** hypothèse, **IN** incertitude, **NT** non trouvé.

## Candidats écartés
- Claude dans Excel pour l'offre Pro : activé pour tous les abonnés Pro le 11 mars 2026 (selon The Decoder ; aucune date sur les pages officielles) : hors fenêtre de 6 mois. À reprendre éventuellement en « rappel » d'une fonction existante.
- Compétences financières, connecteurs de données de marché et traçabilité dans Excel (Microsoft, 25 juin 2026) : réservés aux clients professionnels de Microsoft 365 Copilot (FV), pas à Premium.
- Copilot Code pour Microsoft 365 Premium : annoncé en préversion « plus tard cette année » (selon TNW, 25 sept.) ; pas encore disponible.
- Claude Duet (préversion, 21 oct., Pro et Max) : peu documenté ; à étudier dans un prochain épisode.
- Agents Researcher et Analyst de Microsoft 365 Premium : lancés avec l'offre (date de lancement non trouvée sur les pages officielles consultées ; probablement plus de 6 mois).

---

## 1. Personal Finance dans Claude (Anthropic)
| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | Personal Finance in Claude, Anthropic |
| 2 | Nouveauté | Comptes bancaires, cartes, prêts et placements reliés en lecture seule ; questions en langage courant ; graphiques, échéancier, tableau de bord (FV) |
| 3 | Date | 5 nov. 2026, bêta, déploiement progressif (FV) |
| 4 | Problème résolu | Vue consolidée et détection d'anomalies (doublons, frais, hausses) |
| 5 | Cible | Abonnés Pro, Max, Ultra aux États-Unis |
| 6 | Cas concret | Revue mensuelle du budget |
| 7 | Avant / après | Relevés de 3 banques collés et catégorisés à la main / question directe à Claude |
| 8 | Maturité | Bêta (FV) |
| 9 | Géographie | États-Unis uniquement ; banques américaines seulement ; invisible hors des É.-U. ou derrière un VPN étranger (FV) |
| 10 | Plateformes | Web, bureau, iOS, Android (FV) |
| 11 | Intégrations | Plaid ; jusqu'à 16 banques ; 24 mois de transactions ; avoirs de placement (FV) |
| 12 | Prix | Inclus dans Pro, Max, Ultra (FV) ; prix des offres non vérifié au moment de l'enregistrement |
| 13 | Essai | NT |
| 14 | Limites gratuites | Non disponible sur l'offre gratuite (FV) |
| 15 | Sécurité | Lecture seule, aucun mot de passe bancaire vu par Claude (FV) |
| 16 | Confidentialité | Pas de mémoire ni de recherche ultérieure pour les conversations ayant utilisé les comptes ; Plaid sous ses propres conditions (FV) |
| 17 | Entraînement | Conversations du hub non utilisées pour l'entraînement (DÉ) |
| 18 | Stockage | Dans l'historique jusqu'à suppression, selon les pratiques de conservation (FV) |
| 19 | Conformité | NT |
| 20 | Limites techniques | Soldes vieux d'un ou deux jours ; budget surestimé si une banque manque ; pas dans Cowork, les tâches planifiées ni Claude Code (FV) |
| 21 | Limites opérationnelles | Délier la dernière banque efface tableau de bord et budgets, sans retour (FV) |
| 22 | Risques | Concentration de toute la vie financière via un agrégateur ; « pas conçu pour donner des conseils de placement » (FV) |
| 23 | Apprentissage | Très faible |
| 24 | Intérêt | Très élevé pour le thème ; nul au Canada aujourd'hui |
| 25 | Verdict | **À TESTER** (É.-U.) / **À SURVEILLER** (Canada, France) |

## 2. Cowork dans chaque conversation Claude (Anthropic)
| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | Claude Cowork and chat are one Claude, Anthropic |
| 2 | Nouveauté | Tâches complètes dans toute conversation : web, fichiers, code, documents, tableurs avec formules, présentations ; tâches dans le nuage ; accès aux dossiers locaux sur le bureau (FV) |
| 3 | Date | 16 sept. 2026, déploiement progressif sur Pro, Max, Ultra (FV) |
| 4 | Problème résolu | Tri et saisie de documents (impôts, relevés) |
| 5 | Cible | Abonnés Pro et plus |
| 6 | Cas concret | Dossier d'impôts ; allocation d'un portefeuille à partir d'exports de courtiers |
| 7 | Avant / après | Soirée de saisie / tableur généré à vérifier |
| 8 | Maturité | Disponible (Pro) ; GA Entreprise 23 oct., Équipe 12 nov. (FV) |
| 9 | Géographie | NT (pas de restriction mentionnée) |
| 10 | Plateformes | Web, bureau, mobile ; fichiers locaux seulement avec l'application de bureau ouverte (FV) |
| 11 | Intégrations | Google Drive, Gmail, Microsoft 365, Slack ; mémoire (FV) |
| 12 | Prix | Inclus ; décompté des limites de l'offre, tâches longues plus coûteuses (FV) ; prix Pro non vérifié |
| 13 | Essai | NT |
| 14 | Limites gratuites | NT (« Free plans will follow soon », annonce de septembre) |
| 15 | Sécurité | Modes automatique / manuel ; confirmation avant suppression définitive, sauf en utilisation de l'ordinateur (FV) |
| 16 | Confidentialité | Fichiers lus envoyés à Anthropic ; détails NT |
| 17 | Entraînement | NT pour cette fonction |
| 18 | Stockage | NT |
| 19 | Conformité | NT |
| 20 | Limites techniques | Incognito sans fichiers ni code ; Personal Finance indisponible dans Cowork (FV) |
| 21 | Limites opérationnelles | Application de bureau ouverte pour les fichiers locaux (FV) |
| 22 | Risques | Erreurs de lecture de PDF ; suppression en mode ordinateur |
| 23 | Apprentissage | Faible à moyen |
| 24 | Intérêt | Élevé |
| 25 | Verdict | **À TESTER** (copie du dossier, mode manuel) |
| CA | Exemple | Portefeuille fictif de 100 000 $, cible 60 / 40, actions à 68 000 $ : écart de 8 000 $ au-dessus de la cible |

## 3. Copilot dans Excel avec Microsoft 365 Premium (Microsoft)
| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | Copilot dans Excel (Microsoft 365 Premium), Microsoft |
| 2 | Nouveauté | Budgets, tendances, résumés (FV, page Premium Canada) ; compétence de nettoyage des données (doublons, formats, types), chaque modification approuvée (FV, nouveautés d'octobre 2026) |
| 3 | Date | Nettoyage : octobre 2026, jour non précisé, dates « provisoires » (FV) |
| 4 | Problème résolu | Nettoyage des exports bancaires avant budget |
| 5 | Cible | Abonnés Microsoft 365 Premium |
| 6 | Cas concret | Relevé de carte en CSV ; amortissement hypothécaire avec et sans paiement supplémentaire |
| 7 | Avant / après | 20 min de nettoyage / corrections proposées et approuvées |
| 8 | Maturité | Disponible ; inclusion du nettoyage dans Premium : IN |
| 9 | Géographie | Offre vendue au Canada (FV) ; nettoyage « worldwide » non précisé |
| 10 | Plateformes | PC, Mac, iPhone, iPad, Android, fonctions variables (FV) |
| 11 | Intégrations | OneDrive obligatoire (enregistrement automatique) (FV) |
| 12 | Prix | É.-U. : 19,99 $ US/mois ou 199,99 $ US/an (prix de référence), offre temporaire 13,99 $ le premier mois ou 139,99 $ la première année (FV). Canada : 270,00 $ CA/an, 209,00 $ CA la première année pour abonnés existants admissibles (FV) ; mensuel canadien non vérifié |
| 13 | Essai | É.-U. : 1 mois, non cumulable avec l'offre (FV) ; Canada : NT |
| 14 | Limites | « Usage étendu », limites sans chiffre (IN) ; IA réservée au titulaire (FV) |
| 15 | Sécurité | NT pour le grand public |
| 16 | Confidentialité | Renvoi à la déclaration générale (FV) |
| 17 | Entraînement | NT |
| 18 | Stockage | Fichier sur OneDrive (FV) |
| 19 | Conformité | NT |
| 20 | Limites techniques | Formules à vérifier (taux annuel / mensuel ; composition semestrielle des prêts hypothécaires canadiens) (HY) |
| 21 | Limites opérationnelles | Fonctions financières avancées de juin réservées aux licences professionnelles (FV) |
| 22 | Risques | Relevés dans le nuage ; formules erronées |
| 23 | Apprentissage | Faible |
| 24 | Intérêt | Moyen à élevé |
| 25 | Verdict | **À TESTER** (abonnés) / **PAS PRIORITAIRE** (seule raison de s'abonner) |
| CA | Remise | « 20 % de rabais » annoncé ; 209 / 270 = 0,774, soit environ 23 % (écart inexpliqué, IN) |

## Point confidentialité : sujets sensibles dans la mémoire de Claude
- FV : 25 août 2026 : mémoire en sujets modifiables (Réglages > Mémoire) ; « Inclure les sujets sensibles dans la mémoire » désactivé par défaut.

## Sources
- https://claude.com/resources/articles/introducing-personal-finance-in-claude
- https://support.claude.com/en/articles/18185620-use-personal-finance-with-claude
- https://claude.com/resources/articles/cowork-is-now-claude
- https://support.claude.com/en/articles/16761823-claude-cowork-and-chat-are-one-claude
- https://support.claude.com/en/articles/12138966-release-notes
- https://www.microsoft.com/en-ca/microsoft-365/premium-upgrade
- https://www.microsoft.com/microsoft-365-copilot/pricing/individuals
- https://support.microsoft.com/en-US/Office/introducing-microsoft-365-premium
- https://techcommunity.microsoft.com/blog/microsoft-copilot-blog/what's-new-in-microsoft-copilot--october-2026/4568528
- https://microsoft.com/en-us/microsoft-365/blog/2026/06/25/copilot-in-excel-built-for-the-era-of-frontier-finance
