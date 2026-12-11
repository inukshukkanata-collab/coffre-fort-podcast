# Deal'IA, épisode 5 : fiches d'analyse et sources

Recherche faite le 7 décembre 2026 (heure de l'Est). Fenêtre d'antériorité : 7 juin 2026 → 7 décembre 2026.
Étiquettes : **FV** fait vérifié (source officielle lue), **DÉ** déclaration de l'éditeur, **RI** résultat indépendant, **CA** calcul, **HY** hypothèse, **IN** incertitude, **NT** non trouvé dans les sources consultées.
Tous les cas pratiques de l'épisode sont des exemples fictifs ; les gains de temps sont des hypothèses (HY).

## Candidats écartés
- Claude for Manufacturing (12 nov. 2026) : plugin de 17 compétences et 4 connecteurs (Autodesk Fusion, Infor, Microsoft 365, Oracle NetSuite) ; « on Team and Enterprise plans » (FV) → pas dans Pro, écarté (piste si l'offre s'élargit).
- Claude Duet (21 oct. 2026) : aperçu de recherche, liste d'attente, « starting with US Pro, Max, and Ultra subscribers » (FV) → non disponible au Canada.
- Personal Finance in Claude (5 nov. 2026) : bêta, Pro/Max/Ultra « in the US » (FV) → non disponible au Canada, hors sujet.
- Claude Meetings (12 nov. 2026) : Team/Enterprise (déjà écarté, ép. 4).
- Interactive connectors (10 nov. 2026) : traité par une autre émission du dépôt ; peu de valeur propre pour les rôles visés cette semaine.
- Microsoft : récapitulatifs de décembre (Workspaces, Office dans Copilot, enregistrement de compétence dans Excel, Brand Kit) visent les comptes professionnels ou ne nomment pas l'offre grand public (presse de repérage + absence de mention Premium) → écartés faute de confirmation officielle pour Premium.
- Notes de version Claude du 24 nov. au 4 déc. 2026 (organisations, développeurs, API, Apple Watch) : hors cible.

---

## 1. Pièces jointes Gmail dans Claude (Anthropic, Pro et offres payantes)
| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | Connecteur Gmail de Claude, ouverture des pièces jointes (Anthropic) |
| 2 | Nouveauté | « Claude can now download a file attached to one of your emails, like a PDF or Office file, through the Gmail connector, then read or work with it » (FV, changelog) |
| 3 | Date | 12 nov. 2026, disponibilité générale (FV) |
| 4 | Problème résolu | Ouvrir et analyser des pièces jointes sans les télécharger puis les recharger |
| 5 | Rôles visés | Investisseur PE ; PDG ; banquier |
| 6 | Cas concrets | Tri des teasers reçus (investisseur, Winnipeg, fictif) ; comparaison de deux propositions de financement, banque à charte et BDC (PDG, Saint-Hyacinthe, fictif) ; liste d'acheteurs stratégiques à partir de documents publics (banquier, mention) |
| 7 | Avant / après | Une soirée par semaine → quelques minutes + 30 min de vérification (HY) |
| 8 | Maturité | Disponibilité générale (FV) |
| 9 | Canada | Aucune restriction régionale sur les pages (NT) ; Canada pris en charge par Anthropic (FV, ép. 1) |
| 10 | Plateformes | Claude et Claude Desktop (FV, page d'aide) |
| 11 | Intégrations | Gmail : recherche, lecture, brouillons, envoi/réponse/transfert avec approbation par défaut, libellés (FV) |
| 12 | Prix | « This works on Pro, Max, Ultra, Team, and Enterprise plans » (FV) ; Pro : 20 $/mois ou 17 $/mois en annuel, devise non précisée ; prix CAD non vérifié (FV, ép. 1) |
| 13 | Essai | NT |
| 14 | Limites | Pièces jointes d'environ 12 Mo au plus (FV) ; exécution de code et création de fichiers requises en conversation (FV) ; filtres Gmail avancés parfois non pris en charge ; quotas d'API Google (FV) |
| 15 | Sécurité | Chiffrement au repos et en transit (DÉ) ; actions d'écriture soumises à approbation par défaut (FV) |
| 16 | Confidentialité | Données récupérées conservées avec la conversation, supprimées avec elle (FV) |
| 17 | Entraînement | « We do not train our models on your Gmail, Drive, or Calendar connector data » (DÉ) ; nuance : en offre grand public avec amélioration des modèles activée, contenu copié ou réponses reprenant des informations précises peuvent servir (FV) |
| 18 | Stockage | Serveurs d'Anthropic (FV) ; localisation : NT |
| 19 | Conformité | Loi 25 / LPRPDE : NT |
| 20 | Limites techniques | Pièces jointes volumineuses ou envoyées sous forme de lien non couvertes (FV pour la taille ; HY pour les liens) ; types de fichiers Gmail non listés (NT) |
| 21 | Limites opérationnelles | Team/Enterprise : activation par un propriétaire ; non offert quand l'organisation bloque la lecture des courriels (FV) |
| 22 | Risques | Chiffres « ajustés » confondus avec le BAIIA comptable (HY) ; documents sous entente de confidentialité versés dans un compte personnel (HY) ; oubli de pièces jointes (HY) |
| 23 | Apprentissage | Faible |
| 24 | Intérêt | Élevé pour le tri du flux de dossiers |
| 25 | Verdict | **À TESTER** |

## 2. Artefacts installés comme applications de bureau (Anthropic, toutes offres, bêta)
| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | Install Claude artifacts as apps (Anthropic) |
| 2 | Nouveauté | « Install a Claude artifact as a desktop app on Mac or Windows, with its own icon and window » ; menu « Install as app » (FV, changelog) |
| 3 | Date | 24 nov. 2026, bêta (FV) |
| 4 | Problème résolu | Transformer un petit outil fait dans Claude en application utilisable au quotidien |
| 5 | Rôles visés | PDG ; investisseur PE ; administrateur (piste) |
| 6 | Cas concrets | Suivi de deux ratios bancaires (PDG, Saskatoon, fictif) ; suivi des échéances de dossiers avec noms de code (associée, Toronto, fictif) |
| 7 | Avant / après | Une demi-journée par trimestre → tableau prêt après validation (HY) ; baisse du risque d'oubli (HY) |
| 8 | Maturité | Bêta (FV) |
| 9 | Canada | Aucune restriction régionale (NT) ; Canada pris en charge (FV, ép. 1) |
| 10 | Plateformes | Claude Desktop sur Mac et Windows (FV, changelog) ; Linux aussi (FV, page d'aide) ; pas web ni mobile (FV) |
| 11 | Intégrations | Raccourcis clavier globaux, icône de barre des menus, notifications, fenêtres flottantes, sur permission (FV) ; « Full access to this computer » : programmes et fichiers sans demander (FV) |
| 12 | Prix | « available on all plans » (FV, changelog) ; « Free, Pro, Max, Ultra, Team, and Enterprise » (FV, page d'aide) ; prix CAD de Pro non vérifié |
| 13 | Essai | Offre gratuite incluse (FV) |
| 14 | Limites | Requêtes de l'application comptées dans les limites d'utilisation (FV) ; en ligne et connecté pour ouvrir (FV) ; artefacts Docs/Slides/Sheets, anciens artefacts et artefacts vivants de Cowork non installables (FV) |
| 15 | Sécurité | « Anthropic doesn't review apps before you install them » ; avertissement pour auteurs externes ou inconnus (FV) |
| 16 | Confidentialité | Non couvert par la conservation zéro des données (FV) |
| 17 | Entraînement | NT |
| 18 | Stockage | Lieu de conservation des données saisies : NT (IN) |
| 19 | Conformité | Non offert aux organisations HIPAA (FV) ; Loi 25 / LPRPDE : NT |
| 20 | Limites techniques | Sur macOS, Claude voit l'application pendant l'utilisation de l'ordinateur sans pouvoir cliquer (FV) |
| 21 | Limites opérationnelles | Team : activé par défaut, accès complet désactivé jusqu'à l'administrateur ; Enterprise : désactivé jusqu'au propriétaire (FV) |
| 22 | Risques | Calcul faux ou définition de ratio inexacte (HY) ; accès complet accordé sans besoin (HY) ; prolifération d'outils non approuvés (HY) |
| 23 | Apprentissage | Moyen (tester, valider, gérer les permissions) |
| 24 | Intérêt | Moyen à élevé pour les petits suivis |
| 25 | Verdict | **À TESTER** (avec prudence, données fictives) |

## 3. Retour sur Cowork dans Copilot : limite hebdomadaire au Canada (Microsoft, Premium et Pro)
Élément déjà traité à l'épisode 2 (À SURVEILLER) ; nouveauté réelle : confirmation officielle de la limite au Canada et absence de crédits.
| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | Cowork (préversion) et Code (à venir) dans l'application Copilot, Microsoft |
| 2 | Nouveauté | « Beginning December 1, 2026, Cowork (preview) and Code (coming soon) in the Copilot app will have a weekly usage limit » pour Premium et Pro aux États-Unis et au Canada (FV) |
| 3 | Date | 1er déc. 2026 ; page mise à jour le 3 déc. 2026 (FV) |
| 4 | Problème résolu | Transparence sur la capacité de l'agent |
| 5 | Rôles visés | PDG (rapport hebdomadaire du plan des 100 jours, ép. 2) |
| 6 | Cas concrets | Planifier les tâches récurrentes en début de semaine (HY) |
| 7 | Avant / après | Sans objet |
| 8 | Maturité | Préversion (FV) |
| 9 | Canada | Limite applicable au Canada ; crédits Copilot « available only in the United States at this time » (FV) |
| 10 | Plateformes | Application Copilot (FV) |
| 11 | Intégrations | Voir ép. 2 |
| 12 | Prix | Inclus dans Premium et Pro ; « Microsoft 365 Pro includes a higher weekly limit than Microsoft 365 Premium » (FV) ; prix CAD : NT |
| 13 | Essai | NT |
| 14 | Limites | Chiffre de la limite non publié (NT) ; réinitialisation tous les 7 jours (FV) |
| 15 | Sécurité | Voir ép. 2 |
| 16 | Confidentialité | Voir ép. 2 |
| 17 | Entraînement | NT |
| 18 | Stockage | NT |
| 19 | Conformité | NT |
| 20 | Limites techniques | Aucune recharge au Canada (FV) |
| 21 | Limites opérationnelles | Personnel et Famille : « no change » (FV) |
| 22 | Risques | Limite atteinte avant une tâche importante (HY) |
| 23 | Apprentissage | Faible |
| 24 | Intérêt | Moyen |
| 25 | Verdict | **À SURVEILLER** |

## Sources consultées
- Anthropic, Work with your Gmail attachments in Claude (12 nov. 2026) : https://claude.com/changelog/claude-reads-gmail-attachments
- Anthropic, Use Google Workspace connectors (centre d'aide) : https://support.claude.com/en/articles/10166901-use-google-workspace-connectors
- Anthropic, Install Claude artifacts as apps (24 nov. 2026) : https://claude.com/changelog/install-claude-artifacts-as-apps
- Anthropic, page d'aide sur l'installation des artefacts comme applications : https://support.claude.com/en/articles/18516354
- Anthropic, Claude for Manufacturing (12 nov. 2026) : https://claude.com/changelog/claude-for-manufacturing
- Anthropic, Claude, notes de version (pages 1 à 6) : https://claude.com/changelog
- Anthropic, tarifs : https://claude.com/pricing
- Microsoft, Understand AI usage and Copilot Credits in Microsoft 365 : https://support.microsoft.com/en-us/microsoft-365-copilot/understand-copilot-credits-microsoft-365
- Repérage seulement (presse) : https://www.windowsmode.com/new-microsoft-copilot-features/
