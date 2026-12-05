# Deal'IA, épisode 3 : fiches d'analyse et sources

Recherche faite le 5 décembre 2026 (heure de l'Est). Fenêtre d'antériorité : 5 juin 2026 → 5 décembre 2026.
Étiquettes : **FV** fait vérifié (source officielle lue), **DÉ** déclaration de l'éditeur, **RI** résultat indépendant, **CA** calcul, **HY** hypothèse, **IN** incertitude, **NT** non trouvé dans les sources consultées.
Tous les cas pratiques de l'épisode sont des exemples fictifs ; les gains de temps sont des hypothèses (HY).

## Candidats écartés
- Compétences comptables de Copilot dans Excel et Cowork (blogue Excel, « What's New in Excel (November 2026) », 24 nov. 2026) : « available … through the Frontier program » ; aucune offre grand public nommée (FV) → licence non précisée, écarté.
- Nouveaux modèles facturés à l'usage dans Copilot pour Excel (même billet) : activés par un administrateur avec crédits alloués (FV) → entreprise.
- « Office in Copilot » (édition Word, Excel, PowerPoint dans l'application Copilot), disponibilité générale en novembre (FV, blogue Microsoft Copilot, nov. 2026) : comptes visés non précisés (IN) → à revérifier pour Premium.
- Claude Data (ex-Claude Dashboards), disponibilité générale le 10 nov. 2026 (FV) : nécessite un connecteur vers un entrepôt de données (Redshift, BigQuery, ClickHouse) (FV) → peu adapté aux PME visées.
- Claude Design intégré à Claude (1er déc. 2026) : offre non précisée dans les notes de version (FV) → reporté.
- Claude sur Apple Watch (1er déc. 2026, toutes offres) : pas de cas d'usage métier substantiel.
- Installer un artefact Claude comme application de bureau (24 nov. 2026, bêta) : offre non précisée (FV) → piste.
- Notes de version Claude du 2 au 4 déc. 2026 (étiquettes de confidentialité Purview, contrôle de l'application mobile, hooks d'inférence, Terraform) : organisations ou développeurs.

---

## 1. Claude Sheets (Anthropic, offres payantes dont Pro, bêta)
| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | Claude Sheets (Anthropic) |
| 2 | Nouveauté | « Claude can now generate spreadsheets with tabs, formulas, formatting, and drop-downs » (FV, annonce) ; plus de 250 fonctions, formules à partir d'une description, graphiques, mise en forme conditionnelle, listes déroulantes, filtres, commentaires, historique des cellules (FV, page d'aide) |
| 3 | Date | 10 nov. 2026 (FV, article « Introducing Claude Whiteboards, Claude Sheets, and Claude Data ») |
| 4 | Problème résolu | Construire rapidement la structure d'un modèle chiffré à partir d'une description |
| 5 | Rôles visés | Investisseur PE ; banquier d'affaires |
| 6 | Cas concrets | Premier modèle de LBO avant une rencontre (investisseuse, Halifax, fictif) ; pont de normalisation du BAIIA sur trois ans (banquier, Calgary, fictif) |
| 7 | Avant / après | 1 à 2 h de structure → quelques minutes + vérification ; une demi-journée → une demi-heure pour une première version (HY) |
| 8 | Maturité | Bêta (FV) ; « For now, sheets have simple spreadsheet functionality » (DÉ) |
| 9 | Canada | Aucune restriction régionale sur la page d'aide (NT) ; Canada parmi les pays pris en charge par Anthropic (FV, vérifié à l'épisode 1) |
| 10 | Plateformes | Claude (conversation et onglet Artefacts, tuile Sheets) ; disponible dans le chat et Cowork ; non disponible dans Claude Code (FV) |
| 11 | Intégrations | Import CSV, Excel, Google Sheets, copier-coller ; export .xlsx et CSV ; « Send to » (FV). Pas de données en direct depuis les applications connectées (FV) |
| 12 | Prix | Inclus dans Pro, Max, Ultra, Team, Enterprise ; Free non mentionné (FV). Pro : 20 $/mois ou 17 $/mois en annuel, devise non précisée ; prix CAD non vérifié (FV, claude.com/pricing, lu à l'épisode 1) |
| 13 | Essai | NT |
| 14 | Limites | « over 500,000 filled cells » par feuille (FV) ; le travail compte dans les limites d'utilisation (FV) |
| 15 | Sécurité | Feuilles privées jusqu'au partage ; lien « Anyone with the link » visible par tout utilisateur Claude connecté (FV) |
| 16 | Confidentialité | Non couvert par la conservation zéro des données (ZDR) dans les organisations qui l'ont pour Claude Code (FV) ; pas encore offert aux organisations en configuration HIPAA (FV) |
| 17 | Entraînement | NT sur ces pages |
| 18 | Stockage | Dans le compte Claude (artefact) (FV, implicite dans la page d'aide : IN sur la durée) |
| 19 | Conformité | Loi 25 / LPRPDE : NT |
| 20 | Limites techniques | Pas de macros, VBA, Power Query, DAX, mise en page d'impression ; pas encore de listes à choix multiples ni d'export PDF (FV) ; tableaux croisés dynamiques non mentionnés (NT) |
| 21 | Limites opérationnelles | Activé par défaut en Team, désactivé par défaut en Enterprise (FV) |
| 22 | Risques | Fausse précision d'un modèle simplifié (HY) ; erreurs de formule (HY) ; ajustements de BAIIA non documentables (HY) ; données sous entente de confidentialité dans un compte personnel (HY) |
| 23 | Apprentissage | Faible |
| 24 | Intérêt | Élevé pour les premières esquisses ; le travail final reste dans Excel |
| 25 | Verdict | **À TESTER** |

Calcul cité à l'antenne (CA) : BAIIA fictif 3 M$ × 5 = valeur d'entreprise 15 M$ ; dette 2,5 × 3 M$ = 7,5 M$ ; capital 15 − 7,5 = 7,5 M$ avant frais.

## 2. Tâches planifiées de Claude exécutées à distance (Anthropic, offres payantes dont Pro)
| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | Scheduled tasks dans Claude Cowork et la nouvelle expérience Claude (Anthropic) |
| 2 | Nouveauté | Exécution à distance : « Scheduled tasks run even when none of your devices is online » (FV, changelog 7 juil. 2026) ; « run remotely », sans ordinateur ni application de bureau ouverts, sauf si un dossier local est attaché (FV, page d'aide) |
| 3 | Date | 7 juil. 2026 (Cowork sur le web et le mobile, sessions à distance, bêta ; déploiement d'abord sur Max, autres offres « over several weeks ») (FV). Date de lancement initiale des tâches planifiées : antérieure, NT ; date d'arrivée sur Pro : NT (IN) |
| 4 | Problème résolu | Travail de veille régulier jamais fait faute de temps |
| 5 | Rôles visés | Investisseur PE ; administrateur |
| 6 | Cas concrets | Veille hebdomadaire de cibles en services industriels Ontario-Québec (investisseur, Toronto, fictif) ; revue sectorielle hebdomadaire avant le conseil, transformation alimentaire (administratrice, Winnipeg, fictif) |
| 7 | Avant / après | Veille irrégulière → note chaque lundi + 30 min de tri (HY) |
| 8 | Maturité | Fonction documentée dans le centre d'aide ; sessions à distance annoncées en bêta (FV) |
| 9 | Canada | Aucune restriction régionale (NT) ; Canada pris en charge par Anthropic (FV, ép. 1) |
| 10 | Plateformes | Bureau : toutes offres payantes ; web et mobile : Pro, Max, Ultra, Team (bêta en Team) ; Enterprise web et mobile sur activation (FV) |
| 11 | Intégrations | Mêmes capacités qu'une tâche Cowork : outils connectés, compétences, plugins, recherche web (FV) |
| 12 | Prix | Inclus dans les offres payantes (FV) ; prix CAD de Pro non vérifié |
| 13 | Essai | NT |
| 14 | Limites | Fréquences : horaire, quotidienne, hebdomadaire, jours de semaine, manuelle (FV) ; outil en « Always ask » : la tâche attend ou se termine sans l'outil (FV) ; pas d'accès aux comptes Personal Finance (FV) |
| 15 | Sécurité | Approbations exigées par l'organisation non contournables pour les exécutions planifiées (FV) |
| 16 | Confidentialité | La consigne révèle la thèse d'investissement (HY) ; politique IA du fonds prioritaire (HY) |
| 17 | Entraînement | NT |
| 18 | Stockage | Sessions à distance et fichiers enregistrés dans le compte Claude (FV, changelog 7 juil.) |
| 19 | Conformité | NT |
| 20 | Limites techniques | Dossier local attaché → nécessite ordinateur allumé et Claude Desktop ouvert (option visible seulement si l'accès ordinateur est activé dans l'organisation) (FV) |
| 21 | Limites opérationnelles | Chaque exécution est une session distincte à relire (FV) |
| 22 | Risques | Chiffres financiers inventés pour des sociétés privées (HY) ; nouvelles anciennes recyclées (HY) ; règle citée sans lecture de la source (HY) |
| 23 | Apprentissage | Faible |
| 24 | Intérêt | Élevé pour le deal sourcing et la préparation des conseils |
| 25 | Verdict | **À TESTER** |

## 3. Copilot Code (Microsoft, Microsoft 365 Premium et Pro, préversion Windows Insider)
| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | Copilot Code (Preview), application Microsoft Copilot (Microsoft) |
| 2 | Nouveauté | « Build apps, dashboards, static websites, scripts, and data transforms » (FV, page d'aide) ; aperçu en direct, modes Interactif, Plan, Automatique ; sélecteur de modèles Anthropic, OpenAI ou Auto (FV, blogue) |
| 3 | Date | 4 déc. 2026 : disponible pour les Windows Insiders (FV, blogue Windows Insider) ; page d'aide mise à jour le 19 nov. 2026 (métadonnées) |
| 4 | Problème résolu | Construire de petits outils internes sans développeur |
| 5 | Rôles visés | PDG ; (administrateur) |
| 6 | Cas concrets | Tableau de bord local du plan des cent jours à partir de trois CSV (PDG, Moncton, fictif) |
| 7 | Avant / après | Une demi-journée par mois → quelques heures la première fois, puis quelques minutes par mois (HY) |
| 8 | Maturité | Préversion ; Insiders d'abord, déploiement plus large « over the coming weeks » (FV) |
| 9 | Canada | « At launch, Copilot Code is available only in the United States and Canada » (FV) |
| 10 | Plateformes | Windows, application Copilot version 157.0.4341.60 ou plus ; téléchargement unique d'environ 300 Mo (FV) |
| 11 | Intégrations | Fichiers joints (chiffriers, CSV, PDF, documents, images, présentations), dossier local, GitHub optionnel (FV) ; conversations non partagées avec Chat ou Cowork pour l'instant (FV) |
| 12 | Prix | « included with Microsoft 365 Premium and Pro and uses your AI usage allowance » (FV) ; Premium 27,00 $ CA/mois ou 270,00 $ CA/an (FV, page canadienne, lue à l'épisode 2, 4 déc. 2026) |
| 13 | Essai | NT |
| 14 | Limites | Allocation d'utilisation non chiffrée (FV) ; limite hebdomadaire pour Cowork et Code chez les abonnés Premium et Pro aux États-Unis et au Canada depuis le 1er déc. 2026 (FV, page Understand AI usage, lue à l'épisode 2) |
| 15 | Sécurité | Bac à sable activé par défaut ; approbation avant accès hors du dossier, connexion internet, commandes, suppression (FV, page sécurité et blogue) ; « can install packages and run code from the internet » une fois approuvé (FV) |
| 16 | Confidentialité | « Don't put passwords, keys, or other sensitive data in prompts or project files » (FV) ; envoi du contenu aux modèles dans le nuage : NT (IN) |
| 17 | Entraînement | NT |
| 18 | Stockage | Projets et conversations enregistrés sur le PC (FV, blogue) ; la page sécurité ne le précise pas (NT) |
| 19 | Conformité | NT |
| 20 | Limites techniques | Windows seulement ; pas de Mac, web ou mobile mentionnés (NT) |
| 21 | Limites opérationnelles | Insiders seulement au lancement (FV) |
| 22 | Risques | Erreurs dans un tableau présenté au conseil (HY) ; commandes approuvées sans compréhension (FV, signalé par l'éditeur) |
| 23 | Apprentissage | Moyen |
| 24 | Intérêt | Élevé à terme pour les PDG |
| 25 | Verdict | **À SURVEILLER** (préversion Insiders, Windows seulement, limite non chiffrée, traitement des données non documenté) |

## Sources officielles
- Anthropic, Introducing Claude Whiteboards, Claude Sheets, and Claude Data (10 nov. 2026) : https://claude.com/es/resources/articles/sheets-whiteboards-data
- Anthropic, Get started with Claude Sheets : https://support.claude.com/en/articles/18324300-get-started-with-claude-sheets
- Anthropic, Claude Cowork is now available on web and mobile (7 juil. 2026) : https://claude.com/changelog/cowork-on-web-and-mobile
- Anthropic, Schedule recurring tasks in Claude Cowork : https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork
- Anthropic, notes de version (changelog) : https://claude.com/changelog
- Anthropic, tarifs : https://claude.com/pricing
- Microsoft, Copilot Code (Preview) now available to Windows Insiders (4 déc. 2026) : https://blogs.windows.com/windows-insider/2026/12/04/copilot-code-preview-now-available-to-windows-insiders-build-the-tool-youve-been-wishing-for/
- Microsoft, Get started with Copilot Code for personal accounts (Preview) : https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-copilot-code
- Microsoft, Copilot Code security considerations (Preview) : https://support.microsoft.com/en-us/microsoft-365-copilot/copilot-code-security-considerations
- Microsoft, What's New in Excel (November 2026) : https://techcommunity.microsoft.com/blog/excelblog/whats-new-in-excel-november-2026/4573867
- Microsoft, What's New in Microsoft Copilot (November 2026) : https://techcommunity.microsoft.com/blog/microsoft-copilot-blog/what%e2%80%99s-new-in-microsoft-copilot--november-2026/4576395
- Microsoft Canada, comparer les offres Microsoft 365 : https://www.microsoft.com/en-ca/microsoft-365/buy/compare-all-microsoft-365-products
