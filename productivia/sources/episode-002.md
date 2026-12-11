# Productiv'IA (série relancée le 4 décembre 2026), épisode 2 : fiches d'analyse et sources

Recherche : fiches établies du 2 au 4 décembre 2026 sur les pages officielles, revérifiées le 4 décembre 2026 (heure de l'Est) pour la relance. Fenêtre d'antériorité : 4 juin 2026 → 4 décembre 2026. Ligne éditoriale du 4 décembre 2026 (PRODUCTION.md, section 0).
Étiquettes : **FV** fait vérifié (source officielle lue), **DÉ** déclaration de l'éditeur, **RI** résultat indépendant, **CA** calcul, **HY** hypothèse, **IN** incertitude, **NT** non trouvé dans les sources consultées.

Composition : 2 nouveautés Claude Pro + 1 nouveauté ChatGPT (sans équivalent) + 2 astuces Copilot (Premium ; Personnel/Famille/Premium).

## Candidats écartés (pour la relance)
- Claude Duet (préversion de recherche, 21 oct. 2026) : réservé aux abonnés Pro et Max des États-Unis selon la presse de repérage → indisponible au Canada, non retenu.
- Claude Personal Finance : banques américaines seulement (FV) ; contraire à l'esprit de l'émission.
- Claude Meetings, Projects bêta Team/Enterprise, contrôles d'organisation (changelog nov.-déc. 2026) : offres organisation.
- ChatGPT (notes de version lues le 4 déc. 2026 dans le navigateur) : Tax Checkup (3 déc.), Wallet, recherche de films et d'événements, Health : États-Unis seulement (FV). Dots : Plus « in supported regions », liste non vérifiée (IN). Space (20 nov., Plus, mondial) : équivalent dans les artefacts de Claude. Live Dictation (18 nov., toutes offres, mondial) : candidate pour un prochain épisode.
- Copilot : nouveautés oct.-nov. 2026 (Office dans l'application Copilot, Workspaces, Autopilot) visant les comptes professionnels (FV, Tech Community) ; aperçus audio OneDrive en anglais seulement (FV).
- Perplexity Computer dans Pro (25 nov. 2026) : équivalent Cowork chez Claude et Microsoft ; pays non indiqués (NT).

---

## 1. Claude pour Outlook, disponibilité générale (Anthropic, Claude Pro) — NOUVEAUTÉ

| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | Claude for Outlook (complément Outlook, Anthropic) |
| 2 | Nouveauté | Sortie de la bêta publique ; boîte de réception et agenda (FV) |
| 3 | Date | 17 nov. 2026 (FV, journal des modifications « out of public beta ») ; début de la bêta NT |
| 4 | Problème résolu | Tri, résumé de fils avec citations, brouillons dans son style, créneaux, lecture des pièces jointes .docx/.xlsx (FV, documentation) |
| 5 | Cible | « all paid plans » ; documentation : Pro, Max, Team, Enterprise (FV). Texte orienté professionnels (FV) |
| 6 | Cas concrets | Organiser le souper de fin d’année (résumé cité, créneaux, brouillon non envoyé) ; tri du lundi matin |
| 7 | Avant / après | Relecture d'un fil de 40 courriels → résumé cité (HY) |
| 8 | Maturité | Disponibilité générale (journal) ; la documentation porte encore la mention « currently in beta » (FV, IN sur la mise à jour de la page) |
| 9 | Canada | Aucune restriction régionale mentionnée (NT) |
| 10 | Plateformes | Outlook web ; nouvel et ancien Outlook Windows et Outlook Mac avec abonnement Microsoft 365 ; pas iOS ni Android ; pas Outlook 2016/2019 perpétuels ni Exchange sur site (FV) |
| 11 | Intégrations | Microsoft Graph ; contexte partagé avec Claude pour Excel, PowerPoint, Word (FV) |
| 12 | Prix | Inclus dans les offres payantes ; Pro 20 $/mois, devise non précisée, CAD non vérifié |
| 13 | Essai | NT |
| 14 | Limites | PDF joints non lus directement (FV) ; perte d'historique signalée sur Windows après les mises à jour Microsoft 365 de sept.-oct. 2026 (FV) |
| 15 | Sécurité | N'envoie jamais seul, pas de permission Mail.Send, brouillons non envoyés (FV) ; avertissement sur l'injection d'instructions dans les courriels (FV) |
| 16 | Confidentialité | Jeton Graph reste dans le navigateur, jamais envoyé à Anthropic (DÉ) ; contenu lu envoyé à api.anthropic.com (FV) ; pas de copie ni d'index de la boîte côté serveur (DÉ) |
| 17 | Entraînement | NT |
| 18 | Stockage | Entrées et sorties supprimées sous 30 jours, sauf exceptions (DÉ) ; historique local (IndexedDB) dans le navigateur (FV) |
| 19 | Conformité | Pro, Max, Team : pas d'export d'audit (FV) |
| 20 | Limites techniques | Boîte sur Exchange Online via Microsoft 365 obligatoire (FV) ; comptes personnels Outlook.com/Hotmail non mentionnés (NT → IN) |
| 21 | Limites opérationnelles | Consentement administrateur pour les organisations (FV) |
| 22 | Risques | Injection d'instructions ; destinataires erronés (FV, recommandations de la documentation) |
| 23 | Apprentissage | Faible (HY) |
| 24 | Intérêt | Élevé pour une boîte Microsoft 365 ; incertain pour les comptes personnels |
| 25 | Verdict | **À TESTER** (boîte Microsoft 365 / Exchange Online) ; **À SURVEILLER** (comptes personnels Outlook.com) |

## 2. Envoyer des fichiers vers les applications connectées et en récupérer (Anthropic, Claude Pro, bêta) — NOUVEAUTÉ

| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | « Send files to connected apps and save files from them (beta) » (Anthropic) |
| 2 | Nouveauté | Claude envoie un fichier (joint ou créé par lui) vers une application connectée et enregistre un fichier proposé par l'application (FV, article 18534325) |
| 3 | Date | 24 nov. 2026 (FV, notes de version) |
| 4 | Problème résolu | Le « dernier kilomètre » : télécharger, renommer, déposer un fichier au bon endroit |
| 5 | Cible | Pro, Max, Ultra (déploiement progressif) ; Team/Enterprise si activé par le propriétaire ; Free « will follow » (FV) |
| 6 | Cas concrets | Récapitulatif d’impôts envoyé dans le dossier du stockage sous un nouveau nom ; récupération du classeur Budget pour analyse |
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

## ChatGPT : modules iCloud Mail et agenda iCloud (OpenAI) — NOUVEAUTÉ hors Claude/Copilot
Justification (règle « pas d'équivalent ») : aucun connecteur iCloud signé Anthropic trouvé dans la documentation de Claude (seulement des connecteurs tiers d'applications de courriel/agenda et des demandes de fonctionnalité) ; aucune prise en charge d'iCloud trouvée pour Copilot Cowork, qui travaille avec Outlook et OneDrive (IN, absence dans les pages consultées).
| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | iCloud Mail and Calendar plugins in ChatGPT (OpenAI) |
| 2 | Nouveauté | « find emails, catch up on your inbox, check your schedule, and update calendar events » (FV, notes de version) |
| 3 | Date | 27 oct. 2026 (FV) |
| 4 | Problème résolu | Courriel et agenda Apple sans équivalent chez Claude Pro / Copilot Premium |
| 5 | Cible | « Available to all ChatGPT plans » (FV) |
| 6 | Cas concrets | Itinéraire du voyage des fêtes à partir des confirmations iCloud ; conflits d'agenda de décembre |
| 7 | Avant / après | 3 courriels à retrouver + 5 événements à saisir → itinéraire vérifié en 5 min (HY) |
| 8 | Maturité | Lancement (FV) ; Contacts et Reminders autonomes « outside this launch » (FV) |
| 9 | Canada | Aucune restriction régionale mentionnée (NT) |
| 10 | Plateformes | Web, application de bureau, iOS (FV) |
| 11 | Intégrations | Deux connexions séparées (Mail, Calendar), recherche de contacts en lecture seule (FV) |
| 12 | Prix | Inclus dans toutes les offres, dont la gratuite (FV) ; prix CAD des offres payantes non vérifié |
| 13 | Essai | Sans objet (offre gratuite) |
| 14 | Limites | Rappels et Contacts autonomes non inclus (FV) |
| 15 | Sécurité | Mot de passe pour application Apple, jamais le mot de passe principal, jamais collé dans la conversation (FV) ; approbation possible avant lecture ou action (FV) |
| 16 | Confidentialité | Contenu lu envoyé à OpenAI (HY raisonnable) ; déconnexion ne supprime pas conversations, fichiers ni mémoire (FV) |
| 17 | Entraînement | Règle propre à iCloud NT ; réglages de données du compte (HY) |
| 18 | Stockage | Voir « Chat and file retention » (non lu, NT) |
| 19 | Conformité | NT |
| 20 | Limites techniques | Reconnexion nécessaire si le mot de passe Apple change (FV) |
| 21 | Limites opérationnelles | Déconnecter ne révoque pas le mot de passe chez Apple (FV) |
| 22 | Risques | Erreur de fuseau horaire dans les événements créés (HY) ; agendas non connectés invisibles (HY) |
| 23 | Apprentissage | Faible ; création d'un mot de passe pour application (HY) |
| 24 | Intérêt | Élevé pour les utilisateurs d'iCloud (HY) |
| 25 | Verdict | **À TESTER** (utilisateurs d'iCloud, mot de passe pour application dédié) |

## 4. ASTUCE : Analyst pour analyser un relevé bancaire CSV (Microsoft, Microsoft 365 Premium)

| Critère | Analyse |
|---|---|
| Offre | Analyst « Not available » dans Personnel et Famille, « Extensive usage » dans Premium (FV, page « How AI usage works across Microsoft 365 subscriptions for individuals », mise à jour déc. 2026) |
| Date | Inclus dans Premium depuis le lancement de l'offre, 1er oct. 2025 (FV, ép. 1) → astuce, pas une nouveauté |
| Mode d'emploi | Copilot > Accueil > Insights > Analyser des données ; bouton + pour joindre (appareil ou OneDrive) (FV, « Use Analyst for deep data analysis ») |
| Capacités | « calculate statistics, identify trends, and show outliers », graphiques et tableaux (FV) |
| Cas | Trois mois de transactions CSV téléchargées à la main (sans connexion bancaire) : catégories, récurrents, hausses silencieuses |
| Prix / Canada | Premium 27 $ CA par mois (FV, page canadienne, ép. 1) |
| Confidentialité | Section dédiée NT ; fichier envoyé à Microsoft pour l'analyse (HY raisonnable) |
| Limites | Taille et nombre de lignes NT ; la page d'aide ne mentionne pas explicitement les comptes personnels (NT) |
| Risques | Virements internes comptés comme dépenses (HY) ; pas un conseil financier personnalisé |
| Verdict | **À TESTER** (abonnés Premium) |

## 5. ASTUCE : Copilot dans Outlook pour résumer un long fil et répondre (Microsoft, Personnel, Famille, Premium)

| Critère | Analyse |
|---|---|
| Offre | « quickly write great emails with the right tone and catch up on long email threads in Outlook » (FV, FAQ Copilot dans les abonnements Microsoft 365) ; résumé d'une discussion par courriel (FV, page « Copilot in Microsoft 365 Personal, Family, and Premium ») |
| Réserve | Fonctions d'IA de Word, Excel, PowerPoint, Outlook réservées au titulaire, non partageables en Famille et Premium (FV) |
| Date | Fonction établie (pas une nouveauté) |
| Cas | Fil de la copropriété sur la porte du garage : résumé, montants vérifiés, réponse relue avant envoi |
| Prix / Canada | Selon l'abonnement ; Premium 27 $ CA par mois (FV, ép. 1) |
| Confidentialité | NT pour cette fonction |
| Limites | Langues et versions d'Outlook NT ; utilisation comptée dans les limites d'IA (FV) |
| Verdict | **À TESTER** (titulaires d'un abonnement Personnel, Famille ou Premium) |

## Sources
- Anthropic, Claude for Outlook is now generally available : https://claude.com/changelog/claude-for-outlook-generally-available
- Anthropic, Use Claude for Outlook (documentation) : https://claude.com/docs/office-agents/outlook
- Anthropic, Send files to connected apps and save files from them : https://support.claude.com/en/articles/18534325
- Anthropic, Supported Regions Policy : https://www.anthropic.com/legal/supported-regions
- Anthropic, tarifs : https://claude.com/pricing
- OpenAI, ChatGPT release notes (27 oct. 2026, iCloud Mail and Calendar) : https://help.openai.com/en/articles/6825453-chatgpt-release-notes
- OpenAI, Connecting and managing app accounts in ChatGPT : https://help.openai.com/en/articles/20001494-connecting-and-managing-app-accounts-in-chatgpt
- Microsoft, Use Analyst for deep data analysis : https://support.microsoft.com/en-US/Microsoft-365-Copilot/use-analyst-for-deep-data-analysis
- Microsoft, AI credits and limits for Microsoft 365 subscriptions : https://support.microsoft.com/en-us/office/ai-credits-and-limits-for-microsoft-365-personal-family-and-premium-68530f1a-4459-4d02-9818-8233c1f673b8
- Microsoft, FAQ Copilot dans les abonnements Microsoft 365 : https://support.microsoft.com/en-us/microsoft-365-copilot/frequently-asked-questions-about-copilot-in-microsoft-365-subscriptions
- Microsoft, Copilot in Microsoft 365 Personal, Family, and Premium : https://support.microsoft.com/topic/35b88a54-fe01-49f5-8789-b74e239d8dc0
- Microsoft Canada, comparer les offres : https://www.microsoft.com/en-ca/microsoft-365/buy/compare-all-microsoft-365-products
