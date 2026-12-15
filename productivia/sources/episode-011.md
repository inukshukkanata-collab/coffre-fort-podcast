# Productiv'IA (série relancée le 4 décembre 2026), épisode 11 : fiches d'analyse et sources

Recherche : 15 décembre 2026 (heure de l'Est), pages officielles lues le jour même (claude.com/changelog ; centre d'aide Anthropic ; claude.com/docs ; centre d'aide Microsoft ; microsoft.com/en-ca). Fenêtre d'antériorité : 15 juin 2026 → 15 décembre 2026. Ligne éditoriale du 4 décembre 2026 (PRODUCTION.md, section 0).
Étiquettes : **FV** fait vérifié (source officielle lue), **DÉ** déclaration de l'éditeur, **RI** résultat indépendant, **CA** calcul, **HY** hypothèse, **IN** incertitude, **NT** non trouvé dans les sources consultées.

Composition : 3 nouveautés Claude (widgets de l'écran d'accueil, 14 déc. 2026 ; déplacer une conversation dans un projet, 14 déc. 2026 ; fichier complet via le connecteur Microsoft 365, 11 déc. 2026) + 2 astuces (Claude Pro : Claude dans Excel ; Microsoft 365 Premium : modifier un document avec Copilot, ex-mode Agent). Aucune nouveauté grand public de Copilot incluse dans Premium, datée de moins de 6 mois et non traitée n'a été confirmée (voir écartés). Les cas pratiques (Nadia, Olivier, Martine, Karim, Élise) sont des exemples fictifs (HY).

## Candidats écartés
- Copilot « Skills » (page du 19 nov. 2026) et Brand Kits : réservés à « Microsoft Copilot (Premium) » par opposition à Copilot Chat (Basic), vocabulaire des licences professionnelles ; Microsoft 365 Personnel/Famille/Premium non mentionnés (NT) → exclus.
- Copilot Workspaces (remplace Notebooks), GPT-6.2 Sol, tableaux de bord SharePoint : comptes professionnels (repérage windowsmode.com) → exclus.
- Claude, semaine du 9 au 14 déc. 2026 : routeur de modèles (Enterprise), étiquettes de coûts (Enterprise), API Plugins (Enterprise), Accueil des réglages d'organisation (Team), SharePoint/OneNote sur 3P (organisations), fournisseurs AWS/Google (3P), clés de chiffrement (CMEK), outils asynchrones (développeurs), invitations d'artefacts (mineur), retrait de Dispatch (dépréciation), terminal VS Code (développeurs) (FV, claude.com/changelog) → exclus.
- Claude Design intégré (entrée du 14 déc. 2026) : déjà traité épisode 3.
- Conservation personnalisée des tâches planifiées de Cowork (8 déc. 2026) : réglage d'organisation selon le titre (IN) → non retenu.

---

## 1. Widgets de l'écran d'accueil créés par Claude (Anthropic) — NOUVEAUTÉ

| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | « Ask Claude for a Home Screen widget », Anthropic (FV) |
| 2 | Nouveauté | Demander à Claude, dans une conversation, un widget personnel pour l'écran d'accueil ; données saisies, connecteur, site web, position (iOS), question à Claude, tâche planifiée (FV) |
| 3 | Date | 14 décembre 2026, bêta (FV, claude.com/changelog/home-screen-widgets-from-claude) |
| 4 | Problème résolu | Voir une information utile sans ouvrir d'application (DÉ/HY) |
| 5 | Cible | Abonnés Pro, Max, Ultra sur téléphone ou tablette (FV) |
| 6 | Cas concrets | Trois prochains événements de Google Agenda ; compteur d'eau ; liste de courses (HY ; exemple « water tracker » FV) |
| 7 | Avant / après | Ouvrir l'agenda dix fois → coup d'œil à l'écran d'accueil (HY) |
| 8 | Maturité | Bêta (FV) |
| 9 | Canada | Aucune restriction de pays sur les pages consultées (NT) ; Claude Pro offert au Canada (FV, épisodes précédents) |
| 10 | Plateformes | iPhone/iPad iOS/iPadOS 26.4+ (très grande taille : iOS 27) ; Android 12+ avec WebView 140+ ; StandBy, CarPlay, écran verrouillé iPad pour les petits widgets (FV) |
| 11 | Intégrations | Une application connectée par widget ; Google Sheets accepté ; exclus : Claude Docs, Claude Data, la plupart des applications de finances, santé, forme physique (QuickBooks, Stripe, Strava) (FV) |
| 12 | Prix | Inclus dans Pro, Max, Ultra ; prix de Claude Pro en CAD non vérifié (NT) |
| 13 | Essai | Non (offre gratuite exclue) (FV) |
| 14 | Limites / quotas | Création, modification et chaque réponse comptent dans les limites ; 30 questions à Claude par jour, par appareil et par widget ; crédits si activés (FV) |
| 15 | Sécurité | Autorisation explicite (« Allow ») pour connecteur, position, Claude, site ; actions Android avec double appui ; contrôles de sécurité sur le contenu sortant (FV) |
| 16 | Confidentialité | Données saisies stockées seulement sur l'appareil, pas synchronisées ni sauvegardées ; consigne de ne pas afficher mots de passe ni numéros bancaires, mais le texte d'un connecteur peut en contenir ; iOS : valeurs masquées sur appareil verrouillé seulement si les widgets de l'écran verrouillé sont désactivés (FV) |
| 17 | Entraînement | Non précisé sur les pages des widgets (NT) ; requêtes conservées selon les pratiques de conservation (FV) |
| 18 | Stockage | Local pour les données saisies ; position arrondie à environ 1 km par défaut sur iOS (FV) |
| 19 | Conformité | Non trouvé (NT) |
| 20 | Limites techniques | Rafraîchissement décidé par le système (15 à 60 min pour un widget souvent vu) ; mise à jour interrompue après environ 7 jours sans ouvrir l'application ; pas de position sur Android ; pas en conversation incognito ; widgets non partageables (Android) (FV) |
| 21 | Limites opérationnelles | Retirer de l'écran ne supprime pas ; la tâche planifiée continue même après désinstallation (FV) |
| 22 | Risques | Informations sensibles visibles sur l'écran ; tâches planifiées oubliées qui consomment le quota (HY) |
| 23 | Apprentissage | Faible : décrire en une phrase (HY) |
| 24 | Intérêt | Élevé pour l'agenda et les listes (HY) |
| 25 | Verdict | **À TESTER** (commencer sans connecteur) |

Sources : https://claude.com/changelog/home-screen-widgets-from-claude ; https://support.claude.com/en/articles/18999074 (iPhone, iPad) ; https://support.claude.com/en/articles/18999073 (Android).

## 2. Déplacer une conversation dans un projet (Anthropic) — NOUVEAUTÉ

| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | « Move chats into projects », Anthropic (FV) |
| 2 | Nouveauté | Déplacer ses propres conversations dans un projet privé via le menu d'options, « Move to project » (FV) |
| 3 | Date | 14 décembre 2026, bêta, en déploiement (FV) |
| 4 | Problème résolu | Conversations importantes commencées hors projet (DÉ/HY) |
| 5 | Cible | Comptes individuels Pro, Max, Ultra (FV) |
| 6 | Cas concrets | Regrouper les conversations d'une rénovation, puis liste des décisions et questions ouvertes (HY) |
| 7 | Avant / après | Historique éparpillé → dossier par sujet (HY) |
| 8 | Maturité | Bêta, exige la nouvelle version des projets (FV) |
| 9 | Canada | Aucune restriction mentionnée (NT) |
| 10 | Plateformes | Non précisé (NT) |
| 11 | Intégrations | Projets (instructions et fichiers) (FV, rôle des projets) |
| 12 | Prix | Inclus ; prix CAD de Pro non vérifié (NT) |
| 13 | Essai | Non (NT) |
| 14 | Limites / quotas | Non précisé (NT) |
| 15 | Sécurité | Information de sécurité non trouvée dans les sources publiques consultées (NT) |
| 16 | Confidentialité | Projets privés seulement selon l'entrée (FV) ; prudence avant tout partage ultérieur (HY) |
| 17 | Entraînement | Non précisé sur la page (NT) |
| 18 | Stockage | Non précisé (NT) |
| 19 | Conformité | Non trouvé (NT) |
| 20 | Limites techniques | Déplacement irréversible (FV) |
| 21 | Limites opérationnelles | Déploiement progressif : l'option peut ne pas apparaître (FV) |
| 22 | Risques | Erreur de projet impossible à annuler (CA/HY) |
| 23 | Apprentissage | Nul (HY) |
| 24 | Intérêt | Moyen à élevé pour les gros utilisateurs (HY) |
| 25 | Verdict | **À TESTER** |

Source : https://claude.com/changelog/move-chats-into-projects

## 3. Fichier complet via le connecteur Microsoft 365 (Anthropic) — NOUVEAUTÉ

| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | « Request full Microsoft 365 files », Anthropic (FV) |
| 2 | Nouveauté | Claude peut demander le fichier complet au connecteur, pas seulement le texte extrait ; il travaille sur une copie enregistrée dans la session (FV) |
| 3 | Date | 11 décembre 2026, « Generally available » (FV) |
| 4 | Problème résolu | Perte de mise en forme et de structure (HY) |
| 5 | Cible | Pro, Max, Ultra (déploiement) et organisations admissibles Team/Enterprise (FV) |
| 6 | Cas concrets | Adapter un C V Word dans OneDrive personnel dans un nouveau fichier (HY) |
| 7 | Avant / après | Copier-coller et remise en page → copie de travail structurée (HY) |
| 8 | Maturité | Disponible, en déploiement (FV) |
| 9 | Canada | Aucune restriction mentionnée (NT) |
| 10 | Plateformes | Applications de Claude capables d'enregistrer des fichiers (FV) |
| 11 | Intégrations | Connecteur Microsoft 365 ; comptes personnels Outlook.com/Hotmail/Live/MSN sur Free, Pro, Max, Ultra (FV, article 15183774) ; formats Word, Excel, PowerPoint (y compris anciens), PDF, texte ; OneNote non (FV) |
| 12 | Prix | Inclus ; prix CAD de Pro non vérifié (NT) |
| 13 | Essai | Connecteur offert dès Free (FV) ; fichier complet : Pro et plus (FV) |
| 14 | Limites / quotas | Taille maximale non trouvée (NT) |
| 15 | Sécurité | Claude n'accède qu'aux données visibles par l'utilisateur ; accès sur demande ou tâche planifiée (FV) |
| 16 | Confidentialité | Comptes personnels : la permission reste active côté Microsoft jusqu'à son retrait (FV) |
| 17 | Entraînement | Non précisé sur les pages consultées (NT) |
| 18 | Stockage | Copie dans la session ; durée de conservation non trouvée (NT) |
| 19 | Conformité | Non trouvé (NT) |
| 20 | Limites techniques | Comptes personnels non nommés dans l'entrée de la nouveauté (IN) |
| 21 | Limites opérationnelles | Déploiement progressif (FV) |
| 22 | Risques | Embellissement d'un C V ; écrasement de l'original (HY) |
| 23 | Apprentissage | Faible (HY) |
| 24 | Intérêt | Moyen (HY) |
| 25 | Verdict | **À SURVEILLER** (essayer avec des documents sans importance) |

Sources : https://claude.com/changelog/request-full-microsoft-365-files ; https://support.claude.com/en/articles/15183774

## 4. Claude dans Excel (Anthropic) — ASTUCE (Claude Pro)

| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | Claude in Excel (complément « Claude for Microsoft 365 »), Anthropic (FV) |
| 2 | Astuce | Bâtir un onglet de calendrier d'entretien et d'échéances de garantie à partir de deux onglets existants, « À préciser » au lieu de deviner (HY) |
| 3 | Date | Pas une nouveauté ; date de lancement non indiquée sur la page (NT) |
| 4 | Problème résolu | Notes d'entretien en vrac, garanties oubliées (HY) |
| 5 | Cible | Pro, Max, Team, Enterprise, disponibilité générale (FV) |
| 6 | Cas concrets | Calendrier 2027, liste déroulante Fait, mise en forme conditionnelle des garanties (HY ; fonctions FV) |
| 7 | Avant / après | Notes → calendrier avec alertes (HY) |
| 8 | Maturité | Disponibilité générale (FV) ; perte d'historique signalée après des mises à jour Windows de sept.-oct. 2026 (FV) |
| 9 | Canada | Aucune restriction mentionnée (NT) |
| 10 | Plateformes | Excel web ; Windows avec abonnement Microsoft 365 (build 16.0.13127.20296+) ; Mac 16.46+ ; pas iPad, Android, Excel 2016/2019 perpétuel (FV) |
| 11 | Intégrations | Connecteurs financiers professionnels (S&P, LSEG, Daloopa) non pertinents ici (FV) |
| 12 | Prix | Inclus dans Pro ; prix CAD non vérifié (NT) |
| 13 | Essai | Non (NT) |
| 14 | Limites / quotas | Tables de données, macros et VBA non pris en charge (FV) |
| 15 | Sécurité | Avertissement avant d'écraser ; injections possibles dans des fichiers externes, n'utiliser que des classeurs de confiance (FV) |
| 16 | Confidentialité | Contenu lu envoyé à Anthropic ; entrées et sorties supprimées sous 30 jours, avec exceptions (FV) |
| 17 | Entraînement | Non précisé sur la page (NT) |
| 18 | Stockage | Historique local dans le navigateur (IndexedDB), non synchronisé (FV) |
| 19 | Conformité | Ne reprend pas les règles de conservation d'organisation (FV, sans objet pour un particulier) |
| 20 | Limites techniques | Voir 10 et 14 (FV) |
| 21 | Limites opérationnelles | Non recommandé sans relecture humaine pour les calculs critiques (FV) |
| 22 | Risques | Fréquences d'entretien génériques inventées (HY) |
| 23 | Apprentissage | Faible (HY) |
| 24 | Intérêt | Élevé pour les utilisateurs d'Excel (HY) |
| 25 | Verdict | **À TESTER** |

Calcul de vérification (CA) : achat mars 2023 + garantie 5 ans = mars 2028, donc hors 2027.
Source : https://claude.com/docs/office-agents/excel (redirigé depuis support.claude.com/en/articles/12650343)

## 5. Modifier un document avec Copilot (Microsoft) — ASTUCE (Microsoft 365 Premium)

| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | « Edit with Copilot » / « Editing with Copilot », Microsoft (FV) |
| 2 | Astuce | Faire réorganiser sur place des notes en vrac en guide de garde de la maison, sans rien inventer, ambiguïtés surlignées (HY) |
| 3 | Date | Pas une nouveauté : anciennement « Agent Mode » (FV, page Premium) ; page d'aide datée du 8-9 sept. 2026, date de lancement non publiée (FV/NT) |
| 4 | Problème résolu | Réorganiser un document sans copier-coller (DÉ) |
| 5 | Cible | Microsoft 365 Personnel, Famille, Premium (et Pro) (FV, page d'aide) |
| 6 | Cas concrets | Guide de la maison pour une voisine (HY) |
| 7 | Avant / après | Trois pages de notes → guide d'une page et demie (HY) |
| 8 | Maturité | Disponible (FV) |
| 9 | Canada | Premium vendu au Canada (FV) |
| 10 | Plateformes | Word, Excel, PowerPoint ; outil « Edit with Copilot » via Outils dans la zone de saisie (FV) |
| 11 | Intégrations | Applications Office (FV) |
| 12 | Prix | Premium 27 $ CA/mois ou 270 $ CA/an (FV, microsoft.com/en-ca/microsoft-365/premium) |
| 13 | Essai | Essai Microsoft 365 mentionné (FV, page Excel) |
| 14 | Limites / quotas | Non précisé (NT) |
| 15 | Sécurité | Information de sécurité non trouvée dans les sources publiques consultées (NT) |
| 16 | Confidentialité | Non précisé sur les pages lues (NT) ; conseil : codes hors du fichier (HY) |
| 17 | Entraînement | Non précisé sur les pages lues (NT) |
| 18 | Stockage | Excel : enregistrement automatique, donc OneDrive, requis (FV) ; Word : non précisé (NT) |
| 19 | Conformité | Non trouvé (NT) |
| 20 | Limites techniques | Annulation et langues non précisées (NT) |
| 21 | Limites opérationnelles | Copie de l'original recommandée (HY) |
| 22 | Risques | Consigne supprimée ou inventée ; données sensibles dans un fichier partagé (HY) |
| 23 | Apprentissage | Faible (HY) |
| 24 | Intérêt | Élevé pour les abonnés Premium (HY) |
| 25 | Verdict | **À TESTER** |

Sources : https://support.microsoft.com/topic/6d043333-6eeb-49d8-a80c-681d29ab7c04 ; https://www.microsoft.com/en-ca/microsoft-365/premium ; https://support.microsoft.com/office/agent-mode-in-excel-a2fd6fe4-97ac-416b-b89a-22f4d1357c7a
