# Productiv'IA, épisode 2 : fiches d'analyse et sources

Recherche faite le 1er décembre 2026, vers 9 h (heure de l'Est).
Étiquettes : **FV** fait vérifié (source officielle lue), **DÉ** déclaration de l'éditeur, **RI** résultat indépendant, **CA** calcul, **HY** hypothèse, **IN** incertitude, **NT** non trouvé.

Fenêtre : dernières 24 h (rien de nouveau et d'important trouvé en dehors d'AWS), puis 7 jours (24 au 30 novembre). Les outils de l'épisode 1 sont exclus.

## Retenus en « en bref » (pas d'analyse complète)
- Fiches de révision de Gemini Notebook : images, chronomètre, rappels mobiles (Google, 24 nov., FV).
- Claude : envoi et récupération de fichiers avec les applications connectées, bêta (24 nov., FV).
- Claude : compétences fournies par les éditeurs de connecteurs (« Skills over MCP »), bêta publique (24 nov., FV).
- Claude : récapitulatif mensuel sorti de bêta (24 nov., FV).

## Candidats écartés
- GPT-6.2 Sol dans ChatGPT (23 nov.) : changement de modèle, notes de version d'OpenAI non lues ; hors fenêtre de 7 jours d'un jour.
- AWS Quick et Kiro, licence partagée (30 nov.) : orienté développeurs (20 $ US par siège Kiro et par mois, 500 crédits, FV).
- Claude Projects (bêta) pour Équipe et Entreprise (30 nov.) : réservé aux organisations, détails limités.
- Personal intelligence de Google AI Mode avec Google Wallet (23 nov.) : recherche, pas productivité ; source non lue.
- Agents dans Amazon WorkSpaces (préversion) : bureau virtuel d'entreprise.

---

## 1. Capacités proactives d'AWS Quick (Amazon Web Services)
| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | Capacités proactives de Quick (appelées « Quick Assist » dans la liste re:Invent), Amazon Web Services |
| 2 | Nouveauté | Détecte les changements (courriels, réunions, messagerie, documents, tableaux de bord, actualités) et prépare des relances dans votre style ; sources affichées ; rien n'est envoyé sans accord (FV) |
| 3 | Date | 30 nov. 2026, préversion (FV) |
| 4 | Problème résolu | Relances oubliées, incohérences entre sources |
| 5 | Cible | Salariés d'entreprises clientes de Quick |
| 6 | Cas concret | Décalage de livraison annoncé par courriel, en contradiction avec un compte rendu |
| 7 | Avant / après | Lien fait à la main, souvent en retard / brouillon de relance proposé, relu et envoyé |
| 8 | Maturité | Préversion sur demande de l'administrateur (FV). « Fonctionne dès le premier jour sans configuration » (DÉ) ; aucun test indépendant |
| 9 | Géographie | Toutes les régions AWS où Quick est disponible (FV) |
| 10 | Plateformes | Notifications téléphone pour l'urgent (FV) ; autres interfaces non précisées (IN) |
| 11 | Intégrations | Courriel, réunions, messagerie, documents, tableaux de bord, actualités (FV, sans logiciel nommé) |
| 12 | Prix | Prix non vérifié au moment de l'enregistrement (offres incluant la fonction : NT) |
| 13 | Essai | NT |
| 14 | Limites gratuites | NT |
| 15 | Sécurité | Respect des permissions existantes, validation avant envoi (FV) ; reste NT |
| 16 | Confidentialité | NT pour cette fonction |
| 17 | Entraînement | Pas d'entraînement sur les données, toutes offres (DÉ, FAQ Quick, vue à l'épisode 1) |
| 18 | Stockage | NT pour cette fonction |
| 19 | Conformité | NT |
| 20 | Limites techniques | Préversion |
| 21 | Limites opérationnelles | Accès demandé par l'administrateur |
| 22 | Risques | Bruit, envoi sans relecture, accès étendu aux données |
| 23 | Apprentissage | Faible (utilisateur), moyen (administrateur) |
| 24 | Intérêt | Élevé en principe |
| 25 | Verdict | **À SURVEILLER** |

