# Productiv'IA (série relancée le 4 décembre 2026), épisode 4 : fiches d'analyse et sources

Recherche : 5 décembre 2026 (heure de l'Est), pages officielles lues le jour même (notes de version claude.com/changelog, pages 1 à 10 ; centre d'aide Anthropic ; pages Microsoft). Fenêtre d'antériorité : 5 juin 2026 → 5 décembre 2026. Ligne éditoriale du 4 décembre 2026 (PRODUCTION.md, section 0).
Étiquettes : **FV** fait vérifié (source officielle lue), **DÉ** déclaration de l'éditeur, **RI** résultat indépendant, **CA** calcul, **HY** hypothèse, **IN** incertitude, **NT** non trouvé dans les sources consultées.

Composition : 4 nouveautés Claude (Pro ou toutes offres) + 1 astuce Copilot (Personnel/Famille/Premium). Aucune nouveauté grand public Copilot de moins de 6 mois non déjà présentée (voir écartés).

## Candidats écartés
- Copilot, « What's New in Microsoft Copilot, November 2026 » (Tech Community, 24-30 nov. 2026) : Office dans l'application Copilot, Workspaces, Cowork Auto, Brand Kit, OneNote vers fichiers Office (Frontier) : aucune correspondance avec Personnel/Famille/Premium sur la page (FV) → non retenus. Copilot Code (préversion Windows Insiders, 4 déc. 2026) : programme Insider, offres NT → à revérifier.
- Claude Data / Dashboards (8 oct. et 10 nov. 2026) : exige un connecteur d'entrepôt de données ou CRM (FV) → peu utile en usage personnel.
- Claude Motion (8 oct. 2026) : Team et Enterprise seulement (FV).
- Partage de fils de projet par lien (13 nov. 2026, Pro et Max, bêta) : mineur ; piste.
- Connecteurs interactifs en plein écran (10 nov. 2026, toutes offres) : piste pour un prochain épisode.
- Mémoire entre discussion et Cowork, rubriques modifiables (25 août 2026, Free/Pro/Max/Ultra) : piste.
- Claude in Chrome, disponibilité générale (26 août 2026, offres payantes) : piste.
- Claude Meetings (12 nov. 2026, Team), Projects bêta (Team/Enterprise), contrôles d'organisation, API : offres organisation ou développeurs.
- ChatGPT Live Dictation (18 nov. 2026) : toujours candidate ; non retenue faute d'avoir relu la page officielle (help.openai.com bloqué par le proxy).

---

## 1. Connecter un compte Microsoft personnel à Claude (Anthropic, Free/Pro/Max/Ultra) — NOUVEAUTÉ

| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | Connecteur Microsoft 365, option « Personal account » (Anthropic) |
| 2 | Nouveauté | Comptes Outlook.com, Hotmail, Live, MSN : Outlook (courriel, calendrier) et OneDrive, sans administrateur (FV, changelog et article 15183774) |
| 3 | Date | 2 nov. 2026 (FV, changelog « Connect a personal Microsoft account to Claude ») |
| 4 | Problème résolu | Faire travailler Claude sur sa boîte et son calendrier personnels Microsoft |
| 5 | Cible | Free, Pro, Max, Ultra ; Team et Enterprise ne voient pas l'option (FV) |
| 6 | Cas concrets | Courriels de l'école transformés en événements de calendrier, avec approbation de chaque création |
| 7 | Avant / après | 20 min de copier-coller hebdomadaire → 5 min (HY) |
| 8 | Maturité | Disponibilité générale (FV) |
| 9 | Canada | Aucune restriction régionale sur la page (NT) ; Canada dans la politique des régions d'Anthropic (FV, ép. 1) |
| 10 | Plateformes | Choix « Personal account » sur le web ; ensuite iOS et Android (FV) |
| 11 | Intégrations | Outlook courriel et calendrier, OneDrive ; lecture : Word, Excel, PowerPoint (y compris anciens formats), PDF, fichiers texte ; pas OneNote (FV) |
| 12 | Prix | Inclus dès l'offre gratuite (FV) ; prix de Pro en CAD non vérifié (FV absence, claude.com/pricing, ép. 1) |
| 13 | Essai | Offre gratuite incluse (FV) |
| 14 | Limites | Outils d'écriture « subject to per-user limits », chiffres NT (FV/NT) |
| 15 | Sécurité | Demande avant d'envoyer, créer, modifier, déplacer ou supprimer, hors modes « Automatically approve » et « Skip all approvals » ; la vérification automatique « can miss risky actions » (FV) ; outils activables un par un (FV) ; en-tête « agent-initiated » sur les courriels envoyés ou rédigés (FV) |
| 16 | Confidentialité | Lecture et recherche sans demande (FV) ; à la déconnexion, l'autorisation reste active dans le compte Microsoft tant qu'on ne la retire pas (FV) |
| 17 | Entraînement | NT sur la page (réglages généraux du compte Claude) |
| 18 | Stockage | NT |
| 19 | Conformité | NT pour les comptes personnels |
| 20 | Limites techniques | Pas de SharePoint, Teams, résumés de réunions, règles, réponses automatiques, boîtes/calendriers partagés, recherche de disponibilités d'autrui ; pas de pièces jointes dans les outils d'écriture ; un seul compte Microsoft à la fois (FV) |
| 21 | Limites opérationnelles | Fichiers supprimés envoyés à la corbeille OneDrive (FV) |
| 22 | Risques | Mode d'approbation automatique ; dates mal interprétées ; invitations envoyées par erreur (HY) |
| 23 | Apprentissage | Faible |
| 24 | Intérêt | Élevé pour les utilisateurs d'Outlook.com/Hotmail |
| 25 | Verdict | **À TESTER** (commencer en lecture seule, couper l'envoi) |

Note : distinct de Claude pour Outlook (complément, ép. 2, À SURVEILLER pour Outlook.com) ; la question de compatibilité du complément reste ouverte (NT).

## 2. Claude Sheets (Anthropic, Pro/Max/Ultra/Team/Enterprise, bêta) — NOUVEAUTÉ

| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | Claude Sheets (Anthropic) |
| 2 | Nouveauté | Tableur intégré : onglets, formules inter-onglets, mise en forme conditionnelle, listes déroulantes, cases, graphiques ; édition à plusieurs avec Claude (FV, changelog et article 18324300) |
| 3 | Date | 10 nov. 2026 (FV) |
| 4 | Problème résolu | Construire un suivi ou un budget fonctionnel sans partir d'une feuille vide |
| 5 | Cible | Pro, Max, Ultra, Team (activé par défaut), Enterprise (désactivé par défaut) ; pas l'offre gratuite (FV) |
| 6 | Cas concrets | Budget de rénovation de salle de bain : comparaison de 3 soumissions, dépenses, tableau de bord (rappel : pas de conseil financier personnalisé) |
| 7 | Avant / après | Tableur abandonné → feuille prête en minutes (HY) |
| 8 | Maturité | Bêta (FV) |
| 9 | Canada | Aucune restriction mentionnée (NT) ; Canada pris en charge (FV, ép. 1) |
| 10 | Plateformes | Web, bureau, iOS, Android (FV) |
| 11 | Intégrations | Import CSV, Excel, Google Sheets, collage ; export .xlsx et CSV ; « Send to » (Airtable, Asana, monday.com, Smartsheet cités au changelog) (FV) |
| 12 | Prix | Inclus dans les offres payantes, aucun supplément mentionné ; Pro en CAD non vérifié (FV/NT) |
| 13 | Essai | NT |
| 14 | Limites | Compte dans les limites d'utilisation (FV) ; plus de 500 000 cellules remplies (FV) |
| 15 | Sécurité | Feuilles privées par défaut ; lien public : visible seulement par des personnes connectées à Claude, en lecture (FV) ; chaque modification de Claude encadrée ; Annuler et historique des versions (FV) |
| 16 | Confidentialité | Rien de spécifique (NT) |
| 17 | Entraînement | NT |
| 18 | Stockage | Feuilles enregistrées dans l'onglet Artefacts (FV) |
| 19 | Conformité | Pas disponible en configuration HIPAA ; non couvert par la rétention zéro (FV) |
| 20 | Limites techniques | Pas de macros, VBA, Power Query, DAX, mise en page d'impression, listes à choix multiples, export PDF ; pas de données en direct depuis les applications connectées (FV) |
| 21 | Limites opérationnelles | Plus de 250 fonctions ; formule décrite en mots (« Write this formula ») ; « Fix with Claude » (FV) |
| 22 | Risques | Montants avant/après taxes mélangés ; formule de total incomplète (HY) |
| 23 | Apprentissage | Faible |
| 24 | Intérêt | Élevé (budgets, suivis, tâches) |
| 25 | Verdict | **À TESTER** |

## 3. Claude Whiteboards (Anthropic, Pro/Max/Ultra/Team/Enterprise, bêta) — NOUVEAUTÉ

| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | Claude Whiteboards (Anthropic) |
| 2 | Nouveauté | Tableau blanc partagé : parler, taper ou dessiner ; Claude organise en schémas, étapes, groupes ; transforme en document ou présentation (FV, changelog et article 18324319) |
| 3 | Date | 10 nov. 2026 (FV) |
| 4 | Problème résolu | Passer d'idées en vrac à un plan ordonné |
| 5 | Cible | Pro, Max, Ultra, Team (activé), Enterprise (désactivé par défaut) ; pas Claude for Teachers (FV) |
| 6 | Cas concrets | Fête des 70 ans d'un parent : vrac dicté, ligne du temps, dépendances, « ce qui manque », plan en document |
| 7 | Avant / après | Liste désordonnée → vue d'ensemble puis plan (HY) |
| 8 | Maturité | Bêta (FV) |
| 9 | Canada | NT (aucune restriction mentionnée) ; dictée en français (suit la langue du navigateur) (FV) |
| 10 | Plateformes | Web, Claude Desktop, mobile (FV) |
| 11 | Intégrations | « Send to » Lucid, Miro, Zoho Vani ; export PNG ; images et vidéos ajoutables (FV) |
| 12 | Prix | Inclus dans les offres payantes ; Pro en CAD non vérifié |
| 13 | Essai | NT |
| 14 | Limites | Compte dans les limites d'utilisation (FV) |
| 15 | Sécurité | Partage par invitation courriel, y compris hors organisation (FV) |
| 16 | Confidentialité | NT |
| 17 | Entraînement | NT |
| 18 | Stockage | Onglet Artefacts (FV) |
| 19 | Conformité | Pas HIPAA ; non couvert par la rétention zéro (FV) |
| 20 | Limites techniques | N'utilise pas le contexte des applications connectées ; import d'un tableau depuis un fichier impossible (FV) |
| 21 | Limites opérationnelles | Suggestions de Claude ajoutées au tableau pour vérification (FV) |
| 22 | Risques | Ligne du temps à rebours irréaliste ; délais fournisseurs inventés (HY) |
| 23 | Apprentissage | Faible |
| 24 | Intérêt | Moyen en usage personnel ; conçu d'abord pour les équipes (HY) |
| 25 | Verdict | **À SURVEILLER** |

## 4. Claude pour Google Docs, Sheets et Slides (Anthropic, Pro/Max/Ultra/Team/Enterprise, bêta) — NOUVEAUTÉ

| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | Claude for Google Workspace (module complémentaire, Anthropic) |
| 2 | Nouveauté | Panneau latéral dans Docs, Sheets, Slides : lit le fichier ouvert et la sélection, modifie sur place (FV, changelog et article 16951679) |
| 3 | Date | 6 oct. 2026, bêta publique (FV) |
| 4 | Problème résolu | Éviter les copier-coller entre Claude et Google Docs |
| 5 | Cible | Pro, Max, Ultra, Team, Enterprise ; compte Google autorisé à installer des applications Marketplace (FV) |
| 6 | Cas concrets | Compte rendu d'une réunion de bénévoles : tableau responsable/action/date, « À confirmer » si absent, résumé |
| 7 | Avant / après | 30 min de mise au propre → 5 min (HY) |
| 8 | Maturité | Bêta (FV) |
| 9 | Canada | NT |
| 10 | Plateformes | Google Docs, Sheets, Slides (navigateur) (FV) |
| 11 | Intégrations | Connecteurs Claude dans le menu + ; pièces jointes (20 par message, 30 Mo par document, 10 Mo par image) ; recherche web désactivée par défaut (FV) |
| 12 | Prix | Inclus dans les offres payantes ; Pro en CAD non vérifié |
| 13 | Essai | NT |
| 14 | Limites | Opération limitée à 6 minutes par Google (FV) |
| 15 | Sécurité | « Ask before edits » par défaut ; approbation obligatoire pour image depuis une adresse web, lien, retrait d'accès ; ne peut ni partager ni changer le propriétaire ; texte caché signalé, conçu pour ne pas suivre les instructions d'un document (DÉ) |
| 16 | Confidentialité | Pas d'accès à Gmail, agenda, contacts ni aux autres types de fichiers Drive (FV) ; exception : permission Sheets pour graphiques natifs = lecture, modification, suppression de toute feuille accessible (FV) ; Pro/Max/Ultra régis par les conditions grand public (FV) |
| 17 | Entraînement | « Anthropic does not use this content to train its models » (DÉ) |
| 18 | Stockage | Entrées et sorties supprimées sous 30 jours sauf exceptions (DÉ) ; historique dans le navigateur, par fichier, non synchronisé (FV) ; pas de rétention zéro (FV) |
| 19 | Conformité | CMEK pour Enterprise ; ZDR non disponible (FV) |
| 20 | Limites techniques | Ne fonctionne pas sur des fichiers Word/Excel/PowerPoint ouverts dans Google : conversion nécessaire ; pas d'export PDF ; pas de Connected Sheets (FV) |
| 21 | Limites opérationnelles | Modifications enregistrées au nom de l'utilisateur dans l'historique des versions (FV) |
| 22 | Risques | Mode « Accept all edits » ; injection de consignes dans un document reçu (FV/HY) |
| 23 | Apprentissage | Faible |
| 24 | Intérêt | Élevé pour les utilisateurs de Google Docs |
| 25 | Verdict | **À TESTER** |

## ASTUCE : une lettre formelle avec Copilot dans Word (Microsoft, Personnel, Famille, Premium)
| Critère | Analyse |
|---|---|
| Offre | « In Word, ask Copilot to help you draft that formal letter, give you suggestions on tone » (FV, page « Copilot in Microsoft 365 Personal, Family, and Premium », mise à jour 18 nov. 2026) ; Personnel, Famille, Premium, Pro (FV) |
| Inclusion | « Productivity apps with Copilot built-in » inclus dans les trois offres (FV, page canadienne) ; utilisation « Higher than free » (Personnel, Famille), « Extensive » (Premium) (FV) |
| Réserve | Fonctions d'IA réservées au titulaire en Famille et Premium (FV, page canadienne) ; crédits d'IA (FV, FAQ) |
| Date | Fonction établie (pas une nouveauté) |
| Cas | Contester 99 $ CA de frais d'installation : faits datés, demande de crédit sous 15 jours, consigne « n'invente aucune loi » (montants et dates du cas : exemple fictif) |
| Prix / Canada | Personnel 11,50 $ CA/mois ou 115 $ CA/an ; Famille 14,50 $ CA/mois ou 145 $ CA/an ; Premium 27 $ CA/mois ou 270 $ CA/an (FV, microsoft.com/en-ca, 5 déc. 2026) |
| Langues | NT |
| Confidentialité | NT pour cette fonction (renvoi aux conditions générales Microsoft, FAQ) |
| Risques | Lois ou règlements inventés ; faits ajoutés ; ton agressif (HY) |
| Verdict | **À TESTER** |

## Sources
- Anthropic, Connect a personal Microsoft account to Claude (2 nov. 2026) : https://claude.com/changelog/microsoft-365-personal-accounts
- Anthropic, Connect to Microsoft 365 : https://support.claude.com/en/articles/15183774-connect-to-microsoft-365
- Anthropic, Claude Sheets is now available in beta (10 nov. 2026) : https://claude.com/changelog/claude-sheets-beta
- Anthropic, Get started with Claude Sheets : https://support.claude.com/en/articles/18324300-get-started-with-claude-sheets
- Anthropic, Claude Whiteboards is now available in beta (10 nov. 2026) : https://claude.com/changelog/claude-whiteboards-beta
- Anthropic, Get started with Claude Whiteboards : https://support.claude.com/en/articles/18324319-get-started-with-claude-whiteboards
- Anthropic, Claude now works inside Google Docs, Sheets, and Slides (6 oct. 2026) : https://claude.com/changelog/claude-for-google-workspace-beta
- Anthropic, Use Claude in Google Docs, Sheets, and Slides : https://support.claude.com/en/articles/16951679-use-claude-in-google-docs-sheets-and-slides
- Anthropic, Supported Regions Policy : https://www.anthropic.com/legal/supported-regions
- Microsoft, Copilot in Microsoft 365 Personal, Family, and Premium : https://support.microsoft.com/topic/35b88a54-fe01-49f5-8789-b74e239d8dc0
- Microsoft, FAQ Copilot dans les abonnements Microsoft 365 : https://support.microsoft.com/en-us/microsoft-365-copilot/frequently-asked-questions-about-copilot-in-microsoft-365-subscriptions
- Microsoft Canada, comparer les offres : https://www.microsoft.com/en-ca/microsoft-365/buy/compare-all-microsoft-365-products
- Microsoft Tech Community, What's New in Microsoft Copilot, November 2026 (repérage, écartés) : https://techcommunity.microsoft.com/blog/microsoft-copilot-blog/what%e2%80%99s-new-in-microsoft-copilot--november-2026/4576395
