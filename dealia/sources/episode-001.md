# Deal'IA, épisode 1 : fiches d'analyse et sources

Recherche faite le 3 décembre 2026 (heure de l'Est). Fenêtre d'antériorité : 3 juin 2026 → 3 décembre 2026.
Étiquettes : **FV** fait vérifié (source officielle lue), **DÉ** déclaration de l'éditeur, **RI** résultat indépendant, **CA** calcul, **HY** hypothèse, **IN** incertitude, **NT** non trouvé dans les sources consultées.

## Candidats écartés
- Claude Meetings (12 nov. 2026) : Team et Enterprise seulement (FV, notes de version).
- Personal Finance dans Claude (5 nov. 2026) : États-Unis seulement (FV, notes de version).
- Computer use pour Team et Enterprise (20 nov. 2026), projets bêta Team/Enterprise (30 nov. 2026) : offres entreprise (FV).
- Microsoft, compétences financières, compétences personnalisées et connecteurs (PitchBook, CB Insights, Morningstar, FactSet, S&P Global, LSEG, Moody's) dans Excel (25 juin 2026) : annoncés pour « Microsoft 365 Copilot customers » ; « Third-party connectors and data providers may require separate licensing » (FV, blogue Microsoft 365) → cités à l'antenne comme écartés, à surveiller.
- Mode Agent dans Excel (GA 27 janv. 2026) : antérieur à la fenêtre de 6 mois (FV, blogue Excel).
- Billet « What's New in Microsoft Copilot, October 2026 » (30 oct. 2026) : vise les clients Microsoft 365 (pro), aucune mention de Premium (FV) → rien retenu.
- Outils spécialisés (Capsa Juniors, Dillion AI, Arch) : repérés dans la presse seulement, sources officielles non lues → reportés.

---

## 1. Claude Docs et Slides (Anthropic, toutes offres dont Pro)
| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | Claude Docs, Claude Slides (artefacts, modèles Docs / Slides / Design…) (Anthropic) |
| 2 | Nouveauté | « Create designs, decks, and docs in any conversation » ; documents vivants (titres, tableaux, onglets), Claude pose des questions, rédige, commente ses choix ; @Claude dans les commentaires (FV, notes de version, articles 17153992 et 16923645) |
| 3 | Date | 16 sept. 2026 (FV, notes de version) |
| 4 | Problème résolu | Documents de gouvernance et notes d'investissement récurrents, mis en forme à la main |
| 5 | Rôles visés | PDG, administrateur (présentations au conseil) ; investisseur PE, banquier (notes, premiers jets) |
| 6 | Cas concrets | Présentation trimestrielle au conseil (PDG, Ontario) ; note préliminaire au comité d'investissement à partir de notes anonymisées (PE, Québec) |
| 7 | Avant / après | Week-end de copier-coller → première version en une soirée (HY) |
| 8 | Maturité | Docs, Slides, Design : disponibles ; Sheets, Whiteboards : bêta (FV) |
| 9 | Canada | Aucune restriction régionale sur les pages (NT) ; Canada dans la politique des régions prises en charge d'Anthropic (FV, vérifié pour Productiv'IA ép. 1) |
| 10 | Plateformes | Web et Claude Desktop ; iOS et Android (créer, voir, modifier ; pas de changement de partage) ; Claude Code (FV) |
| 11 | Intégrations | Exports Docs : Word, PDF, Markdown, Google Docs ; Slides : PowerPoint, PDF, Google Slides modifiables ; graphiques depuis applications connectées (FV) |
| 12 | Prix | Inclus ; Docs « available on Free, Pro, Max, Ultra, Team, and Enterprise plans » (FV). Pro : 20 $/mois ou 17 $/mois en annuel (200 $ d'avance), devise non précisée ; prix CAD non vérifié (FV, claude.com/pricing) |
| 13 | Essai | Offre gratuite : Docs, Slides, Design (FV) |
| 14 | Limites | « counts toward your plan's usage limits » sans chiffre (FV) ; stockage d'artefact 100 Mo / 25 000 documents ; fichiers 20 Mo (FV) |
| 15 | Sécurité | Chaque modification attribuée (personne ou Claude) ; Claude n'agit que si une personne connectée le demande, dans la limite de ses droits (FV) |
| 16 | Confidentialité | Artefacts privés par défaut ; partage par lien (Free) ou invitation par courriel (Pro+) ; ouverture d'un document partagé : compte Claude requis (FV) |
| 17 | Entraînement | NT sur ces pages (réglage général du compte) |
| 18 | Stockage | Suppression définitive, pas de corbeille, retirée pour tous (FV) |
| 19 | Conformité | Docs « isn't covered by zero data retention » en chat et Cowork ; activité non enregistrée dans l'API de conformité (FV). Loi 25 / LPRPDE : NT |
| 20 | Limites techniques | Graphiques non mis à jour automatiquement ; nécessite « Cloud code execution and file creation » activé (Paramètres > Capacités) (FV) ; nombre max de diapositives NT |
| 21 | Limites opérationnelles | Compte Claude nécessaire pour les relecteurs (FV) |
| 22 | Risques | Mise en forme soignée qui masque une erreur de chiffre ; données confidentielles de transaction (HY) |
| 23 | Apprentissage | Faible |
| 24 | Intérêt | Élevé pour PDG et administrateurs ; moyen à élevé pour PE et banquiers (avec anonymisation) |
| 25 | Verdict | **À TESTER** |

## 2. Mode Plan de Copilot dans Excel (Microsoft, Microsoft 365 Premium)
| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | « Plan with Copilot » / mode Plan de Copilot dans Excel (Microsoft) |
| 2 | Nouveauté | « you can now choose to Plan with Copilot before taking action » ; plan à approuver, modifier ou compléter (FV, blogue Microsoft 365 du 25 juin 2026). Aide actuelle : modes Édition, Plan, Discussion ; recherche web avec citations ; import depuis d'autres classeurs ; compétences (FV, page « Get started with Copilot in Excel », mise à jour 25 nov. 2026) |
| 3 | Date | 25 juin 2026 (annonce, licences Microsoft 365 Copilot) (FV) ; date d'arrivée chez les abonnés grand public NT (IN) |
| 4 | Problème résolu | Laisser une IA modifier un classeur sans contrôle préalable |
| 5 | Rôles visés | Banquier, investisseur PE (contrôle de modèles) ; administrateur, PDG (analyse d'écarts) |
| 6 | Cas concrets | Contrôle du modèle du vendeur (banquier, Calgary) ; écarts budget / réel pour le comité d'audit (administratrice, Nouveau-Brunswick) |
| 7 | Avant / après | Journée d'analyste → balayage en minutes ; deux soirées → une heure de calcul (HY) |
| 8 | Maturité | « generally available for Microsoft 365 Copilot customers » (juin 2026) (FV) |
| 9 | Canada | Premium vendu au Canada avec prix CAD (FV) ; restriction régionale NT pour Copilot dans Excel (le blogue de janv. 2026 excluait UE et R.-U.) |
| 10 | Plateformes | Édition, Plan, Discussion : Windows, Mac, web ; iPad : Discussion et Plan ; iPhone, Android : Discussion (FV, FAQ) |
| 11 | Intégrations | OneDrive, SharePoint, fichiers locaux ; web avec citations (FV) |
| 12 | Prix | Premium : 27,00 $ CA/mois ou 270,00 $ CA/an ; Personnel 11,50 $ CA/mois ; Famille 14,50 $ CA/mois (FV, microsoft.com/en-ca). Copilot dans Excel : Premium « Extensive », Personnel/Famille « Higher than free » (FV) |
| 13 | Essai | NT |
| 14 | Limites | Usage « étendu », sans chiffre (FV) ; Personnel/Famille : forfait de crédits IA requis (FV, FAQ) |
| 15 | Sécurité | « you're in control of everything that's modified » (DÉ) ; modifications enregistrées visibles par tous ceux qui ont accès au fichier (FV) |
| 16 | Confidentialité | Historique consultable ; impossible de supprimer une conversation en particulier (FV, FAQ) ; comptes personnels : page de confidentialité Microsoft liée, non lue (NT) |
| 17 | Entraînement | NT |
| 18 | Stockage | Classeurs sur OneDrive / SharePoint ou local (FV) |
| 19 | Conformité | NT pour les comptes grand public ; Anthropic sous-traitant à activer côté entreprise (FV) |
| 20 | Limites techniques | Édition seulement si calcul « Automatique » ; Strict Open XML non pris en charge ; fichiers extraits dans SharePoint non pris en charge (FV, FAQ) |
| 21 | Limites opérationnelles | Sélecteur de modèle (Claude d'Anthropic, GPT d'OpenAI) : Premium ou licence commerciale ; choix valable pour la session (FV, FAQ). Français pris en charge ; performance possiblement moindre hors anglais (FV) |
| 22 | Risques | Anomalie non détectée ; usage d'un compte personnel pour des données de mandat (HY) |
| 23 | Apprentissage | Faible à moyen |
| 24 | Intérêt | Élevé pour tous les rôles qui vivent dans Excel |
| 25 | Verdict | **À TESTER** (abonnés Premium ; données internes ou anonymisées). Inclusion explicite du mode Plan dans Premium : **IN** (FAQ : Premium donne accès à Copilot dans Excel ; aide : mode Plan décrit sans restriction d'offre) |

## Sources officielles
- Anthropic, notes de version de Claude : https://support.claude.com/en/articles/12138966-release-notes
- Anthropic, What are artifacts and how do I use them? : https://support.claude.com/en/articles/17153992
- Anthropic, Get started with Claude Docs : https://support.claude.com/en/articles/16923645
- Anthropic, tarifs : https://claude.com/pricing
- Microsoft 365 Blog, Copilot in Excel built for the era of Frontier Finance (25 juin 2026) : https://www.microsoft.com/en-us/microsoft-365/blog/2026/06/25/copilot-in-excel-built-for-the-era-of-frontier-finance/
- Microsoft Support, Get started with Copilot in Excel : https://support.microsoft.com/en-us/excel/copilot/get-started-with-copilot-in-excel
- Microsoft Support, Frequently asked questions about Copilot in Excel : https://support.microsoft.com/en-gb/excel/copilot/frequently-asked-questions-about-copilot-in-excel
- Microsoft Canada, comparer les offres Microsoft 365 : https://www.microsoft.com/en-ca/microsoft-365/buy/compare-all-microsoft-365-products
- Presse (repérage seulement) : Computerworld, 27 juin 2026.
