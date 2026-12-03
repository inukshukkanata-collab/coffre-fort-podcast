# Productiv'IA, épisode 2 : fiches d'analyse et sources

Recherche faite le 3 décembre 2026 (heure de l'Est). Fenêtre d'antériorité : 3 juin 2026 → 3 décembre 2026.
Étiquettes : **FV** fait vérifié (source officielle lue), **DÉ** déclaration de l'éditeur, **RI** résultat indépendant, **CA** calcul, **HY** hypothèse, **IN** incertitude, **NT** non trouvé dans les sources consultées.

## Candidats écartés
- Installer un artefact comme application (bêta, 24 nov. 2026, Mac et Windows) : offres non précisées dans les notes de version → à vérifier avant un prochain épisode.
- Claude pour Apple Watch (1er déc. 2026) : toutes offres, pas propre à Pro ; possible en complément plus tard.
- Modifier les brouillons de Claude sur place (12 juin 2026) et mémoire en entrées catégorisées (10 juil. 2026) : offres non précisées ; pistes.
- Récapitulatif mensuel (sorti de bêta le 24 nov. 2026, Free/Pro/Max/Ultra) : intérêt productivité modeste.
- Finances personnelles dans Claude (5 nov. 2026) : États-Unis seulement (FV).
- Claude Duet (préversion de recherche Pro et Max, 21 oct. 2026) : article de blogue non lu → piste.
- Analyst (Microsoft) : inclus dans Premium selon la page des limites (FV), mais les pages d'aide lues ne parlent que des comptes professionnels (connexion « work or school account ») → pas de mode d'emploi grand public ; disponible depuis le 1er oct. 2025 (hors fenêtre) → écarté pour cet épisode.
- « What's New in Microsoft Copilot, November 2026 » (Tech Community) : toutes les nouveautés visent les licences professionnelles Microsoft 365 Copilot → écartées.
- Code dans Copilot (préversion annoncée pour Premium et Pro « later this year », blogue du 25 sept. 2026) : statut actuel NT.
- Aucun outil tiers retenu : pas de nouveauté vérifiée sans équivalent dans Claude Pro ou Copilot Premium.

---

## 1. Envoyer des fichiers vers les applications connectées et en récupérer (Anthropic, offre Pro, bêta)
| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | « Send files to connected apps and save files from them (beta) » (Anthropic) |
| 2 | Nouveauté | Claude envoie un fichier (joint ou créé par lui) vers une application connectée et enregistre un fichier proposé par l'application (FV, article 18534325) |
| 3 | Date | 24 nov. 2026 (FV, notes de version) |
| 4 | Problème résolu | Le « dernier kilomètre » : télécharger, renommer, déposer un fichier au bon endroit |
| 5 | Cible | Pro, Max, Ultra (déploiement progressif) ; Team/Enterprise si activé par le propriétaire ; Free « will follow » (FV) |
| 6 | Cas concrets | Classeur des dépenses de la maison mis à jour depuis le stockage ; présentation d'association livrée dans un dossier partagé (un troisième cas, facture photographiée au garage, retiré de l'audio pour la durée) |
| 7 | Avant / après | 20 min de saisie mensuelle → ≈ 3 min de vérification (HY, estimation non mesurée) |
| 8 | Maturité | Bêta, déploiement progressif (FV) |
| 9 | Canada | Aucune restriction régionale sur la page (NT) ; Canada dans la politique des régions prises en charge d'Anthropic (FV, ép. 1) |
| 10 | Plateformes | Web, Claude Desktop, iOS, Android, Claude Code (FV) |
| 11 | Intégrations | Applications du répertoire officiel des connecteurs dont le développeur a ajouté la prise en charge des fichiers ; connecteurs personnalisés et serveurs M C P ajoutés soi-même exclus (FV). Liste des applications compatibles NT |
| 12 | Prix | Inclus dans Pro (aucun supplément mentionné) (FV absence) ; Pro : 20 $/mois mensuel, 17 $/mois annuel, devise non précisée, aucun prix CAD (FV, claude.com/pricing, ép. 1) → prix CAD non vérifié |
| 13 | Essai | NT |
| 14 | Limites | Conversation : 10 fichiers à la fois, 500 Mo au total, 400 Mo par fichier à l'envoi ; récupération : 10 fichiers, 500 Mo chacun ; pas de dossiers ; l'application peut imposer moins (FV) |
| 15 | Sécurité | Demande avant le premier envoi vers chaque application, même en mode Auto ou « Always allow » (FV) ; récupération selon la permission de l'outil (FV) ; avertissement d'injection : « A file from an app can contain text written to mislead Claude » (FV) |
| 16 | Confidentialité | Fichiers via les serveurs d'Anthropic ; copie temporaire chiffrée ; certaines images et vidéos gardées pour vérification de sécurité, en général supprimées sous deux semaines (DÉ) ; métadonnées des photos (lieu) possibles (FV) |
| 17 | Entraînement | Rien de spécifique sur la page (NT) ; réglage général « Help improve our AI models » (FV, ép. 1) |
| 18 | Stockage | Fichiers liés à la conversation, règles de conservation grand public ; supprimer la conversation ne supprime pas le fichier dans l'application (FV) |
| 19 | Conformité | Rien pour les offres grand public (NT) |
| 20 | Limites techniques | Pas en incognito ni dans les tâches planifiées ; certaines anciennes conversations incompatibles ; photo possiblement envoyée en copie réduite (FV). Comportement en cas d'écrasement NT |
| 21 | Limites opérationnelles | Sur téléphone, garder Claude ouvert et l'écran allumé pendant le téléversement ; en cas d'échec, vérifier l'application avant de réessayer (FV) |
| 22 | Risques | Écrasement non documenté ; dossier partagé visible immédiatement ; injection via fichiers récupérés |
| 23 | Apprentissage | Faible |
| 24 | Intérêt | Élevé pour l'abonné Pro qui range ses documents dans un service en ligne |
| 25 | Verdict | **À TESTER** (bêta ; nouveau nom de fichier plutôt qu'écrasement ; test sans risque d'abord) |

