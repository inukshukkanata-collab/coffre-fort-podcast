# Productiv'IA, épisode 4 : fiches d'analyse et sources

Recherche faite le 4 décembre 2026 (heure de l'Est). Fenêtre d'antériorité : 4 juin 2026 → 4 décembre 2026. Application de la ligne éditoriale du 3 décembre 2026 et de l'ajout du 4 décembre (toujours 5 éléments : nouveautés d'abord, puis astuces Claude Pro / Copilot Premium).
Étiquettes : **FV** fait vérifié (source officielle lue), **DÉ** déclaration de l'éditeur, **RI** résultat indépendant, **CA** calcul, **HY** hypothèse, **IN** incertitude, **NT** non trouvé dans les sources consultées.

Composition : 3 nouveautés (Claude Pro) + 2 astuces (Copilot dans Microsoft 365 Premium / Personnel / Famille). Aucune nouveauté grand public Copilot de moins de 6 mois non déjà traitée trouvée sur les pages officielles (les billets « What's New in Microsoft Copilot » d'octobre et novembre 2026 visent les comptes professionnels).

## Candidats écartés
- Claude Personal Finance (bêta, Pro, Max, Ultra) : « You can link US banks only » (FV) → indisponible au Canada ; de plus contraire à l'esprit de l'émission (connexion à des institutions financières).
- Claude Meetings (bêta, 12 nov. 2026) : Team et Enterprise seulement ; Pro non mentionné (FV).
- Cartes quiz, traduction et liens sur mobile ; récapitulatif mensuel sur mobile (24 nov. 2026) : mises à jour mineures.
- Page Plugins unique (20 nov. 2026) : réorganisation de l'interface, mineure.
- Perplexity Computer inclus chaque semaine dans Pro (25 nov. 2026, FV) : équivalent dans Claude Pro (Cowork) et Copilot Premium (Cowork) ; pays et prix non indiqués (NT).
- Copilot, aperçus audio dans OneDrive : « available in English only for now » (FV) → écarté pour un public francophone ; inclusion Premium grand public non claire.
- Copilot (pro) : édition directe Word/Excel/PowerPoint dans l'application Copilot, Workspaces, Autopilot, Projects : comptes professionnels (FV, billets techcommunity oct. et nov. 2026).

---

## 1. Claude lit les pièces jointes Gmail (Anthropic, Claude Pro) — NOUVEAUTÉ
| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | « Work with your Gmail attachments in Claude » (Anthropic) |
| 2 | Nouveauté | Via le connecteur Gmail, Claude télécharge une pièce jointe (ex. « a PDF or Office file ») et la lit ou la traite (FV) |
| 3 | Date | 12 nov. 2026, disponibilité générale (FV, journal des modifications) |
| 4 | Problème résolu | Paperasse dispersée en pièces jointes (reçus, factures) |
| 5 | Cible | Pro, Max, Ultra, Team, Enterprise ; gratuit non mentionné (FV) |
| 6 | Cas concrets | Tableau des reçus de dons et frais médicaux ; comparaison de deux factures |
| 7 | Avant / après | Ouverture manuelle de chaque PDF → tableau généré et vérifié par échantillon (HY) |
| 8 | Maturité | Disponibilité générale (FV) |
| 9 | Canada | Aucune restriction régionale mentionnée (NT) ; Canada dans la politique des régions d'Anthropic (FV, ép. 1) |
| 10 | Plateformes | Conversation Claude ; liste détaillée NT |
| 11 | Intégrations | Connecteur Gmail ; exécution de code et création de fichiers à activer (FV) |
| 12 | Prix | Inclus dans Pro ; Pro 20 $/mois, devise non précisée, prix CAD non vérifié (FV, ép. 1) |
| 13 | Essai | NT |
| 14 | Limites | Types de fichiers complets et taille maximale NT |
| 15 | Sécurité | Indisponible quand une organisation bloque la lecture des courriels ou exige une approbation (FV) |
| 16 | Confidentialité | Rien de spécifique (NT) ; règles générales du compte |
| 17 | Entraînement | NT pour cette fonction ; réglages de confidentialité du compte (HY) |
| 18 | Stockage | NT |
| 19 | Conformité | NT |
| 20 | Limites techniques | PDF numérisés de mauvaise qualité mal lus (HY) |
| 21 | Limites opérationnelles | Recherche par mots-clés peut manquer des reçus (HY) |
| 22 | Risques | Prendre un tri pour un conseil fiscal (HY) ; envoi de documents sensibles |
| 23 | Apprentissage | Faible (HY) |
| 24 | Intérêt | Élevé pour la paperasse personnelle (HY) |
| 25 | Verdict | **À TESTER** |

