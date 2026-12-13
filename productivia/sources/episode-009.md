# Productiv'IA (série relancée le 4 décembre 2026), épisode 9 : fiches d'analyse et sources

Recherche : 13 décembre 2026 (heure de l'Est), pages officielles lues le jour même (claude.com/changelog pages 1 à 4 ; centre d'aide Anthropic ; centre d'aide Microsoft ; notes de version de Gemini). Fenêtre d'antériorité : 13 juin 2026 → 13 décembre 2026. Ligne éditoriale du 4 décembre 2026 (PRODUCTION.md, section 0). Épisode 9 produit le 13 décembre 2026 à la demande de l'auditeur (reprise après la suppression des épisodes 5 à 8).
Étiquettes : **FV** fait vérifié (source officielle lue), **DÉ** déclaration de l'éditeur, **RI** résultat indépendant, **CA** calcul, **HY** hypothèse, **IN** incertitude, **NT** non trouvé dans les sources consultées.

Composition : 2 nouveautés Claude (Claude Duet sorti de l'aperçu de recherche ; demander à Claude depuis un artefact) + 3 astuces (Claude Pro ×1 : comparer deux soumissions PDF ; Microsoft 365 Premium ×2 : Copilot Pages pour le réveillon, Copilot Voice pour répéter un appel difficile), conformément à la règle de complément : aucune nouveauté grand public de Copilot de moins de 6 mois, incluse dans Microsoft 365 Premium et non encore traitée, n'a été trouvée (Cowork et Code déjà traités ; voir écartés). Les cas pratiques (Karine, Marc, Nadia, Sylvain, Louise, montants, dates) sont des exemples fictifs (HY).

## Candidats écartés
- Tâches dans Gemini gratuites (17 nov. 2026) : déjà traitées (ép. 1). Utilisation de l'ordinateur sur Mac, Google Pay dans Tasks, textos, transfert de courriel, appels aux commerces (17-19 nov. 2026) : anglais et États-Unis (FV, gemini.google/release-notes) → exclus.
- ChatGPT Live Dictation (18 nov. 2026, repéré par Notebookcheck) : help.openai.com inaccessible depuis le conteneur (échec de lecture) → rien affirmé, reste en piste.
- Microsoft 365 : Workspaces, Brand Kit, Cowork Auto, Copilot dans OneNote (Frontier), compétences dans Copilot Chat, « Record a skill » dans Excel (nov.-déc. 2026) : comptes professionnels / licence Microsoft 365 Copilot, ou inclusion dans Premium non confirmée (FV, techcommunity « What's New in Microsoft Copilot – November 2026 » ; NT pour Premium) → exclus.
- Microsoft 365 : passage à « utilisation étendue » de Cowork et Code pour Premium et Pro, crédits Copilot achetables aux États-Unis (page mise à jour en déc. 2026) : changement de quotas, pas une fonction ; Cowork et Code déjà traités → non retenu.
- Outils d'écriture Microsoft 365 activés par défaut dans Claude (9 déc. 2026) : organisations Team et Enterprise seulement (FV) → exclus.
- MCP elicitation (24 nov. 2026, Pro, Max, Ultra) : mécanisme technique sans cas d'usage grand public clair → non retenu.
- Intuit QuickBooks dans Claude (8 déc. 2026), Claude Tag, Security Center, Explore, Projects Team/Enterprise, Claude Meetings (Team) : offres organisation ou entreprise → exclus.
- Bilan mensuel sur mobile (24 nov. 2026) : prolongement de Reflect (ép. 8 supprimé) → déjà traité.

---

## 1. Claude Duet sorti de l'aperçu de recherche (Anthropic) — NOUVEAUTÉ

| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | Claude Duet, Anthropic |
| 2 | Nouveauté | Sortie de l'aperçu de recherche ; liste d'attente levée ; plus de travail terminé, moins d'interruptions, intégration avec les autres produits Claude, plus de transparence sur ce qu'il fait (DÉ, changelog) |
| 3 | Date | 10 décembre 2026 (FV, changelog) |
| 4 | Problème résolu | Surveiller courriel et agenda et préparer les actions avant qu'on les demande (DÉ) |
| 5 | Cible | Pro, Max, Ultra, Team ; Enterprise en bêta privée ; pas l'offre gratuite (FV) |
| 6 | Cas concrets | Résumé quotidien des courriels de l'école et de la garderie avec dates limites, ajout à l'agenda après accord (HY) ; exemples officiels : trier la boîte de réception, préparer un dossier avant une réunion (FV) |
| 7 | Avant / après | Fouille hebdomadaire de la boîte → résumé chaque matin et approbations d'un doigt (HY) |
| 8 | Maturité | Disponibilité générale après aperçu de recherche (FV) ; utilisation de l'ordinateur sur Mac en bêta (FV) |
| 9 | Canada | 153 pays dont le Canada ; selon le pays de facturation (FV, centre d'aide). Non offert dans l'EEE, au Royaume-Uni, en Suisse (FV). Calendrier et Rappels d'Apple sur Mac : États-Unis seulement (FV) ; Link et Shop Pay : États-Unis seulement (FV) |
| 10 | Plateformes | iOS, Android, Mac (puce Apple, macOS 26.5+), web (FV) |
| 11 | Intégrations | Gmail, Google Agenda, Google Drive, Slack (fonctions limitées), QuickBooks, HubSpot, Docusign, Calendly ; Stripe, Link, Shop Pay en partenaires (FV) |
| 12 | Prix | Inclus dans l'abonnement, limites habituelles (FV) ; prix de Claude Pro en CAD non vérifié (NT) |
| 13 | Essai | Pas d'offre gratuite (FV) |
| 14 | Limites / quotas | Limites de cinq heures et hebdomadaires ; travail proactif compté seulement dans la limite hebdomadaire ; bilan du matin et points de suivi en pause à la limite (FV) |
| 15 | Sécurité | Approbation avant actions importantes (envoi, paiement) ; « Allow once » ou règles permanentes ; petites actions sans demande (brouillon) ; pas toujours de demande pour une tâche planifiée (FV) ; vérification automatique séparée du modèle contre l'injection de requêtes (DÉ) ; actions interdites même avec accord : achat de titres, transfert entre comptes (FV) |
| 16 | Confidentialité | Historique et mémoire conservés jusqu'à suppression ou réinitialisation ; débrancher une application n'efface pas ce qui a été appris (FV) |
| 17 | Entraînement | Non précisé sur la page sécurité de Duet (NT) |
| 18 | Stockage | Historique, mémoire ; suppression via Réglages > Supprimer les données (FV) |
| 19 | Conformité | Team : activation par le propriétaire, automatique le 17 déc. 2026 (FV) |
| 20 | Limites techniques | Langues prises en charge non indiquées (NT) ; français non confirmé (IN) |
| 21 | Limites opérationnelles | « Pause all scheduled tasks » pour tout arrêter (FV) |
| 22 | Risques | Règle permanente appliquée le jour d'une erreur ; date mal lue (HY) |
| 23 | Apprentissage | Faible à moyen (HY) |
| 24 | Intérêt | Élevé pour les familles et les agendas chargés (HY) |
| 25 | Verdict | **À TESTER** (une mission au départ, approbation pour tout envoi) |

Sources : https://claude.com/changelog/claude-duet-out-of-research-preview ; https://support.claude.com/en/articles/17631495-get-started-with-claude-duet ; https://support.claude.com/en/articles/18942477-install-and-use-claude-duet-for-mac ; https://claude.com/resources/articles/claude-duet-safety-privacy-and-security

---

## 2. Demander à Claude depuis un artefact (Anthropic) — NOUVEAUTÉ

| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | Ask Claude from inside an artifact, Anthropic |
| 2 | Nouveauté | Icône de Claude dans le coin d'un artefact modifiable : pointer la partie à changer et taper la modification, sans revenir à la conversation (FV) |
| 3 | Date | 30 novembre 2026, bêta (FV, changelog) |
| 4 | Problème résolu | Retouches ciblées sans réexpliquer ni régénérer tout l'artefact (HY) |
| 5 | Cible | Certains comptes Pro, Max, Ultra (déploiement progressif) (FV) |
| 6 | Cas concrets | Ajouter une colonne « Acheté » et un signal rouge de dépassement dans un outil de budget des cadeaux (HY) |
| 7 | Avant / après | Aller-retour dans la conversation → modification pointée, nouvelle version, Annuler (FV/HY) |
| 8 | Maturité | Bêta (FV) |
| 9 | Canada | Aucune restriction géographique mentionnée (NT) |
| 10 | Plateformes | Web, application de bureau, navigateurs mobiles ; pas encore les applications iOS et Android (FV) |
| 11 | Intégrations | Artefacts (y compris ceux qui stockent des données) (FV) |
| 12 | Prix | Inclus ; compte dans les limites dès qu'on commence à taper (FV) ; Pro en CAD non vérifié (NT) |
| 13 | Essai | Artefacts sur toutes les offres, mais cette bêta : certains comptes payants seulement (FV) |
| 14 | Limites / quotas | Stockage d'un artefact : 100 Mo et 25 000 documents (FV) |
| 15 | Sécurité | Chaque modification = nouvelle version, Annuler (FV) |
| 16 | Confidentialité | Le créateur choisit stockage personnel ou partagé ; d'autres utilisateurs peuvent voir ce qu'on saisit (FV) |
| 17 | Entraînement | Règles habituelles du compte (HY) |
| 18 | Stockage | Dans l'artefact (FV) |
| 19 | Conformité | NT |
| 20 | Limites techniques | Artefacts « admissibles » non définis précisément pour cette bêta (NT) |
| 21 | Limites opérationnelles | Icône visible seulement si le déploiement a atteint le compte (FV) |
| 22 | Risques | Modification débordant de la demande ; données partagées par erreur (HY) |
| 23 | Apprentissage | Très faible (HY) |
| 24 | Intérêt | Moyen à élevé pour ceux qui ont des outils maison (HY) |
| 25 | Verdict | **À SURVEILLER** (déploiement partiel ; à tester si l'icône apparaît) |

Sources : https://claude.com/changelog/ask-claude-inside-artifacts-beta ; https://support.claude.com/en/articles/17153992

---

## 3. Astuce Claude Pro : comparer deux soumissions de rénovation en PDF (Anthropic) — ASTUCE

| Critère | Analyse |
|---|---|
| Fonction | Envoi de fichiers dans Claude : jusqu'à 20 fichiers par conversation ; PDF ≤ 100 pages : texte et éléments visuels (tableaux, images, graphiques) ; 101 à 1 000 pages : texte seulement (FV) |
| Cas | Deux soumissions de salle de bain comparées ligne par ligne, page citée, « non précisé » au lieu de deviner, questions aux entrepreneurs (HY) |
| Vérification | Chaque ligne contrôlée à la page citée ; la soumission fait foi (HY) |
| Piège | « Non précisé » ≠ « non inclus » ; pas d'avis sur la qualité du travail (HY) |
| Prix / Canada | Inclus dans Pro ; prix CAD non vérifié (NT) ; Canada dans les régions prises en charge (FV, ép. précédents) |
| Confidentialité | Rétention non indiquée sur la page d'aide (NT) ; masquer adresse et téléphone si souhaité (HY) |
| Verdict | **À TESTER** |

Source : https://support.claude.com/en/articles/8241126-upload-files-to-claude

---

## 4. Astuce Microsoft 365 Premium : Copilot Pages pour organiser le réveillon (Microsoft) — ASTUCE

| Critère | Analyse |
|---|---|
| Fonction | Envoyer une réponse de Copilot dans une Page (trois points > Modifier dans Pages), la modifier soi-même ou la faire modifier par Copilot ; Pages conservées jusqu'à suppression (FV) |
| Offre | Comptes personnels : abonnement Microsoft 365 Personnel, Famille, Premium ou Pro (FV) ; Pages en « utilisation étendue » pour ces quatre abonnements (FV, page crédits et limites, mise à jour déc. 2026) |
| Cas | Réveillon de 14 personnes : menu, épicerie par rayon, horaire, allergie aux noix (HY) |
| Vérification | Allergènes vérifiés à la main (HY) |
| Piège | Partage décrit pour les collègues ; étapes pour un compte personnel non décrites (NT) |
| Prix / Canada | Premium 27 $ CA/mois ou 270 $ CA/an (FV, microsoft.com/en-ca, ép. 1 et 4, non relu aujourd'hui) |
| Verdict | **À TESTER** |

Sources : https://support.microsoft.com/microsoft-copilot/using-copilot-pages ; https://support.microsoft.com/en-us/microsoft-365-copilot/ai-credits-and-limits-for-microsoft-365-subscriptions

---

## 5. Astuce Microsoft 365 Premium : répéter un appel difficile avec Copilot Voice (Microsoft) — ASTUCE

| Critère | Analyse |
|---|---|
| Fonction | Conversation vocale : icône Voix dans la zone de saisie, micro, message d'accueil (FV) ; transcription disponible après la conversation (FV) |
| Offre | Comptes personnels et professionnels, selon abonnement et région (FV) ; Voix : « utilisation supérieure » (More usage) pour Premium, « standard » pour Personnel et Famille (FV) |
| Cas | Jeu de rôle avec un agent de rétention de fournisseur de cellulaire avant l'appel réel (HY) |
| Vérification | Chiffres de la facture et de l'offre concurrente vérifiés soi-même sur les sites officiels (HY) |
| Piège | Français non nommé sur la page (NT/IN) ; limites de session et déconnexion automatique (FV) |
| Confidentialité | Comptes personnels : transcriptions traitées comme l'historique Copilot (FV) |
| Prix / Canada | Premium 27 $ CA/mois (FV, ép. 1) |
| Verdict | **À TESTER** (en vérifiant le français) |

Sources : https://support.microsoft.com/en-us/microsoft-copilot/using-copilot-voice-with-microsoft-copilot ; https://support.microsoft.com/en-us/microsoft-365-copilot/ai-credits-and-limits-for-microsoft-365-subscriptions