## 2. Copilot Cowork pour les comptes personnels (Microsoft, Microsoft 365 Premium, préversion)
| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | Microsoft Copilot Cowork for personal accounts (preview) (Microsoft) |
| 2 | Nouveauté | Mode de délégation : « You define the task and it runs end-to-end » (DÉ, blogue 25 sept. 2026) ; crée et modifie Word, Excel, PowerPoint, PDF ; rédige, répond, envoie des courriels, gère l'agenda ; gère OneDrive ; recherche ; synthèses quotidiennes ; demandes planifiées ; tâches dans le navigateur (FV, page « Get started with Cowork ») |
| 3 | Date | Date exacte d'ouverture aux particuliers NT. Pages d'aide « personal accounts » datées du 14 sept. 2026 (uses and stores) et du 9 nov. 2026 (get started) selon leurs métadonnées (IN) → dans la fenêtre de 6 mois |
| 4 | Problème résolu | Passer de la réponse à l'action : courriels, agenda, fichiers |
| 5 | Cible | « Cowork is a Premium or Pro feature in Preview » ; Personnel et Famille perdent l'accès (FV, page des changements de l'application Copilot, 1er déc. 2026) |
| 6 | Cas concrets | Synthèse du matin planifiée (courriels et agenda) ; organisation du souper des fêtes (dates, invitation, classeur Excel) ; comparaison de forfaits cellulaires (retiré de l'audio pour la durée) |
| 7 | Avant / après | 10 min de tri matinal → 2 min de lecture (HY) |
| 8 | Maturité | Préversion, « prerelease product that may be substantially modified » (FV) ; accueil encore en déploiement (FV) ; navigateur distant « coming soon » (FV) |
| 9 | Canada | « Currently only available in the US and Canada. Availability varies by platform and device. » (FV, page AI credits and limits) |
| 10 | Plateformes | Navigateur (m365.cloud.microsoft), application de bureau Microsoft Copilot, application mobile Cowork (FV) ; Windows/Mac non distingués (NT) |
| 11 | Intégrations | OneDrive, courriel et agenda via connecteurs ; Edge local pour les tâches web (FV) |
| 12 | Prix | Premium : 27,00 $ CA/mois ou 270,00 $ CA/an (FV, microsoft.com/en-ca, ép. 1) |
| 13 | Essai | NT |
| 14 | Limites | Premium « Limited usage », Pro « Highest usage », aucun chiffre ; limites variables (FV) |
| 15 | Sécurité | « You review and approve sensitive actions before it happens » (DÉ) ; liste des actions sensibles non précisée (IN) ; risque : « may be deceived by malicious hidden instructions » ; « You are responsible for actions Copilot takes on your behalf » (FV) |
| 16 | Confidentialité | Accès aux services connectés « only as needed », pas de stockage indépendant (DÉ) ; ne pas donner accès à des données personnelles confidentielles ou sensibles (FV) |
| 17 | Entraînement | Captures d'écran « not used for training » (DÉ) ; données d'interaction pour fins limitées ; révision automatisée et humaine possible (FV) ; déclaration générale sur l'entraînement pour Cowork NT |
| 18 | Stockage | Demandes et réponses conservées ; journaux, captures et résultats conservés « for limited periods », sans durée (FV) ; lieu NT |
| 19 | Conformité | NT (grand public) |
| 20 | Limites techniques | Pas d'accès aux fichiers locaux ; ne peut pas supprimer de fichiers ni de dossiers dans OneDrive (FV) |
| 21 | Limites opérationnelles | Migration de Copilot Tasks : tâches planifiées déplacées désactivées par défaut ; se connecter à la nouvelle application avant le 31 déc. 2026 pour conserver les conversations admissibles (FV) ; fonctions IA réservées au titulaire (FV) |
| 22 | Risques | Mauvais destinataire ; courriel d'hameçonnage avec instructions cachées ; formulaires remplis sur le web |
| 23 | Apprentissage | Faible à moyen |
| 24 | Intérêt | Élevé pour les abonnés Premium |
| 25 | Verdict | **À TESTER** (abonnés Premium) : commencer par OneDrive et documents, puis agenda ; envoi de courriels plus tard |

## Sources officielles consultées
- Anthropic, notes de version de Claude : https://support.claude.com/en/articles/12138966-release-notes
- Anthropic, Send files to connected apps and save files from them : https://support.claude.com/en/articles/18534325
- Anthropic, Supported Regions Policy : https://www.anthropic.com/legal/supported-regions
- Anthropic, tarifs : https://claude.com/pricing
- Microsoft, Get started with Microsoft Copilot Cowork for personal accounts (preview) : https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-cowork
- Microsoft, What Microsoft Copilot Cowork uses and stores (Preview) : https://support.microsoft.com/en-us/microsoft-365-copilot/cowork-uses-stores
- Microsoft, Copilot App Updates for Personal, Work, and School Accounts : https://support.microsoft.com/en-us/microsoft-365-copilot/learning/changes-microsoft-copilot-app
- Microsoft, AI credits and limits for Microsoft 365 subscriptions : https://support.microsoft.com/en-us/office/ai-credits-and-limits-for-microsoft-365-personal-family-and-premium-68530f1a-4459-4d02-9818-8233c1f673b8
- Microsoft Canada, comparer les offres : https://www.microsoft.com/en-ca/microsoft-365/buy/compare-all-microsoft-365-products
- Microsoft, Introducing the new Copilot with Home, Code and Autopilot (25 sept. 2026) : https://blogs.microsoft.com/blog/2026/09/25/introducing-the-new-copilot-with-home-code-and-autopilot/
- Lus pour écarter : Microsoft, Get started with Analyst (https://support.microsoft.com/Microsoft-365-Copilot/get-started-with-analyst-in-microsoft-365-copilot) ; Microsoft Tech Community, What's New in Microsoft Copilot, November 2026 (https://techcommunity.microsoft.com/blog/microsoft-copilot-blog/what%E2%80%99s-new-in-microsoft-copilot--november-2026/4576395).