## 2. Claude pour Outlook, disponibilité générale (Anthropic, Claude Pro) — NOUVEAUTÉ
| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | Claude for Outlook (complément Outlook, Anthropic) |
| 2 | Nouveauté | Sortie de la bêta publique ; boîte de réception et agenda (FV) |
| 3 | Date | 17 nov. 2026 (FV, journal des modifications « out of public beta ») ; début de la bêta NT |
| 4 | Problème résolu | Tri, résumé de fils avec citations, brouillons dans son style, créneaux, lecture des pièces jointes .docx/.xlsx (FV, documentation) |
| 5 | Cible | « all paid plans » ; documentation : Pro, Max, Team, Enterprise (FV). Texte orienté professionnels (FV) |
| 6 | Cas concrets | Fil de rénovation (décisions, points ouverts, engagements) ; créneau de réunion (retiré à l'oral faute de temps) |
| 7 | Avant / après | Relecture d'un fil de 40 courriels → résumé cité (HY) |
| 8 | Maturité | Disponibilité générale (journal) ; la documentation porte encore la mention « currently in beta » (FV, IN sur la mise à jour de la page) |
| 9 | Canada | Aucune restriction régionale mentionnée (NT) |
| 10 | Plateformes | Outlook web ; nouvel et ancien Outlook Windows et Outlook Mac avec abonnement Microsoft 365 ; pas iOS ni Android ; pas Outlook 2016/2019 perpétuels ni Exchange sur site (FV) |
| 11 | Intégrations | Microsoft Graph ; contexte partagé avec Claude pour Excel, PowerPoint, Word (FV) |
| 12 | Prix | Inclus dans les offres payantes ; Pro 20 $/mois, devise non précisée, CAD non vérifié |
| 13 | Essai | NT |
| 14 | Limites | PDF joints non lus directement (FV) ; perte d'historique signalée sur Windows après les mises à jour Microsoft 365 de sept.-oct. 2026 (FV) |
| 15 | Sécurité | N'envoie jamais seul, pas de permission Mail.Send, brouillons non envoyés (FV) ; avertissement sur l'injection d'instructions dans les courriels (FV) |
| 16 | Confidentialité | Jeton Graph reste dans le navigateur, jamais envoyé à Anthropic (DÉ) ; contenu lu envoyé à api.anthropic.com (FV) ; pas de copie ni d'index de la boîte côté serveur (DÉ) |
| 17 | Entraînement | NT |
| 18 | Stockage | Entrées et sorties supprimées sous 30 jours, sauf exceptions (DÉ) ; historique local (IndexedDB) dans le navigateur (FV) |
| 19 | Conformité | Pro, Max, Team : pas d'export d'audit (FV) |
| 20 | Limites techniques | Boîte sur Exchange Online via Microsoft 365 obligatoire (FV) ; comptes personnels Outlook.com/Hotmail non mentionnés (NT → IN) |
| 21 | Limites opérationnelles | Consentement administrateur pour les organisations (FV) |
| 22 | Risques | Injection d'instructions ; destinataires erronés (FV, recommandations de la documentation) |
| 23 | Apprentissage | Faible (HY) |
| 24 | Intérêt | Élevé pour une boîte Microsoft 365 ; incertain pour les comptes personnels |
| 25 | Verdict | **À TESTER** (boîte Microsoft 365 / Exchange Online) ; **À SURVEILLER** (comptes personnels Outlook.com) |

## 3. Claude Design intégré à Claude (Anthropic, toutes offres dont Pro) — NOUVEAUTÉ
| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | Claude Design (Anthropic) |
| 2 | Nouveauté | Passe du site séparé à Claude, comme type d'artefact, « on every plan » (FV) |
| 3 | Date | 1er déc. 2026 (FV) ; site séparé fermé le 14 déc. 2026 (FV) ; lancement initial de Design : date NT (antérieur) |
| 4 | Problème résolu | Créer designs, prototypes interactifs, documents d'une page par la discussion (FV, article 14604416) |
| 5 | Cible | Free, Pro, Max, Ultra, Team, Enterprise (FV) |
| 6 | Cas concrets | Fiche d'une page d'une réunion de famille avec partage des coûts ; diaporama du bilan des dépenses (retiré à l'oral faute de temps) |
| 7 | Avant / après | Courriel touffu → PDF d'une page (HY) |
| 8 | Maturité | Pas d'historique de versions ; coédition basique ; commentaires parfois invisibles (FV) |
| 9 | Canada | Aucune restriction mentionnée (NT) |
| 10 | Plateformes | Conversation, onglet Artefacts (tuile Design), Claude Code (/design), iOS et Android (FV) |
| 11 | Intégrations | Exportation PDF, PPTX, Google Slides, HTML autonome, .zip ; envoi vers Canva ; transfert à Claude Code (FV) |
| 12 | Prix | Inclus ; même réserve de limites que le reste de Claude (FV) |
| 13 | Essai | Offre gratuite incluse (FV) |
| 14 | Limites | Design indisponible jusqu'à la remise à zéro des limites (FV) |
| 15 | Sécurité | NT |
| 16 | Confidentialité | Rien de spécifique (NT) ; projets déplacés non couverts par le BAA, artefacts hors ZDR (FV, organisations) |
| 17 | Entraînement | NT |
| 18 | Stockage | Déplacement irréversible ; conversations et commentaires non transférés (FV) |
| 19 | Conformité | Voir 16 |
| 20 | Limites techniques | Gros dépôts de code : lenteurs (FV) |
| 21 | Limites opérationnelles | Partage non modifiable depuis les applications mobiles (FV) |
| 22 | Risques | Erreurs de calcul ou d'adresse dans un visuel soigné (HY) ; calcul vérifié : 750 / 6 = 125 $ (CA) |
| 23 | Apprentissage | Faible (HY) |
| 24 | Intérêt | Moyen à élevé grâce aux exportations (HY) |
| 25 | Verdict | **À TESTER** |

## 4. ASTUCE : Analyst pour analyser un relevé bancaire CSV (Microsoft, Microsoft 365 Premium)
| Critère | Analyse |
|---|---|
| Offre | Analyst « Not available » dans Personnel et Famille, « Extensive usage » dans Premium (FV, page « How AI usage works across Microsoft 365 subscriptions for individuals », mise à jour déc. 2026) |
| Date | Inclus dans Premium depuis le lancement de l'offre, 1er oct. 2025 (FV, ép. 1) → astuce, pas une nouveauté |
| Mode d'emploi | Copilot > Accueil > Insights > Analyser des données ; bouton + pour joindre (appareil ou OneDrive) (FV, « Use Analyst for deep data analysis ») |
| Capacités | « calculate statistics, identify trends, and show outliers », graphiques et tableaux (FV) |
| Cas | Relevé CSV téléchargé à la main (sans connexion bancaire), numéro de compte retiré, catégories, totaux, récurrents |
| Prix / Canada | Premium 27 $ CA par mois (FV, page canadienne, ép. 1) |
| Confidentialité | Section dédiée NT ; fichier envoyé à Microsoft pour l'analyse (HY raisonnable) |
| Limites | Taille et nombre de lignes NT ; la page d'aide ne mentionne pas explicitement les comptes personnels (NT) |
| Risques | Virements internes comptés comme dépenses (HY) ; pas un conseil financier personnalisé |
| Verdict | **À TESTER** (abonnés Premium) |

## 5. ASTUCE : Copilot dans Outlook pour rattraper un long fil (Microsoft, Personnel, Famille, Premium)
| Critère | Analyse |
|---|---|
| Offre | « quickly write great emails with the right tone and catch up on long email threads in Outlook » (FV, FAQ Copilot dans les abonnements Microsoft 365) ; résumé d'une discussion par courriel (FV, page « Copilot in Microsoft 365 Personal, Family, and Premium ») |
| Réserve | Fonctions d'IA de Word, Excel, PowerPoint, Outlook réservées au titulaire, non partageables en Famille et Premium (FV) |
| Date | Fonction établie (pas une nouveauté) |
| Cas | Fil du comité de parents : résumé, tâche confiée, réponse rédigée |
| Prix / Canada | Selon l'abonnement ; Premium 27 $ CA par mois (FV, ép. 1) |
| Confidentialité | NT pour cette fonction |
| Limites | Langues et versions d'Outlook NT ; utilisation comptée dans les limites d'IA (FV) |
| Verdict | **À TESTER** (titulaires d'un abonnement Personnel, Famille ou Premium) |

## Sources
- Anthropic, journal des modifications : https://claude.com/changelog
- Anthropic, Work with your Gmail attachments in Claude : https://claude.com/changelog/claude-reads-gmail-attachments
- Anthropic, Claude for Outlook is now generally available : https://claude.com/changelog/claude-for-outlook-generally-available
- Anthropic, Use Claude for Outlook (documentation) : https://claude.com/docs/office-agents/outlook
- Anthropic, Claude Design has moved into Claude : https://claude.com/changelog/claude-design-has-moved-into-claude
- Anthropic, Get started with Claude Design : https://support.claude.com/en/articles/14604416-get-started-with-claude-design
- Anthropic, Move from standalone Claude Design to Claude : https://support.claude.com/en/articles/17440474-move-from-standalone-claude-design-to-claude
- Anthropic, Use Personal Finance in Claude (écarté) : https://support.claude.com/en/articles/18185620-use-personal-finance-in-claude
- Anthropic, Claude Meetings (écarté) : https://claude.com/changelog/claude-meetings-beta
- Microsoft, AI usage across Microsoft 365 subscriptions for individuals : https://support.microsoft.com/en-us/office/ai-credits-and-limits-for-microsoft-365-personal-family-and-premium-68530f1a-4459-4d02-9818-8233c1f673b8
- Microsoft, Use Analyst for deep data analysis : https://support.microsoft.com/en-US/Microsoft-365-Copilot/use-analyst-for-deep-data-analysis
- Microsoft, FAQ Copilot dans les abonnements Microsoft 365 : https://support.microsoft.com/en-us/microsoft-365-copilot/frequently-asked-questions-about-copilot-in-microsoft-365-subscriptions
- Microsoft, Copilot in Microsoft 365 Personal, Family, and Premium : https://support.microsoft.com/topic/35b88a54-fe01-49f5-8789-b74e239d8dc0
- Microsoft, aperçus audio dans OneDrive (écarté) : https://support.microsoft.com/en-US/onedrive/generate-audio-overviews-with-copilot-in-onedrive
- Microsoft Canada, comparer les offres : https://www.microsoft.com/en-ca/microsoft-365/buy/compare-all-microsoft-365-products
- Perplexity, Pro now includes weekly Computer usage (écarté) : https://perplexity.ai/hub/blog/perplexity-pro-now-includes-weekly-computer-usage
