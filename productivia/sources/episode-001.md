# Productiv'IA, épisode 1 (relance) : fiches d'analyse et sources

Recherche faite le 3 décembre 2026 (UTC), soit le 2 décembre au soir, heure de l'Est. Fenêtre d'antériorité : 3 juin 2026 → 3 décembre 2026.
Étiquettes : **FV** fait vérifié (source officielle lue), **DÉ** déclaration de l'éditeur, **RI** résultat indépendant, **CA** calcul, **HY** hypothèse, **IN** incertitude, **NT** non trouvé dans les sources consultées.

## Candidats écartés
- Claude pour Apple Watch (1er déc. 2026, toutes offres) : gardé pour un prochain épisode (pas une fonction propre à Pro).
- Envoi de fichiers vers les applications connectées (bêta, 24 nov. 2026, Pro/Max/Ultra) : bon candidat pour un prochain épisode.
- Installer un artefact comme application (bêta, 24 nov. 2026) : prochain épisode possible.
- Claude Meetings, utilisation de l'ordinateur (bêta) pour Team/Enterprise, projets bêta : réservés aux offres organisation.
- Finances personnelles dans Claude (5 nov. 2026) : États-Unis seulement (FV, notes de version).
- Copilot Cowork (préversion) : mentionné sur la page des limites Microsoft (Premium « Limited usage », « Currently only available in the US and Canada ») ; mode d'emploi grand public non trouvé → à approfondir.
- Code dans Copilot : « en préversion pour les abonnés Premium et Pro plus tard cette année » (blogue du 25 sept. 2026) ; statut actuel NT.
- Nouveautés de Copilot de novembre 2026 relevées par Releasebot : toutes orientées entreprise (licences Microsoft 365 Copilot).
- Aucun outil tiers (Gemini, ChatGPT, etc.) retenu : pas de nouveauté vérifiée sans équivalent dans Claude Pro ou Copilot Premium pour cet épisode.

---