## 2. « Installer comme application » dans Claude (Anthropic)
| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | Install as app, Anthropic |
| 2 | Nouveauté | Transformer un artefact en application Mac ou Windows (icône, fenêtre, notifications, barre de menus, raccourcis globaux) (FV) |
| 3 | Date | 24 nov. 2026, bêta (FV) |
| 4 | Problème résolu | Petits outils personnels sur mesure sans développement |
| 5 | Cible | Utilisateurs de l'application de bureau Claude |
| 6 | Cas concret | Suivi d'heures facturables ; minuteur Pomodoro |
| 7 | Avant / après | Application payante ou tableur / outil généré, ajusté, installé en deux clics |
| 8 | Maturité | Bêta (FV) |
| 9 | Géographie | NT |
| 10 | Plateformes | Claude pour Mac et Windows uniquement ; en ligne et connecté obligatoire (FV) |
| 11 | Intégrations | Claude et les connecteurs de l'utilisateur (FV) |
| 12 | Prix | Inclus ; requêtes décomptées des limites de l'offre (FV) ; prix des offres non vérifié au moment de l'enregistrement |
| 13 | Essai | NT |
| 14 | Limites gratuites | « Toutes les offres » ; limites de l'offre gratuite non précisées (NT) |
| 15 | Sécurité | Trois niveaux de permissions ; accès complet limité aux applications créées par soi ou son organisation ; nouvelle autorisation à chaque mise à jour (FV). Anthropic ne vérifie pas les applications (FV) |
| 16 | Confidentialité | NT |
| 17 | Entraînement | NT |
| 18 | Stockage | NT |
| 19 | Conformité | Interdit aux organisations HIPAA et aux déploiements hybrides (FV) |
| 20 | Limites techniques | Docs, présentations et feuilles Claude non installables ; contenu externe modifiable sans nouvelle autorisation (FV) |
| 21 | Limites opérationnelles | Équipe : activé sans accès complet ; Entreprise : désactivé par défaut (FV) |
| 22 | Risques | Accès complet accordé à la légère ; contenu externe changeant |
| 23 | Apprentissage | Faible |
| 24 | Intérêt | Élevé |
| 25 | Verdict | **À TESTER** (permissions minimales) |

## 3. Serveurs MCP et outil en ligne de commande de Google Workspace (Google)
| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | Workspace MCP servers et Workspace CLI, Google |
| 2 | Nouveauté | Disponibilité générale, paliers d'utilisation standardisés, contrôles d'administration des agents, avenant sur les outils d'IA (FV) |
| 3 | Date | 24 nov. 2026 ; déploiement sur 2 semaines (FV) |
| 4 | Problème résolu | Accès fiable et officiel des assistants à Gmail, Drive, Agenda, etc. |
| 5 | Cible | Utilisateurs de Workspace avec un assistant compatible |
| 6 | Cas concret | Préparation de la semaine ; classement de Drive |
| 7 | Avant / après | 30 min de recherche manuelle / note générée par l'assistant |
| 8 | Maturité | Disponibilité générale (FV, blogue) |
| 9 | Géographie | NT |
| 10 | Plateformes | Serveurs en ligne ; CLI sur Linux, mac O S, Windows (FV, documentation) |
| 11 | Intégrations | Gmail, Drive, Docs, Sheets, Slides, Agenda, Chat, Tasks ; Keep « bientôt » ; Claude (Pro, Max, Équipe, Entreprise), Antigravity, Claude Code, Codex (FV) |
| 12 | Prix | Palier standard gratuit, 5 000 requêtes/jour/projet/produit pour les serveurs MCP ; palier étendu facturé à partir du 1er avril 2027, prix unitaires non publiés (FV) ; « plus de 99 % des développeurs resteront sur le standard » (DÉ) |
| 13 | Essai | Sans objet |
| 14 | Limites gratuites | Quotas du palier standard (FV) |
| 15 | Sécurité | Console d'administration, identification des agents, confirmation humaine, DLP, journaux d'audit (FV) |
| 16 | Confidentialité | Mêmes standards sur tous les paliers (DÉ) ; avenant interdisant la conservation prolongée et l'aspiration (FV) |
| 17 | Entraînement | NT |
| 18 | Stockage | NT |
| 19 | Conformité | Avenant « Workspace AI Tools » en vigueur le 1er février 2027 (FV) |
| 20 | Limites techniques | Écriture dans Chat et recherche d'annuaire impossibles avec un compte personnel (FV) |
| 21 | Limites opérationnelles | Activation par l'administrateur ; voie obligatoire pour les agents dès le 1er février 2027 (FV) ; ≈ 2 mois d'adaptation pour les outils tiers (CA) |
| 22 | Risques | Accès étendu à la messagerie ; outils tiers non officiels susceptibles de changer (HY) |
| 23 | Apprentissage | Faible (connecteur Claude) à élevé (CLI) |
| 24 | Intérêt | Élevé pour les utilisateurs de Workspace |
| 25 | Verdict | **À TESTER** |
