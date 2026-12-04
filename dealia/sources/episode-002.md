# Deal'IA, épisode 2 : fiches d'analyse et sources

Recherche faite le 4 décembre 2026 (heure de l'Est). Fenêtre d'antériorité : 4 juin 2026 → 4 décembre 2026.
Étiquettes : **FV** fait vérifié (source officielle lue), **DÉ** déclaration de l'éditeur, **RI** résultat indépendant, **CA** calcul, **HY** hypothèse, **IN** incertitude, **NT** non trouvé dans les sources consultées.
Tous les cas pratiques de l'épisode sont des exemples fictifs ; les gains de temps sont des hypothèses (HY).

## Candidats écartés
- Code dans Copilot (applications, tableaux de bord) : « will be in preview for Microsoft 365 Premium and Pro subscribers later this year » (blogue Microsoft, 25 sept. 2026) ; marqué « coming soon » sur la page d'aide des crédits (FV) → pas encore disponible.
- Autopilot (Copilot) : préversion privée, « lives in your tenant » (FV) → entreprise.
- Claude Sheets et Claude Whiteboards (bêta, 10 nov. 2026) : offre non précisée dans les notes de version (FV) → reportés.
- Claude Ship (23 nov.), Projects bêta (30 nov.), computer use (20 nov.) : Team / Enterprise (FV).
- Personal Finance (5 nov.) : États-Unis seulement (FV, déjà écarté à l'épisode 1).
- Pièces jointes Gmail dans Claude (12 nov. 2026) : pertinent mais secondaire ; à reconsidérer.

---

## 1. Claude pour Outlook (Anthropic, offres payantes dont Pro)
| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | Claude for Outlook, complément Outlook (Anthropic) |
| 2 | Nouveauté | Sortie de bêta : « is now out of public beta and available on all paid plans » (FV, notes de version) ; tri de la boîte, brouillons, résumés de fils avec citations, lecture des pièces jointes .docx/.xlsx/.pptx/.pdf, planification, note de préparation de réunion, recherche dans la boîte (FV, article 14855664) |
| 3 | Date | 17 nov. 2026 (disponibilité générale) (FV) |
| 4 | Problème résolu | Volume de courriels d'un processus de vente ou d'une relation bancaire |
| 5 | Rôles visés | Banquier d'affaires ; PDG ; (investisseur PE) |
| 6 | Cas concrets | Tri des retours d'acheteurs d'un processus de vente (banquier, Montréal, fictif) ; note de préparation pour le renouvellement d'une marge de crédit (PDG, Saskatoon, fictif) |
| 7 | Avant / après | Matinée de tri → quelques minutes + vérification ; soirée → 20 min de relecture (HY) |
| 8 | Maturité | Disponibilité générale selon les notes de version ; la page d'aide parle encore de « beta » (IN) |
| 9 | Canada | Aucune restriction régionale sur la page (NT) ; Canada parmi les pays pris en charge par Anthropic (FV, vérifié à l'épisode 1) |
| 10 | Plateformes | Outlook web ; Windows nouveau et classique, Mac (abonnement Microsoft 365). Non pris en charge : Outlook 2016/2019, iOS, Android, Exchange sur site (FV) |
| 11 | Intégrations | Contexte partagé avec Word, Excel, PowerPoint (FV) ; Microsoft Graph (Mail.ReadWrite, Calendars.Read, People.Read, User.Read, offline_access) (FV) |
| 12 | Prix | Inclus dans Pro, Max, Team, Enterprise ; Free non listé (FV). Pro : 20 $/mois ou 17 $/mois en annuel, devise non précisée ; prix CAD non vérifié (FV, claude.com/pricing, lu à l'épisode 1) |
| 13 | Essai | NT |
| 14 | Limites | « Usage counts against your Claude account's usage limits », sans chiffre (FV) |
| 15 | Sécurité | Ne peut pas envoyer de courriel ni d'invitation ; ne demande pas Mail.Send ; peut archiver, déplacer, signaler (annulable) (FV). Jeton Graph conservé dans le cache MSAL du navigateur, non transmis à Anthropic (DÉ) |
| 16 | Confidentialité | Pas de copie de la boîte chez Anthropic (DÉ) ; historique stocké localement dans le navigateur (FV ; la FAQ se contredit sur la persistance : IN) |
| 17 | Entraînement | NT sur cette page |
| 18 | Stockage | Entrées et sorties supprimées du serveur sous 30 jours, sauf exceptions (FV) |
| 19 | Conformité | N'hérite pas des réglages de conservation personnalisés ; absent des journaux d'audit Enterprise et de l'API de conformité (FV). Loi 25 / LPRPDE : NT |
| 20 | Limites techniques | Consentement administrateur requis pour l'accès Graph dans un environnement M365 d'entreprise (« Need admin approval ») (FV) ; comptes personnels Outlook.com : non précisé (IN) |
| 21 | Limites opérationnelles | Déconseillé pour l'envoi non supervisé, la correspondance client non relue, les données privilégiées ou réglementées sans contrôles organisationnels (FV) |
| 22 | Risques | Injection de consignes par des courriels externes (FV, signalé par l'éditeur) ; égalité de traitement des acheteurs dans un processus d'enchères (HY) ; données de mandat (HY) |
| 23 | Apprentissage | Faible |
| 24 | Intérêt | Élevé pour banquiers et PDG qui vivent dans Outlook |
| 25 | Verdict | **À TESTER** (compte de firme, accord des TI) |

## 2. Connecteur Microsoft 365 pour comptes personnels (Anthropic, Free / Pro / Max / Ultra)
| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | Connecteur Microsoft 365, option « Personal account » (Anthropic) |
| 2 | Nouveauté | « connect Outlook and OneDrive on Free, Pro, Max, and Ultra » (FV, notes de version) |
| 3 | Date | 2 nov. 2026 (FV) |
| 4 | Problème résolu | Administrateurs et dirigeants qui reçoivent des documents sur une adresse personnelle |
| 5 | Rôles visés | Administrateur ; PDG |
| 6 | Cas concrets | Suivi des engagements de la direction avant un comité d'audit (administratrice, Halifax, fictif) |
| 7 | Avant / après | Une heure de relecture → liste à vérifier en 15 min (HY) |
| 8 | Maturité | Disponible (FV) |
| 9 | Canada | Aucune restriction régionale mentionnée (NT) |
| 10 | Plateformes | Connexion sur le web ; fonctionne ensuite dans les applications iOS et Android (FV) |
| 11 | Intégrations | OneDrive (y compris éléments partagés ajoutés), Outlook courriel, calendrier (FV). Pas de SharePoint, Teams, boîtes partagées, règles de boîte (FV) |
| 12 | Prix | Inclus dans Free, Pro, Max, Ultra ; non offert dans Team / Enterprise (FV) |
| 13 | Essai | Offre gratuite (FV) |
| 14 | Limites | Outils d'écriture soumis à des limites par utilisateur, non chiffrées (FV) ; pièces jointes non prises en charge (FV) |
| 15 | Sécurité | Outils d'écriture activés par défaut ; Claude demande l'accord avant d'envoyer, modifier, déplacer ou supprimer, hors modes d'approbation automatique ; lecture sans demande (FV). En-tête « agent-initiated » sur les courriels envoyés (FV) |
| 16 | Confidentialité | Accès limité à ce que le compte voit ; accès à la demande ou par une tâche planifiée (FV) |
| 17 | Entraînement | NT |
| 18 | Stockage | Données restent chez Microsoft ; autorisation à retirer dans account.microsoft.com/privacy/app-access après déconnexion (FV) |
| 19 | Conformité | Loi 25 : s'applique aux entreprises qui détiennent des renseignements personnels (cité de façon générale, sans règle précise) ; pages Anthropic : NT |
| 20 | Limites techniques | Un compte personnel ne peut pas passer par l'option travail ou école (FV) |
| 21 | Limites opérationnelles | Changement de compte : déconnecter puis reconnecter (FV) |
| 22 | Risques | Action non voulue si l'écriture reste activée en mode d'approbation automatique (HY) ; documents de conseil sur une adresse personnelle (question de gouvernance, HY) |
| 23 | Apprentissage | Faible |
| 24 | Intérêt | Élevé pour administrateurs indépendants ; moyen pour PDG |
| 25 | Verdict | **À TESTER** (écriture désactivée au départ ; pas de documents sous entente de confidentialité) |

## 3. Cowork dans Copilot pour comptes personnels (Microsoft, Microsoft 365 Premium, préversion)
| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | Microsoft Copilot Cowork for personal accounts (preview) (Microsoft) |
| 2 | Nouveauté | « Cowork carries out tasks on your behalf » : documents, rédaction et envoi de courriels, réunions, fichiers ; recherche multisource ; tâches dans le navigateur ; tâches planifiées (FV, page Get started with Cowork) |
| 3 | Date | Nouveau Copilot (Home, Chat et Cowork) annoncé le 25 sept. 2026 (FV) ; page d'aide publiée le 3 déc. 2026 (FV) ; limite hebdomadaire depuis le 1er déc. 2026 (FV) ; date d'ouverture de la préversion aux comptes personnels : NT (IN) |
| 4 | Problème résolu | Tâches récurrentes et multi-étapes sur fichiers Office, courriel et web |
| 5 | Rôles visés | PDG ; investisseur PE |
| 6 | Cas concrets | Rapport hebdomadaire d'indicateurs du plan des 100 jours (PDG, Mississauga, fictif) ; liste de cibles en services industriels (investisseur, Calgary, fictif) |
| 7 | Avant / après | 2 h chaque lundi → 15 min de relecture (HY) |
| 8 | Maturité | Préversion, « may be substantially modified » (FV) ; accès « may not yet be available consistently » (modérateur Microsoft, Q&A, 5 nov. 2026) |
| 9 | Canada | « Beginning December 1, 2026, Cowork (preview) and Code (coming soon) have a weekly usage limit for Premium and Pro subscribers in the US and Canada » (FV, page Understand AI usage) |
| 10 | Plateformes | Navigateur (m365.cloud.microsoft), application de bureau Copilot ; application mobile Cowork mentionnée (FV) |
| 11 | Intégrations | Word, Excel, PowerPoint, PDF, courriel, calendrier, OneDrive (comptes personnels) (FV) |
| 12 | Prix | Premium 27,00 $ CA/mois ou 270,00 $ CA/an (FV, page canadienne). Cowork non listé dans le tableau de comparaison canadien (FV) ; « Microsoft 365 Pro » nommé sans prix (FV). Cowork réservé à Premium et Pro ; Personnel et Famille n'y ont plus accès (FV, page changements de l'application Copilot) |
| 13 | Essai | NT |
| 14 | Limites | Limite hebdomadaire séparée, non chiffrée, remise à zéro tous les 7 jours ; Pro > Premium ; crédits supplémentaires : États-Unis seulement (FV) |
| 15 | Sécurité | « You review and approve sensitive actions before it happens » (DÉ) |
| 16 | Confidentialité | Renvoi à la déclaration de confidentialité Microsoft et à une page « What Cowork uses and stores » non lue (NT) |
| 17 | Entraînement | NT |
| 18 | Stockage | Fichiers dans OneDrive (FV, page changements) |
| 19 | Conformité | NT pour les comptes personnels |
| 20 | Limites techniques | Aucun interrupteur à activer côté utilisateur (modérateur Microsoft, Q&A) ; tâches planifiées migrées depuis Copilot Tasks désactivées par défaut (FV) |
| 21 | Limites opérationnelles | Pause de Cowork quand la limite est atteinte, les autres fonctions de Copilot continuent (FV) |
| 22 | Risques | Note erronée si la structure du fichier change (HY) ; pistes de cibles présentées comme des faits (HY) ; engagement envers un fonds bâti sur une préversion (HY) |
| 23 | Apprentissage | Moyen |
| 24 | Intérêt | Élevé à terme pour PDG et investisseurs |
| 25 | Verdict | **À SURVEILLER** (préversion, accès non garanti, limite non chiffrée) |

## Sources officielles
- Anthropic, notes de version (changelog), pages 1 à 4 : https://claude.com/changelog
- Anthropic, Use Claude for Outlook : https://support.claude.com/en/articles/14855664
- Anthropic, Connect to Microsoft 365 : https://support.claude.com/en/articles/15183774-connect-to-microsoft-365
- Anthropic, tarifs : https://claude.com/pricing
- Microsoft, Introducing the new Copilot with Home, Code and Autopilot (25 sept. 2026) : https://blogs.microsoft.com/blog/2026/09/25/introducing-the-new-copilot-with-home-code-and-autopilot/
- Microsoft, Get started with Microsoft Copilot Cowork for personal accounts (preview) : https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-cowork
- Microsoft, Understand AI usage and Copilot credits in Microsoft 365 : https://support.microsoft.com/en-us/microsoft-365-copilot/understand-copilot-credits-microsoft-365
- Microsoft, Copilot app updates for personal, work, and school accounts : https://support.microsoft.com/en-us/microsoft-365-copilot/learning/changes-microsoft-copilot-app
- Microsoft Canada, comparer les offres Microsoft 365 : https://www.microsoft.com/en-ca/microsoft-365/buy/compare-all-microsoft-365-products
- Microsoft Q&A (modérateur), How do I find the Cowork toggle for Copilot (nov. 2026) : https://learn.microsoft.com/en-us/answers/questions/6059164/how-do-i-find-the-cowork-toggle-for-copilot