## 1. Claude Cowork dans chaque conversation (Anthropic, offre Pro)
| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | Claude Cowork « et la discussion ne font qu'un » (Anthropic) |
| 2 | Nouveauté | Discussion et Cowork fusionnés dans une seule conversation ; « Ask Claude for what you need, and it can decide which tool to use » (FV, article 16761823) |
| 3 | Date | 16 sept. 2026 (FV, notes de version) ; tâches Cowork Pro/Max/Ultra dans le nuage depuis le 6 oct. 2026 (FV, article 15520349) |
| 4 | Problème résolu | Passer de la réponse au travail fini (fichiers, tableurs, rangement, veille) |
| 5 | Cible | Abonnés Pro, Max, Ultra (FV) |
| 6 | Cas concrets | Reçus pour les impôts → classeur Excel ; rangement du dossier Téléchargements ; veille hebdomadaire planifiée (subventions thermopompe) |
| 7 | Avant / après | ≈ 2 h de saisie pour 60 reçus → ≈ 15 min de vérification (HY, estimation non mesurée) |
| 8 | Maturité | Déploiement progressif (FV) ; Linux en bêta (FV) |
| 9 | Canada | Canada dans la politique des régions prises en charge, en vigueur le 12 nov. 2026, couvrant Claude.ai et Cowork (FV) |
| 10 | Plateformes | Web, Claude Desktop (macOS, Windows, Linux bêta), iOS et Android (FV, 15520349). Fichiers locaux, navigateur et utilisation de l'ordinateur seulement via Claude Desktop ouvert (FV) |
| 11 | Intégrations | Connecteurs ; tâches planifiées (toutes offres payantes) (FV, 13854387) |
| 12 | Prix | Pro : 20 $/mois en mensuel, 17 $/mois en annuel (200 $ payés d'avance) ; devise non précisée sur la page ; aucun prix en CAD (FV absence, claude.com/pricing) → prix CAD non vérifié |
| 13 | Essai | NT |
| 14 | Limites | « Everything you do with Claude counts toward your plan's usage limits » ; Pro = « 1x » par 5 h et par semaine ; aucun chiffre absolu (FV) |
| 15 | Sécurité | Demande avant suppression définitive, sauf utilisation de l'ordinateur (FV) ; contrôles de sécurité automatisés en mode Auto (DÉ) ; risque d'injection de requêtes documenté (FV, 13364135) |
| 16 | Confidentialité | Dossiers restent sur l'ordinateur ; copie du seul fichier nécessaire envoyée au nuage (DÉ, 15520349) ; page sécurité : éviter d'exposer des documents financiers, approbation manuelle pour le sensible, pas de données sensibles dans les tâches planifiées (FV) |
| 17 | Entraînement | Suit le réglage « Help improve our AI models » ; « Opt-out » pour Pro (FV) ; si activé, conservation anonymisée jusqu'à 5 ans (FV, page de conservation du 1er juil. 2026) |
| 18 | Stockage | Sessions et fichiers liés au compte ; conversations supprimées effacées des serveurs sous 30 jours (FV) |
| 19 | Conformité | Rien de spécifique pour les offres grand public (NT) |
| 20 | Limites techniques | Pas d'« Add from GitHub », pas de branches de conversation, recherche n'inclut pas les anciennes tâches Cowork ; Dispatch en retrait (FV) |
| 21 | Limites opérationnelles | Claude Desktop doit être ouvert pour les fichiers locaux ; tâches planifiées incompatibles avec les comptes Finances personnelles (FV) |
| 22 | Risques | Erreurs de classement ; injection de requêtes via des fichiers ; actions irréversibles via l'utilisation de l'ordinateur |
| 23 | Apprentissage | Faible : langage naturel ; quelques réglages (mode d'approbation, dossier) |
| 24 | Intérêt | Très élevé pour l'abonné Pro |
| 25 | Verdict | **À TESTER** (dossier dédié, approbation manuelle pour le sensible, vérification systématique) |

## 2. Researcher dans Copilot (Microsoft, Microsoft 365 Premium)
| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | Agent Researcher, application Microsoft Copilot (Microsoft) |
| 2 | Nouveauté | Recherche en plusieurs étapes, rapport structuré avec sources citées ; Deep Research retiré, Researcher devient « the in-depth research experience » (FV, page d'aide mise à jour le 19 nov. 2026) |
| 3 | Date | Researcher pour les particuliers depuis le lancement de Premium, 1er oct. 2025 (FV) ; retrait de Deep Research : date précise NT (page mise à jour nov. 2026) (IN). Fonctionnalité antérieure à la fenêtre de 6 mois : présentée comme fonctionnalité de découverte, pas comme nouveauté |
| 4 | Problème résolu | Recherches longues et sourcées (règles, achats, formalités) |
| 5 | Cible | Abonnés Premium et Pro ; non disponible pour Personnel et Famille (FV, page d'aide et page des limites) |
| 6 | Cas concrets | Règles C E L I / R E E R 2027 ; chauffe-eau classique ou thermodynamique ; formalités d'un voyage au Japon |
| 7 | Avant / après | Dizaines d'onglets → un rapport sourcé à vérifier (HY) |
| 8 | Maturité | Disponible ; accueil (Home) « still rolling out » (FV) |
| 9 | Canada | Premium vendu au Canada (prix CAD officiels ; offre de mise à niveau listant le Canada) (FV). Aucune restriction régionale mentionnée sur la page Researcher (NT) |
| 10 | Plateformes | Application Microsoft Copilot (FV) ; autres plateformes NT |
| 11 | Intégrations | Rapport modifiable, partageable, point de départ d'une présentation ou d'un document (FV) ; fichiers et courriels : seulement mentionnés pour le cadre professionnel (FV) |
| 12 | Prix | Premium : 27,00 $ CA/mois ou 270,00 $ CA/an ; Personnel 11,50 $/115 $ ; Famille 14,50 $/145 $ ; mise à niveau 209 $ CA la 1re année pour abonnés actuels (hors essai) (FV, microsoft.com/en-ca). Écart Personnel → Premium : 155 $ CA/an (CA) |
| 13 | Essai | NT |
| 14 | Limites | « Extensive usage » pour Premium ; aucun chiffre ; limites variables (FV) |
| 15 | Sécurité | Cadre professionnel : respecte autorisations et conformité (DÉ). Grand public : NT |
| 16 | Confidentialité | Page dédiée « Copilot in Microsoft 365 apps for home: your data and privacy » non lue (NT) |
| 17 | Entraînement | NT |
| 18 | Stockage | NT |
| 19 | Conformité | NT (grand public) |
| 20 | Limites techniques | Traitement plus long ; langues prises en charge NT ; menus en anglais dans la page d'aide |
| 21 | Limites opérationnelles | Fonctions IA réservées au titulaire, non partageables (FV) |
| 22 | Risques | Sources datées ou étrangères ; chiffres comblés sans le dire |
| 23 | Apprentissage | Faible |
| 24 | Intérêt | Élevé pour les abonnés Premium |
| 25 | Verdict | **À TESTER** (abonnés Premium) ; pas à lui seul une raison de passer à Premium |

## Sources officielles consultées
- Anthropic, notes de version de Claude : https://support.claude.com/en/articles/12138966-release-notes
- Anthropic, Claude Cowork and chat are one Claude : https://support.claude.com/en/articles/16761823
- Anthropic, Use Claude Cowork on web, desktop and mobile : https://support.claude.com/en/articles/15520349
- Anthropic, Schedule recurring tasks in Claude Cowork : https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork
- Anthropic, Use Claude Cowork safely : https://support.claude.com/en/articles/13364135
- Anthropic, Supported Regions Policy : https://www.anthropic.com/legal/supported-regions
- Anthropic, tarifs : https://claude.com/pricing
- Anthropic, How long do you store my data? : https://privacy.claude.com/en/articles/10023548-how-long-do-you-store-my-data
- Microsoft, Get started with Researcher : https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-researcher-in-microsoft-365-copilot
- Microsoft, AI credits and limits for Microsoft 365 subscriptions : https://support.microsoft.com/en-us/office/ai-credits-and-limits-for-microsoft-365-personal-family-and-premium-68530f1a-4459-4d02-9818-8233c1f673b8
- Microsoft Canada, comparer les offres : https://www.microsoft.com/en-ca/microsoft-365/buy/compare-all-microsoft-365-products
- Microsoft Canada, mise à niveau vers Premium : https://www.microsoft.com/en-ca/microsoft-365/premium-upgrade
- Microsoft, Meet Microsoft 365 Premium (1er oct. 2025) : https://www.microsoft.com/en-us/copilot/blog/2025/10/01/meet-microsoft-365-premium-your-ai-and-productivity-powerhouse/
- Microsoft, Introducing the new Copilot with Home, Code and Autopilot (25 sept. 2026) : https://blogs.microsoft.com/blog/2026/09/25/introducing-the-new-copilot-with-home-code-and-autopilot/
- Repérage seulement : Releasebot (mises à jour Copilot, nov. 2026).
