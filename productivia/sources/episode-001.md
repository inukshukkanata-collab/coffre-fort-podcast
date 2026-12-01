# Productiv'IA, épisode 1 : fiches d'analyse et sources

Recherche faite le 1er décembre 2026 (vers 3 h UTC, soit le 30 novembre au soir, heure de l'Est).
Étiquettes : **FV** fait vérifié (source officielle lue), **DÉ** déclaration de l'éditeur, **RI** résultat indépendant, **CA** calcul, **HY** hypothèse, **IN** incertitude, **NT** non trouvé.

Fenêtre : dernières 24 h, puis 7 jours ; Claude Whiteboards et Sheets (10 nov.) retenus au titre de l'exception des 30 jours (premier épisode, nouveauté non traitée).

## Candidats écartés
- ChatGPT : fusion des compteurs d'usage Chat et Work (rapportée par TechCrunch le 25 nov.) : changement de quotas, pas un nouvel outil ; notes de version officielles d'OpenAI non lisibles au moment de la recherche.
- Microsoft 365 Copilot : agents personnalisés dans Outlook web (notes de version du 17 nov.) : orienté entreprise et développeurs.
- Apple : partenariats éditoriaux pour les réponses de Siri (30 nov.) : accord de contenu, pas une fonction de productivité.
- Outils pour développeurs (Grok Build, Qwen Code, etc.) : hors sujet.

---

## 1. Amazon Quick Docs (Amazon Web Services)
| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | Quick Docs (avec Quick Sheets et Quick Slides), Amazon Web Services |
| 2 | Nouveauté | Documents, tableurs et présentations « AI-native » : l'agent a son curseur, commente, fait des modifications suivies reliées à leur source ; données connectées en direct (FV) |
| 3 | Date | Annonce du 30 nov. 2026 (FV). Préversion Docs « à partir de décembre », Sheets et Slides en janvier 2027 (FV) |
| 4 | Problème résolu | Copier-coller de données vers des documents récurrents |
| 5 | Cible | Travailleurs du savoir produisant des documents récurrents à partir de données |
| 6 | Cas concret | Bilan mensuel relié au suivi des clients |
| 7 | Avant / après | Export + collage + recalcul ≈ 1 h (HY) / rafraîchissement par l'agent en modifications suivies |
| 8 | Maturité | Pas encore disponible ; préversion annoncée. Utilisé par 150 000 employés d'Amazon par mois (DÉ) |
| 9 | Géographie | NT |
| 10 | Plateformes | Bureau mac O S et Windows, extensions Chrome, Edge, Firefox, Office, Teams, Slack ; mobile mentionné pour les offres organisation (FV, FAQ et page tarifaire) |
| 11 | Intégrations | Slack, Microsoft 365, Google, QuickBooks, Salesforce, Jira, ServiceNow, S3, Aurora (FV) |
| 12 | Prix | Gratuit 0 $ ; Plus 20 $ US/utilisateur/mois (annuel) ou 25 $ (mensuel) ; Max 100 $ (annuel) ou 125 $ (mensuel) ; offres organisation 3 $, 20 $, 40 $ + 250 $ de frais d'infrastructure (FV, page tarifaire mise à jour le 29 nov.). Offres incluant Quick Docs : IN |
| 13 | Essai | 30 jours ; page tarifaire = offre Entreprise, FAQ = offre Plus (IN, contradiction) |
| 14 | Limites gratuites | 1 utilisateur, 1 Go d'index ; heures d'agent non précisées (FV) |
| 15 | Sécurité | « Hérite » des contrôles d'A W S (DÉ) ; chiffrement mentionné pour le futur partenariat HP |
| 16 | Confidentialité | Graphe de connaissances privé (DÉ) |
| 17 | Entraînement | Pas d'entraînement sur les données, toutes offres (DÉ, FAQ) |
| 18 | Stockage | Hébergé chez A W S ; choix de région pour Professionnelle et Entreprise (FV) |
| 19 | Conformité | Aucune certification citée (NT) |
| 20 | Limites techniques | Préversion ; fonctionnalités définitives inconnues |
| 21 | Limites opérationnelles | Indisponible aujourd'hui ; dépendance aux connecteurs |
| 22 | Risques | Enfermement dans l'écosystème ; suggestions chiffrées à relire |
| 23 | Apprentissage | Faible (éditeur) à moyen (connexion des données) |
| 24 | Intérêt | Moyen à élevé pour documents récurrents |
| 25 | Verdict | **À SURVEILLER** |

## 2. API et serveur MCP de Gemini Notebook (Google)
| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | Gemini Notebook API et serveur MCP (ex-NotebookLM), Google |
| 2 | Nouveauté | Interface REST et serveur MCP distant (7 outils) pour créer des carnets et ajouter des sources depuis un assistant (FV) |
| 3 | Date | Date de lancement NT ; pages mises à jour le 19 nov. 2026 (FV) ; couverture presse fin novembre |
| 4 | Problème résolu | Alimentation manuelle des carnets de veille |
| 5 | Cible | Utilisateurs d'assistants compatibles MCP (Claude, Cursor…) avec un compte Google personnel |
| 6 | Cas concret | Veille hebdomadaire de 15 liens |
| 7 | Avant / après | 15 copier-coller / une instruction à l'assistant |
| 8 | Maturité | Préversion publique, pré-GA, changements incompatibles possibles (FV) |
| 9 | Géographie | NT |
| 10 | Plateformes | Service web ; tout client MCP (exemples Claude Code, Cursor) (FV) |
| 11 | Intégrations | Sources : pages web, YouTube, texte, Markdown ; envoi de fichiers seulement par REST (FV) |
| 12 | Prix | Gratuit pendant la préversion (FV) ; ensuite : prix non vérifié |
| 13 | Essai | Sans objet |
| 14 | Limites | 20 ajouts de sources/min/utilisateur, 100 req./min/projet ; carnets/sources : gratuit 100/50, Plus 200/100, Pro 500/300, Ultra 500/600 (FV) |
| 15 | Sécurité | OAuth 2.0, portée lecture seule possible, pas de clé d'API (FV) ; reste NT |
| 16 | Confidentialité | NT |
| 17 | Entraînement | NT |
| 18 | Stockage | NT |
| 19 | Conformité | Renvoi aux conditions des API Google et à la politique d'usage interdit (FV) |
| 20 | Limites techniques | Pas d'outil MCP pour interroger un carnet ni générer d'audio (lecture de la liste, HY) |
| 21 | Limites opérationnelles | Comptes Workspace refusés ; projet Google Cloud requis (FV) |
| 22 | Risques | API instable ; confidentialité non documentée |
| 23 | Apprentissage | Moyen à élevé hors développeurs |
| 24 | Intérêt | Élevé pour la veille |
| 25 | Verdict | **À TESTER** (profils techniques, sources publiques) ; sinon à surveiller |

## 3. Capture multimodale dans OneNote / Copilot Notebooks sur Windows (Microsoft)
| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | Capture dans Copilot Notebooks (OneNote), Microsoft |
| 2 | Nouveauté | Détection des réunions de navigateur (Zoom, Webex, Google Meet), transcription, page structurée par Copilot (FV) |
| 3 | Date | GA mondiale début fin nov. 2026, fin prévue fin nov. (FV, MC1405506 mis à jour le 6 nov.) |
| 4 | Problème résolu | Prise de notes pendant les réunions |
| 5 | Cible | Salariés avec licence Microsoft 365 Copilot |
| 6 | Cas concret | Quatre réunions clients par jour sur des outils différents |
| 7 | Avant / après | Notes + 20 min de mise au propre (HY) / transcription et synthèse à relire |
| 8 | Maturité | IN : GA selon le centre de messages, « Insiders Beta » selon la page d'aide pour les réunions tierces |
| 9 | Géographie | Mondiale (FV, centre de messages) |
| 10 | Plateformes | Windows (cette nouveauté) ; iPhone et iPad (capture existante) ; Mac NT |
| 11 | Intégrations | Zoom, Webex, Google Meet ; stockage SharePoint ou OneDrive (FV) |
| 12 | Prix | Inclus avec la licence Copilot ; prix non vérifié au moment de l'enregistrement |
| 13 | Essai | NT |
| 14 | Limites gratuites | Sans objet ; comptes personnels et familiaux exclus (FV) |
| 15 | Sécurité | Désactivable par les administrateurs (FV) |
| 16 | Confidentialité | Consentement des participants à la charge de l'utilisateur (FV) |
| 17 | Entraînement | NT pour cette fonction |
| 18 | Stockage | IN : audio supprimé après transcription (page d'aide) contre audio stocké dans le carnet (centre de messages) |
| 19 | Conformité | NT |
| 20 | Limites techniques | Qualité en français non testée |
| 21 | Limites opérationnelles | Licence commerciale obligatoire ; déploiement progressif |
| 22 | Risques | Enregistrement sans consentement ; conservation de l'audio incertaine |
| 23 | Apprentissage | Faible |
| 24 | Intérêt | Élevé pour qui a déjà la licence |
| 25 | Verdict | **À TESTER** avec licence Copilot ; sinon **PAS PRIORITAIRE** |

## 4. Claude Whiteboards et Claude Sheets (Anthropic)
| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | Claude Whiteboards, Claude Sheets (et Claude Data), Anthropic |
| 2 | Nouveauté | Tableau blanc convertible en document ou présentation ; tableur partagé avec formules, onglets, listes déroulantes (FV) |
| 3 | Date | 10 nov. 2026, bêta (FV) ; exception des 30 jours |
| 4 | Problème résolu | Passer d'une idée à un plan et un budget sans changer d'outil |
| 5 | Cible | Abonnés payants de Claude |
| 6 | Cas concret | Préparer un déménagement |
| 7 | Avant / après | Notes, tableur et rappels éparpillés / tableau blanc puis tableur générés et ajustés |
| 8 | Maturité | Bêta ; Claude Data en disponibilité générale ; Claude Meetings « bientôt disponible » (FV) |
| 9 | Géographie | NT |
| 10 | Plateformes | Web, bureau, mobile (FV) |
| 11 | Intégrations | Export xlsx et CSV ; Lucid, Miro, Vani (Zoho) (FV) |
| 12 | Prix | Inclus dans toutes les offres payantes (FV) ; prix des offres non vérifié au moment de l'enregistrement |
| 13 | Essai | NT |
| 14 | Limites gratuites | Non disponible sur l'offre gratuite (d'après les sources consultées) |
| 15 | Sécurité | Entreprise : chiffrement en transit et au repos, API de conformité, journaux d'audit (FV) |
| 16 | Confidentialité | NT pour ces fonctions |
| 17 | Entraînement | NT pour ces fonctions |
| 18 | Stockage | NT |
| 19 | Conformité | API de conformité compatible avec plus de 100 outils (DÉ) |
| 20 | Limites techniques | « Fonctionnalités de tableur simples » (FV) |
| 21 | Limites opérationnelles | Désactivé par défaut sur Entreprise (FV) |
| 22 | Risques | Bêta ; confusion presse sur Meetings |
| 23 | Apprentissage | Très faible |
| 24 | Intérêt | Élevé pour la planification personnelle |
| 25 | Verdict | **À TESTER** ; Claude Meetings **À SURVEILLER** |

## Point confidentialité : contrôle d'entraînement de l'historique des services de recherche (Google)
- FV : billet officiel du 30 nov. 2026 : garder l'historique activé et refuser l'utilisation de l'activité future (Search, Maps, Shopping) pour entraîner l'IA générative ; déploiement mondial « au cours des prochains mois ».
- Contexte (TechCrunch, 30 nov.) : depuis juillet 2026, refuser l'entraînement imposait de couper l'historique. Raison du changement non communiquée.
- IN : valeur par défaut non précisée.
