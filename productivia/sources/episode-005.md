# Productiv'IA, épisode 5 : fiches d'analyse et sources

Recherche faite le 1er décembre 2026, vers 15 h (heure de l'Est). Ligne éditoriale en vigueur : environ 20 minutes, cas pratiques détaillés, finances personnelles en retrait (un cas au plus).
Étiquettes : **FV** fait vérifié (source officielle lue), **DÉ** déclaration de l'éditeur, **RI** résultat indépendant, **CA** calcul, **HY** hypothèse, **IN** incertitude, **NT** non trouvé.

## Candidats écartés
- Copilot avec Microsoft 365 Premium : aucune nouveauté grand public confirmée par une source officielle ; annonces d'Ignite (« Office dans Copilot ») vues seulement dans une lettre d'information indépendante, offre non précisée (IN).
- Connecteurs interactifs de janvier 2026 (MCP Apps) : hors fenêtre de 6 mois ; mentionnés seulement comme contexte.

---

## 1. Applications ouvertes en entier dans Claude (Anthropic)
| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | « Your apps can now open in Claude, and Claude can work in them » (connecteurs interactifs), Anthropic |
| 2 | Nouveauté | L'outil entier s'ouvre à côté de la conversation ou en plein écran (éditeur complet de Notion / Confluence, connecté au compte de l'utilisateur) ; Claude modifie pages, lignes ou fichiers ouverts après approbation, modifications visibles en direct ; ouverture directe sans demande et épinglage dans la barre latérale (FV) |
| 3 | Date | 10 nov. 2026, déploiement progressif (FV) ; prolonge les connecteurs interactifs du 26 janv. 2026 (FV) |
| 4 | Problème résolu | Allers-retours entre Claude et les outils ; pages de suivi jamais à jour |
| 5 | Cible | Utilisateurs de Notion, Confluence, Box, Dropbox, Canva, Adobe, Asana, etc. |
| 6 | Cas concrets | Mise à jour d'une page Notion de rénovation ; comparaison de deux versions d'un bail dans Box ; caviardage d'un relevé bancaire dans Adobe (cas finances) ; affiche de vente de garage dans Canva |
| 7 | Avant / après | Recopie manuelle hebdomadaire / mise à jour approuvée en direct |
| 8 | Maturité | En déploiement ; support développeurs en préversion publique (FV) |
| 9 | Géographie | NT |
| 10 | Plateformes | Web et application de bureau Claude (FV) ; mobile non mentionné pour ces nouveautés |
| 11 | Intégrations | Asana, Canva, Carta, Dropbox, monday.com, Smartsheet, Vercel, Webflow ; exemples Adobe, Atlassian (Confluence), Box, HubSpot, Notion ; Figma, Harvey, Shopify « préparent des intégrations » (FV) |
| 12 | Prix | « Toutes les offres » (FV) ; aucun supplément ni limite mentionnés ; prix des offres : non vérifié au moment de l'enregistrement ; offres propres aux outils tiers (HY) |
| 13 | Essai | Offre gratuite incluse (FV) |
| 14 | Limites gratuites | NT |
| 15 | Sécurité | Actions approuvées comme celles d'un connecteur ; compte de l'utilisateur ; restrictions par l'administrateur (FV) |
| 16 | Confidentialité | Information de sécurité non trouvée dans les sources publiques consultées |
| 17 | Entraînement | NT |
| 18 | Stockage | NT |
| 19 | Conformité | NT |
| 20 | Limites techniques | « Là où un connecteur le prend en charge » ; visible après passage au nouveau Claude ou activation par l'organisation (FV) |
| 21 | Limites opérationnelles | Qualité variable selon chaque éditeur (HY) |
| 22 | Risques | Approbations machinales ; caviardage simplement recouvert (HY) ; documents sensibles transmis à deux éditeurs |
| 23 | Apprentissage | Faible |
| 24 | Intérêt | Très élevé pour les utilisateurs de ces outils |
| 25 | Verdict | **À TESTER** |

## 2. Compétences personnalisées de Claude (Anthropic)
| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | Skills (compétences), Anthropic |
| 2 | Nouveauté | Compétences intégrées (Excel, Word, PowerPoint, PDF) et compétences personnalisées importées en zip (dossier + skill.md, nom ≤ 64 caractères, description ≤ 200) ; enregistrement d'une compétence à l'écran (FV) |
| 3 | Date | Page « How to create custom skills » datée du 30 oct. 2026 (FV) ; date d'ouverture aux offres Pro : NT |
| 4 | Problème résolu | Consignes répétées à chaque demande ; résultats irréguliers |
| 5 | Cible | Toute personne qui répète une tâche au même format |
| 6 | Cas concrets | Compte rendu d'association au format maison ; réponses aux courriels répétitifs d'une location de chalet ; classement mensuel des factures enregistré à l'écran |
| 7 | Avant / après | Consignes retapées / « Fais le compte rendu de ce soir » |
| 8 | Maturité | Disponible (FV) |
| 9 | Géographie | NT |
| 10 | Plateformes | Web, bureau, Claude Code, Cowork, compléments Excel, PowerPoint, Word, Outlook ; enregistrement : Cowork sur Mac seulement (FV) |
| 11 | Intégrations | Fichiers de référence et scripts inclus dans la compétence (FV) |
| 12 | Prix | Offres gratuite, Pro, Max, Ultra, Équipe, Entreprise (FV) ; aucune limite chiffrée ; prix des offres : non vérifié au moment de l'enregistrement |
| 13 | Essai | Offre gratuite incluse (FV) |
| 14 | Limites gratuites | Enregistrement à l'écran exclu de l'offre gratuite (FV) |
| 15 | Sécurité | Risques principaux : injection d'instructions et exfiltration de données ; installer seulement depuis des sources de confiance ; relire fichiers et connexions réseau ; aucun secret dans une compétence (FV) |
| 16 | Confidentialité | Enregistrement : vidéo et son non conservés, captures d'écran gardées dans la tâche Cowork ; ne pas taper de mot de passe (FV) |
| 17 | Entraînement | NT |
| 18 | Stockage | Compte de l'utilisateur ; non migré vers Équipe / Entreprise (FV) |
| 19 | Conformité | Analyse de sécurité des compétences tierces possible sur Entreprise (FV) |
| 20 | Limites techniques | Exécution de code obligatoire, sinon grisé ; erreurs d'import (nom de dossier, skill.md manquant) (FV) |
| 21 | Limites opérationnelles | Partage réservé à Équipe / Entreprise ; enregistrement : ni discussion, ni Windows, ni gratuit, ni Entreprise (FV) |
| 22 | Risques | Compétences tierces malveillantes ; fichier de référence périmé (tarifs) |
| 23 | Apprentissage | Faible à moyen |
| 24 | Intérêt | Élevé |
| 25 | Verdict | **À TESTER** (compétences écrites soi-même) |
| CA | Mise à jour | 3 saisons tarifaires = au moins 3 mises à jour du fichier de référence par an |

## Flux de travail de la semaine
- Revue du dimanche soir : compétence « revue-hebdo » + outil de tâches ouvert dans Claude. CA : 30 min gagnées par semaine ≈ 2 h par mois (HY).

## Sources
- https://claude.com/blog/interactive-connectors-full-tool
- https://claude.com/blog/interactive-tools-in-claude
- https://support.claude.com/en/articles/12512180-use-skills-in-claude
- https://support.claude.com/en/articles/12512198-how-to-create-custom-skills
