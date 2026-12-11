# Deal'IA, épisode 7 : fiches d'analyse et sources

Recherche faite le 9 décembre 2026 (heure de l'Est). Fenêtre d'antériorité : 9 juin 2026 → 9 décembre 2026.
Étiquettes : **FV** fait vérifié (source officielle lue), **DÉ** déclaration de l'éditeur, **RI** résultat indépendant, **CA** calcul, **HY** hypothèse, **IN** incertitude, **NT** non trouvé dans les sources consultées.
Tous les cas pratiques de l'épisode sont des exemples fictifs ; les gains de temps sont des hypothèses (HY).

## Candidats écartés
- Intuit QuickBooks dans Claude (8 déc. 2026, GA) : catégorisation, rapprochements, factures, état des résultats et flux de trésorerie ; lecture et mise à jour du grand livre ; « available in the United States for all plans on web and desktop » (FV, changelog et centre d'aide 18795823) → écarté : non offert au Canada. À revoir si ouverture au Canada.
- Salesforce dans Claude (15 sept. 2026, bêta) : comptes, occasions, pipeline sous les permissions Salesforce ; 37 compétences ; approbation de chaque modification ; « all paid plans » mais accès « for organizations Salesforce approves through its beta sign-up », connexion par un administrateur (FV) → écarté : pas activable seul par un abonné Pro.
- Claude Tag dans Slack, GA (8 déc. 2026) : Team et Enterprise seulement (FV) → hors cible.
- Connecteurs interactifs ouvrant l'outil entier (10 nov. 2026, toutes offres) : aucun connecteur nommé (FV) → trop vague pour un cas pratique.
- Microsoft : « Create and edit skills in Copilot » (support.microsoft.com, mis à jour le 19 nov. 2026) : « Skills are currently available only to users with Microsoft Copilot (Premium) » ; pas de mention de Microsoft 365 Premium grand public ni des licences pro (FV) → inclusion grand public : IN. « Record a skill » dans Excel (page datée du 2 déc. 2026) : « rolling out to production », compétences rangées dans OneDrive, une seule capture à la fois ; aucune offre ni plateforme indiquée (FV) → IN. Page Microsoft 365 Premium inchangée depuis le 8 oct. 2026 (FV) → écarté faute de confirmation Premium.
- Perplexity, ChatGPT, Gemini : aucune nouveauté vérifiée sur source officielle sans équivalent dans Claude Pro trouvée lors de cette veille (recherche web, résultats de presse seulement) → rien retenu.
- Notes de version Claude du 1er au 8 déc. 2026 (Terraform, contrôle mobile, étiquettes de sensibilité, Claude Science, AWS AI Factories, Apple Watch, auto-connexion, page Plugins Enterprise, politique d'utilisation) : hors cible, organisations seulement ou déjà écartés.

---

## 1. Claude for Small Business, mise à jour de septembre (Anthropic, Pro et offres payantes)
| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | Claude for Small Business (plugin), Anthropic |
| 2 | Nouveauté | Mise à jour : « now includes 43 workflows and 27 more integrations with tools owners already use » (FV, changelog 15 sept. 2026) ; 37 connecteurs partenaires nommés dans le billet, dont Intuit QuickBooks, Xero, Zoho Books, NetSuite, Stripe, Square, PayPal, Ramp, Expensify, Gusto, HubSpot, Salesforce, Docusign, Microsoft 365, Google Drive (FV) |
| 3 | Date | Mise à jour : 15 sept. 2026 (FV) ; lancement initial : 13 mai 2026, hors fenêtre (FV) |
| 4 | Problème résolu | Tâches de gestion courantes d'une PME sans direction financière : trésorerie, clôture, factures, paie, rapports (DÉ) |
| 5 | Rôles visés | PDG de PME ; investisseur PE (société de portefeuille) ; administrateur (lecture du paquet mensuel) |
| 6 | Cas concrets | Prévision de trésorerie hebdomadaire 90 jours avant la rencontre avec la banque à charte, marge de crédit saisonnière (PDG, Winnipeg, fictif) ; clôture mensuelle et page de synthèse pour le conseil dans le plan des 100 jours (investisseuse PE, Calgary ; cible en Saskatchewan, fictif) |
| 7 | Avant / après | Une journée de tableur → environ 1 h avec vérifications, puis mise à jour hebdomadaire (HY) ; paquet mensuel en ~6 semaines → ~10 jours (HY) |
| 8 | Maturité | « Generally available » (FV) |
| 9 | Canada | Claude offert au Canada (FV, ép. 1, pays pris en charge) ; disponibilité des intégrations au Canada : NT (IN) ; le nouveau plugin Intuit QuickBooks du 8 déc. est réservé aux États-Unis (FV) ; tâche `/tax-prep` orientée États-Unis (« quarterly taxes or a 1099 list ») (FV) |
| 10 | Plateformes | Claude sur le web et application de bureau (FV, tutoriel) ; fonctionne dans Cowork (FV, changelog) |
| 11 | Intégrations | 37 connecteurs partenaires nommés (FV) ; `build-connector` pour les outils sans connecteur officiel (FV) |
| 12 | Prix | Inclus : « You'll need a Pro, Max, Ultra, Team, or Enterprise plan » (FV, tutoriel) ; « Pro for one person, Team for a business with more than one » (FV, page solution) ; prix CAD de Pro non vérifié (NT) ; certaines fonctions peuvent exiger un forfait supérieur dans l'outil connecté (FV) |
| 13 | Essai | NT |
| 14 | Limites ou quotas | Limites d'utilisation propres au plugin : NT |
| 15 | Sécurité | « Every workflow starts in approval mode » ; « You approve before anything sends, posts, or pays » ; permissions logicielles existantes maintenues (FV) |
| 16 | Confidentialité | Claude ne voit que ce que le compte voit déjà dans chaque outil (FV) |
| 17 | Entraînement | Billet : « By default, we don't train on your business data on Team and Enterprise plans » (DÉ) ; tutoriel : « Anthropic says it doesn't train Claude on your business data » sans préciser l'offre (DÉ) → pour Pro : IN, vérifier le réglage de confidentialité du compte |
| 18 | Stockage | NT (localisation) |
| 19 | Conformité | Loi 25 / LPRPDE : NT |
| 20 | Limites techniques | Ratios bancaires : définition contractuelle à fournir (HY) ; qualité dépendante de la tenue des livres (HY) |
| 21 | Limites opérationnelles | Team recommandé pour plusieurs utilisateurs (FV) ; fiscalité canadienne non couverte (IN) |
| 22 | Risques | Écritures comptables passées sans validation après une acquisition (ajustement de prix, prêteur) ; synthèse prise pour un avis comptable ; trois définitions de BAIIA différentes (HY) |
| 23 | Apprentissage | Faible à moyen |
| 24 | Intérêt | Élevé pour le PDG de PME et l'investisseur accompagnant une société sans directeur financier |
| 25 | Verdict | **À TESTER** (données fictives d'abord ; vérifier les connecteurs depuis le Canada) |

## 2. Utilisation de l'ordinateur en arrière-plan (Anthropic, Pro et Max, bêta)
| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | Computer use, Background mode (Anthropic) |
| 2 | Nouveauté | Claude clique, tape et ouvre des applications pendant que l'utilisateur travaille dans une autre fenêtre ; l'ancien mode devient « Full control » (FV, changelog) |
| 3 | Date | 2 sept. 2026, bêta (FV) |
| 4 | Problème résolu | Tâches sans connecteur : tableau de bord interne, vieux portail (DÉ) |
| 5 | Rôles visés | PDG de PME (vieux logiciels) ; déconseillé à l'investisseur et au banquier sur salle de données (HY) |
| 6 | Cas concrets | Recopie du rapport de production mensuel d'un vieux logiciel vers le classeur du conseil, sur copie de test (PDG, Moncton, fictif) |
| 7 | Avant / après | Demi-journée par mois → demi-heure de contrôle (HY) |
| 8 | Maturité | Bêta (FV) |
| 9 | Canada | Aucune restriction mentionnée (NT) |
| 10 | Plateformes | Changelog : application de bureau macOS ; centre d'aide : Claude Desktop macOS et Windows ; arrière-plan par défaut sur macOS 15+ (FV) |
| 11 | Intégrations | Toute application de bureau autorisée (FV) |
| 12 | Prix | Changelog : bêta Pro et Max ; centre d'aide : Pro, Max, Ultra ; Team/Enterprise : bêta à activer par le propriétaire (FV) ; prix CAD de Pro non vérifié (NT) |
| 13 | Essai | NT |
| 14 | Limites ou quotas | Ordinateur éveillé et Claude Desktop ouvert ; tâches complexes à reprendre ; plus lent qu'un connecteur (FV) |
| 15 | Sécurité | Permission par application, valable pour la session (fin après 2 h d'inactivité ou 24 h max) ; navigateurs et beaucoup d'applications de placement, courtage et cryptomonnaies : vue seulement ; terminaux : pas de saisie ; banque, santé, gouvernement : accès déconseillé ; pas de bac à sable ; peut modifier ou supprimer des fichiers hors dossiers connectés ; « no safeguards are perfect » (FV) |
| 16 | Confidentialité | Captures d'écran enregistrées avec la conversation ; Anthropic peut garder une copie de la dernière capture pour le contrôle automatique des actions (FV) ; déconseillé pour dossiers financiers, médicaux ou personnels sensibles (FV) |
| 17 | Entraînement | NT pour les captures |
| 18 | Stockage | Captures « saved with the chat, task, or session » (FV) ; localisation NT |
| 19 | Conformité | NT |
| 20 | Limites techniques | Écrans inattendus, contagion entre applications (lien de courriel ouvrant le navigateur) (FV) |
| 21 | Limites opérationnelles | Interrompre avec Stop ; liste de blocage dans les réglages (FV) |
| 22 | Risques | Données confidentielles dans les captures ; extraction automatisée interdite par les conditions des salles de données (HY) |
| 23 | Apprentissage | Moyen |
| 24 | Intérêt | Faible pour les données de transaction ; moyen pour des données de production peu sensibles |
| 25 | Verdict | **PAS PRIORITAIRE** |

## Sources consultées
- Anthropic, Claude for Small Business adds 27 integrations (15 sept. 2026) : https://claude.com/changelog/claude-for-small-business-27-integrations
- Anthropic, Claude for Small Business launches new workflows, integrations, and training programs (15 sept. 2026) : https://claude.com/resources/articles/claude-for-small-business-launches-new-workflows-integrations-and-training-programs
- Anthropic, How to install the Claude for Small Business plugin (tutoriel) : https://academy.claude.com/tutorials/how-to-install-the-claude-for-small-business-plugin
- Anthropic, page de la solution Small Business : https://claude.com/solutions/small-business
- Anthropic, Claude for Small Business is now available (13 mai 2026) : https://claude.com/changelog/claude-for-small-business
- Anthropic, Background mode for computer use (2 sept. 2026) : https://claude.com/changelog/computer-use-background-mode
- Anthropic, Let Claude use your computer in Cowork (centre d'aide) : https://support.claude.com/en/articles/14128542-let-claude-use-your-computer-in-cowork
- Anthropic, Intuit QuickBooks in Claude (8 déc. 2026) : https://claude.com/changelog/intuit-quickbooks-in-claude ; centre d'aide : https://support.claude.com/en/articles/18795823
- Anthropic, Salesforce in Claude (15 sept. 2026) : https://claude.com/changelog/salesforce-in-claude-beta
- Anthropic, Claude, notes de version (pages 1 à 8) : https://claude.com/changelog
- Microsoft, Create and edit skills in Copilot : https://support.microsoft.com/en-us/microsoft-365-copilot/create-edit-skills-copilot
- Microsoft, Record a skill in Copilot in Excel : https://support.microsoft.com/excel/copilot/copilot-in-excel-record-a-skill
- Microsoft, Introducing Microsoft 365 Premium : https://support.microsoft.com/en-us/microsoft-365-premium
