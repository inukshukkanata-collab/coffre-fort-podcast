# Deal'IA, épisode 6 : fiches d'analyse et sources

Recherche faite le 8 décembre 2026 (heure de l'Est). Fenêtre d'antériorité : 8 juin 2026 → 8 décembre 2026.
Étiquettes : **FV** fait vérifié (source officielle lue), **DÉ** déclaration de l'éditeur, **RI** résultat indépendant, **CA** calcul, **HY** hypothèse, **IN** incertitude, **NT** non trouvé dans les sources consultées.
Tous les cas pratiques de l'épisode sont des exemples fictifs ; les gains de temps sont des hypothèses (HY).

## Candidats écartés
- Capsa « Juniors » (30 nov. 2026, communiqué Business Wire repris par Yahoo Finance) : agents IA pour investisseurs en capital privé (revue de classeurs de vérification diligente financière, synthèses de portefeuille, saisie CRM) ; accès anticipé pour clients Capsa ; prix NT ; firmes clientes « across the US and EMEA » ; Canada NT (DÉ) → écarté (disponibilité et prix inconnus).
- Dillion AI (30 nov. 2026, communiqué) : service géré de vérification diligente (documents, antécédents, finances) supervisé par des analystes ; « up to 90% » de réduction des coûts (DÉ, non vérifié de façon indépendante) ; prix NT ; zone de service NT → écarté.
- ChatGPT for Accounting (18 nov. 2026 selon la presse) : repéré dans un article de presse seulement (Business/Enterprise, connecteurs comptables limités aux États-Unis selon l'article) ; page officielle OpenAI non lue → non présenté (mention générique écartée au montage).
- Microsoft, récapitulatif officiel « What's New in Microsoft Copilot | November 2026 » (Tech Community, 24-30 nov. 2026) : édition Word/Excel/PowerPoint dans l'application Copilot, Workspaces, Brand Kit, compétences PowerPoint, etc. ; aucune offre nommée, ni Premium ni Canada (FV) ; page Microsoft 365 Premium mise à jour le 8 oct. 2026 sans ces nouveautés (FV) → écarté faute de confirmation Premium.
- Notes de version Claude du 1er au 7 déc. 2026 (Claude Tag, Terraform, contrôle mobile, étiquettes de sensibilité, Claude Science, Bedrock, Apple Watch, auto-connexion) : hors cible ou organisations seulement.
- Projets (Team/Enterprise, 30 nov.), Claude Meetings, Claude for Manufacturing, Claude Duet, Personal Finance : déjà écartés ou hors offre Pro/Canada.
- Information pratique citée en conclusion : Claude Sonnet 4.6 quitte le sélecteur de modèles le 8 déc. 2026 pour Free, Pro, Max et Ultra ; passer à Sonnet 5.5 (FV, changelog du 24 nov. 2026).

---

## 1. Claude for Google Workspace : module Docs, Sheets, Slides (Anthropic, Pro et offres payantes, bêta)
| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | Claude for Google Workspace (module complémentaire) et connecteurs Google Docs, Sheets, Slides (Anthropic) |
| 2 | Nouveauté | Claude dans un panneau latéral de Docs, Sheets et Slides : lit le fichier ouvert, voit la sélection, modifie directement ; connecteurs pour créer/modifier les fichiers Google depuis la conversation (FV, changelog et page d'aide) |
| 3 | Date | 6 oct. 2026, bêta publique (FV) |
| 4 | Problème résolu | Utiliser Claude sans quitter Google Workspace, sans copier-coller |
| 5 | Rôles visés | Banquier d'affaires ; PDG ; investisseur PE (petits fonds sur Google) |
| 6 | Cas concrets | Fonds de roulement normal sur 24 mois pour une cible saisonnière (banquière, Halifax, fictif) ; restructuration et recherche de contradictions dans un plan de relève familiale (PDG, Sherbrooke, fictif) |
| 7 | Avant / après | Demi-journée → environ 1 h avec vérification (HY) ; fin de semaine → 2 à 3 h (HY) |
| 8 | Maturité | Bêta publique (FV) |
| 9 | Canada | Aucune restriction régionale mentionnée (NT) ; Canada pris en charge par Anthropic (FV, ép. 1) |
| 10 | Plateformes | Google Docs, Sheets, Slides dans le navigateur ; Firefox non pris en charge (FV) |
| 11 | Intégrations | Connecteurs de l'organisation utilisables depuis le panneau (FV) ; Sheets : formules, tableaux croisés dynamiques, graphiques natifs, onglets, Python pour jointures/nettoyage (DÉ, billet de lancement) |
| 12 | Prix | « available in beta for Pro, Max, Ultra, Team, and Enterprise plans » (FV) ; Pro : 20 $/mois ou 17 $/mois en annuel, devise non précisée ; prix CAD non vérifié (FV, ép. 1) |
| 13 | Essai | NT |
| 14 | Limites | Opération arrêtée après 6 min ; 20 fichiers par message, 30 Mo par document joint, 10 Mo par image (FV) ; limites d'usage générales NT |
| 15 | Sécurité | Mode par défaut « Ask before edits » ; même en « Accept all edits », liens, images externes, partage et accès demandent l'approbation (FV) |
| 16 | Confidentialité | Historique de discussion stocké seulement dans le navigateur ; entrées et sorties supprimées sous 30 jours sauf exceptions (DÉ) ; conditions grand public pour Pro/Max/Ultra (FV) ; ZDR non offerte, HIPAA non pris en charge (FV) |
| 17 | Entraînement | « Anthropic does not use this content to train its models » (DÉ) |
| 18 | Stockage | NT (localisation) |
| 19 | Conformité | Loi 25 / LPRPDE : NT |
| 20 | Limites techniques | Fichiers Google natifs seulement (convertir Word/Excel/PowerPoint) ; ne lit/écrit/résout pas les commentaires ; n'accepte/refuse pas les suggestions ; pas les Connected Sheets ; graphiques Slides = images non mises à jour (FV) |
| 21 | Limites opérationnelles | Compte Google autorisé à installer des applications Marketplace ; organisations pouvant bloquer ; Team/Enterprise : activation des connecteurs par un propriétaire (FV) ; comptes Gmail personnels : NT (IN) |
| 22 | Risques | Définition du fonds de roulement imposée par la convention d'achat, pas par l'outil (HY) ; modifications directes non souhaitées (HY) ; données familiales/santé dans un compte grand public (HY) |
| 23 | Apprentissage | Faible |
| 24 | Intérêt | Élevé pour les utilisateurs de Google Workspace ; équivalent Microsoft déjà traité (Copilot dans Excel, ép. 1) |
| 25 | Verdict | **À TESTER** |

## 2. Claude Data, tableaux de bord (Anthropic, offres payantes)
| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | Claude Data, anciennement Claude Dashboards (Anthropic) |
| 2 | Nouveauté | Disponibilité générale : récits de données (Scrollyteller, courtes vidéos, analyse écrite), historique des modifications et retour en arrière, mise en cache, systèmes de design ; requêtes certifiées et partage en direct en bêta (FV) |
| 3 | Date | 10 nov. 2026 (GA) ; bêta Claude Dashboards depuis le 8 oct. 2026 (FV) |
| 4 | Problème résolu | Tableaux de bord construits en langage courant à partir de sources connectées |
| 5 | Rôles visés | Investisseur PE ; (PDG si entrepôt de données) |
| 6 | Cas concrets | Tableau de bord du flux de dossiers depuis Salesforce pour la réunion des associés (investisseur, Vancouver, fictif) |
| 7 | Avant / après | Une journée d'analyste par mois → 1 à 2 h la première fois, puis quelques minutes (HY) |
| 8 | Maturité | GA ; deux fonctions en bêta (FV) |
| 9 | Canada | Aucune restriction mentionnée (NT) |
| 10 | Plateformes | Web, ordinateur, mobile (FV) |
| 11 | Intégrations | Connecteur de données requis : Redshift, BigQuery, ClickHouse, Databricks, Snowflake, Salesforce, partenaires Amplitude, Mixpanel, Omni, PostHog, Sigma, ThoughtSpot (FV) ; fichiers téléversés : NT (IN) |
| 12 | Prix | « Pro, Max, Ultra, Team, and Enterprise plans » (FV) ; compte dans les limites d'utilisation, sans chiffre (FV) ; prix CAD de Pro non vérifié |
| 13 | Essai | NT |
| 14 | Limites | Pas de rafraîchissement selon un horaire : mise à jour à l'ouverture quand dû (FV) |
| 15 | Sécurité | Partage en direct limité aux requêtes approuvées ; les spectateurs ne peuvent pas lancer d'autres requêtes (FV) |
| 16 | Confidentialité | Créations privées au départ, partageables y compris hors organisation (FV) ; traitement et stockage non décrits : « Information de sécurité non trouvée dans les sources publiques consultées » (NT) |
| 17 | Entraînement | NT pour cette fonction |
| 18 | Stockage | NT |
| 19 | Conformité | NT |
| 20 | Limites techniques | Exige un entrepôt de données ou une application connectée (FV) |
| 21 | Limites opérationnelles | Team : activé par défaut ; Enterprise : par défaut depuis le 20 nov. 2026 (FV) |
| 22 | Risques | Données CRM mal tenues ; partage en direct qui expose des noms de cibles ; données sous entente de confidentialité dans un compte Pro (HY) |
| 23 | Apprentissage | Moyen |
| 24 | Intérêt | Moyen pour un fonds avec CRM ; faible pour la plupart des PME du lower mid market |
| 25 | Verdict | **À SURVEILLER** |

## Sources consultées
- Anthropic, Claude now works inside Google Docs, Sheets, and Slides (6 oct. 2026) : https://claude.com/changelog/claude-for-google-workspace-beta
- Anthropic, Use Claude in Google Docs, Sheets, and Slides (centre d'aide) : https://support.claude.com/en/articles/16951679-use-claude-in-google-docs-sheets-and-slides
- Anthropic, billet de lancement Google Workspace : https://claude.com/resources/articles/claude-now-works-in-google-docs-sheets-and-slides
- Anthropic, Claude Dashboards is now generally available as Claude Data (10 nov. 2026) : https://claude.com/changelog/claude-data-generally-available
- Anthropic, Get started with Claude Data (centre d'aide) : https://support.claude.com/en/articles/17454700-get-started-with-claude-data
- Anthropic, billet Sheets, Whiteboards et Data : https://claude.com/resources/articles/sheets-whiteboards-data
- Anthropic, Claude, notes de version (pages 1 à 6) : https://claude.com/changelog
- Microsoft, What's New in Microsoft Copilot, November 2026 : https://techcommunity.microsoft.com/blog/microsoft-copilot-blog/what%E2%80%99s-new-in-microsoft-copilot--november-2026/4576395
- Microsoft, Introducing Microsoft 365 Premium : https://support.microsoft.com/en-us/microsoft-365-premium
- Communiqués (déclarations des éditeurs) : Capsa Juniors https://finance.yahoo.com/technology/ai/articles/capsa-launches-juniors-ai-teammates-133000797.html ; Dillion AI https://finance.yahoo.com/technology/ai/articles/dillion-ai-launches-due-diligence-130000339.html
