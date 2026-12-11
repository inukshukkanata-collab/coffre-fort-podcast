# Productiv'IA (série relancée le 4 décembre 2026), épisode 5 : fiches d'analyse et sources

Recherche : 6 décembre 2026 (heure de l'Est), pages officielles lues le jour même (notes de version claude.com/changelog, pages 1 à 4 et entrées détaillées ; centre d'aide Anthropic ; pages Microsoft). Fenêtre d'antériorité : 6 juin 2026 → 6 décembre 2026. Ligne éditoriale du 4 décembre 2026 (PRODUCTION.md, section 0).
Étiquettes : **FV** fait vérifié (source officielle lue), **DÉ** déclaration de l'éditeur, **RI** résultat indépendant, **CA** calcul, **HY** hypothèse, **IN** incertitude, **NT** non trouvé dans les sources consultées.

Composition : 4 nouveautés Claude (Pro ou toutes offres) + 1 astuce Copilot (Personnel/Famille/Premium). Aucune nouveauté grand public de Copilot de moins de 6 mois non déjà présentée (voir écartés). Les cas pratiques (marchand, casque, organisme, thermostat, montants) sont des exemples fictifs (HY).

## Candidats écartés
- Partage de fils de projet par lien (13 nov. 2026, Pro et Max, bêta) : lecture seule, pièces jointes invisibles (FV) ; mineur → piste.
- Cartes quiz, traduction et liens sur mobile (24 nov. 2026, Free/Pro/Max/Team, déploiement) (FV) : alignement mobile sur le web, peu de valeur pratique → non retenu.
- Récapitulatif mensuel sur mobile (24 nov. 2026, Free/Pro/Max/Ultra avec mémoire) (FV) : statistiques d'usage, pas de gain de productivité → non retenu.
- Page Plugins unique (20 nov. 2026, Free/Pro/Max/Ultra) (FV) : réorganisation de l'interface → mentionnable en passant seulement.
- Personal Finance (5 nov. 2026) : États-Unis seulement (FV). Claude Meetings, Projects bêta, Computer use bêta, Claude Ship : Team/Enterprise (FV). Connexion automatique (1er déc. 2026) : administrateur requis.
- Copilot : aucune nouveauté grand public vérifiée depuis l'épisode 4 ; Copilot Code (préversion Windows Insiders, 4 déc. 2026) : offres NT → toujours à revérifier.
- ChatGPT Live Dictation (18 nov. 2026) et Perplexity Computer (25 nov. 2026) : non retenus faute de page officielle relue (help.openai.com bloqué) ou d'avantage démontré sur Claude/Copilot.

---

## 1. Claude dans Chrome, disponibilité générale avec actions autonomes (Anthropic, offres payantes dont Pro) — NOUVEAUTÉ

| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | Claude in Chrome (extension Chrome), Anthropic |
| 2 | Nouveauté | Claude agit de lui-même dans le navigateur au lieu de demander l'accord à chaque action ; tâches en plusieurs étapes sur plusieurs onglets (FV, changelog et article) |
| 3 | Date | 26 août 2026 (FV, changelog « Claude in Chrome is now generally available ») |
| 4 | Problème résolu | Démarches web répétitives (formulaires, portails, retours) |
| 5 | Cible | « every paid plan » (FV) ; gratuit non mentionné (NT) |
| 6 | Cas concrets | Retour d'un achat en ligne jusqu'au récapitulatif, arrêt avant confirmation (HY) ; relevé d'infos sur trois sites municipaux (HY) |
| 7 | Avant / après | Retour repoussé → 5 min (HY) |
| 8 | Maturité | Disponibilité générale (FV) ; pilote annoncé l'année précédente (FV) |
| 9 | Canada | Régions non précisées sur la page (NT) ; Canada dans la politique des régions d'Anthropic (FV, ép. 1) |
| 10 | Plateformes | Chrome seulement ; pas les autres navigateurs Chromium ni le mobile (FV) ; conversation poursuivie sur bureau, mobile, web (FV) |
| 11 | Intégrations | Sessions ouvertes du navigateur ; fichiers locaux et autres applications via l'application de bureau (FV) |
| 12 | Prix | Inclus dans Pro (FV) ; prix de Pro en CAD non vérifié (NT) |
| 13 | Essai | NT |
| 14 | Limites gratuites / quotas | NT |
| 15 | Sécurité | Approbation automatique des actions jugées sûres, désactivable (FV) ; classificateur qui bloque une action ne correspondant pas à la demande (DÉ) ; sondes anti-injection, demande d'accord en cas d'attaque probable (DÉ) ; évaluation interne : 0 attaque réussie contre Sonnet 5, Opus 5, Mythos 5 avec protections, 0,3 % contre Fable 5 (DÉ) ; « remains a moving target » (DÉ) |
| 16 | Confidentialité | Utilise les sessions connectées (FV) ; conservation des pages lues NT |
| 17 | Entraînement | NT sur la page (réglages généraux du compte) |
| 18 | Stockage | NT |
| 19 | Conformité | Contrôles d'administration pour Enterprise seulement (FV) ; NT pour Pro |
| 20 | Limites techniques | Chrome uniquement, pas de mobile (FV) |
| 21 | Limites opérationnelles | Pas de liste de sites bloqués par défaut publiée (NT) |
| 22 | Risques | Action financière non voulue avec approbation automatique et demande vague ; injection depuis un site douteux (HY) |
| 23 | Apprentissage | Moyen (rédiger des demandes avec limites) |
| 24 | Intérêt | Élevé |
| 25 | Verdict | **À TESTER** (consultation d'abord, limite écrite dans chaque demande) |

## 2. Mémoire partagée entre discussion et Cowork, rubriques modifiables (Anthropic, Free/Pro/Max/Ultra) — NOUVEAUTÉ

| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | Memory across chat and Cowork, Anthropic |
| 2 | Nouveauté | Le contexte appris en discussion suit dans Cowork (nuage) ; mémoire visible et modifiable sous « Topics » (FV) |
| 3 | Date | 25 août 2026 (FV, changelog « Memory now works across chat and Cowork, and you decide what is in it ») |
| 4 | Problème résolu | Se répéter à chaque demande ; souvenirs périmés |
| 5 | Cible | Activée par défaut : Free, Pro, Max, Ultra (FV) ; Team/Enterprise selon l'administrateur (FV) |
| 6 | Cas concrets | Ménage des rubriques, préférences (horaire, ton, CAD), test dans Cowork (HY) |
| 7 | Avant / après | Contexte répété à chaque demande → 10 min de ménage (HY) |
| 8 | Maturité | Disponibilité générale (FV) ; import/export « experimental » (FV) |
| 9 | Canada | Canada dans la politique des régions d'Anthropic (FV, ép. 1) |
| 10 | Plateformes | Discussion et Cowork dans le nuage (FV) ; autres NT |
| 11 | Intégrations | Mémoire par projet ; « Use account memory » désactivable par projet (FV) |
| 12 | Prix | Inclus dès l'offre gratuite (FV) ; recherche dans les anciennes conversations : offres payantes (FV) |
| 13 | Essai | Offre gratuite (FV) |
| 14 | Limites gratuites / quotas | NT |
| 15 | Sécurité | Sujets sensibles exclus par défaut (option « Include sensitive topics in memory ») ; numéros d'identité gouvernementale et de comptes financiers jamais enregistrés (FV, article 11817273) |
| 16 | Confidentialité | Supprimer une conversation n'efface pas les souvenirs tirés d'elle ; pause conserve, réinitialisation efface définitivement ; incognito (icône fantôme) non mémorisé, toutes offres (FV) |
| 17 | Entraînement | NT sur la page |
| 18 | Stockage | Mémoire incluse dans l'export des données (FV) |
| 19 | Conformité | Rétention personnalisée des organisations appliquée à la mémoire (FV) ; NT pour Pro |
| 20 | Limites techniques | Mise à jour appliquée à la conversation suivante (FV) |
| 21 | Limites opérationnelles | Import/export expérimental (FV) |
| 22 | Risques | Souvenirs erronés ou périmés ; informations privées mémorisées (HY) |
| 23 | Apprentissage | Faible |
| 24 | Intérêt | Élevé |
| 25 | Verdict | **À TESTER** |

Chemin : Settings > Your Claude > Manage (à côté de Your memory) > Topics (FV).

## 3. Connecteurs interactifs : l'outil complet dans Claude (Anthropic, toutes offres, web et bureau) — NOUVEAUTÉ

| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | Interactive connectors, full tool, Anthropic |
| 2 | Nouveauté | L'outil connecté s'ouvre à côté de la conversation ou en plein écran ; modifications visibles en direct ; ouverture sans demande ; épinglage barre latérale et menu + (FV) |
| 3 | Date | 10 nov. 2026 (FV, changelog et article du même jour) |
| 4 | Problème résolu | Allers-retours entre Claude et l'outil |
| 5 | Cible | Toutes les offres, déploiement progressif (FV) |
| 6 | Cas concrets | Section Hiver dans un projet Asana « Maison » (HY) |
| 7 | Avant / après | Liste jamais saisie → 5 min (HY) |
| 8 | Maturité | Disponibilité générale ; fonctions développeurs (MCP Apps) en préversion publique (FV) |
| 9 | Canada | Canada dans la politique des régions d'Anthropic (FV, ép. 1) ; disponibilité de chaque outil tiers NT |
| 10 | Plateformes | Web et application de bureau (FV) ; arrive avec le nouveau Claude (discussion + Cowork) (FV) |
| 11 | Intégrations | Groupe initial : Asana, Canva, Carta, Dropbox, monday.com, Smartsheet, Vercel, Webflow (FV) ; exemples Adobe, Atlassian, Box, HubSpot, Notion sans confirmation outil par outil (FV/IN) ; Figma, Harvey, Shopify en préparation (FV) |
| 12 | Prix | Inclus dans toutes les offres Claude (FV) ; abonnement à l'outil tiers en sus selon l'outil (NT) |
| 13 | Essai | Offre gratuite (FV) |
| 14 | Limites gratuites / quotas | NT |
| 15 | Sécurité | Approbation des actions comme pour un connecteur (FV) ; outils restreignables par l'administrateur (FV) |
| 16 | Confidentialité | Peu de détails (« signed into your own account ») (FV) ; traitement et conservation NT |
| 17 | Entraînement | NT |
| 18 | Stockage | NT |
| 19 | Conformité | NT |
| 20 | Limites techniques | Seulement les connecteurs qui le prennent en charge (FV) |
| 21 | Limites opérationnelles | Déploiement progressif ; liste initiale courte (FV) |
| 22 | Risques | Modification approuvée par erreur dans le vrai compte (HY) |
| 23 | Apprentissage | Faible |
| 24 | Intérêt | Élevé si l'outil est compatible, faible sinon |
| 25 | Verdict | **À TESTER** (outil compatible) / **À SURVEILLER** (sinon) |

## 4. Retoucher un brouillon sur place (Anthropic, offres individuelles dont Pro, Team, Enterprise) — NOUVEAUTÉ

| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | « Highlight part of a draft and Claude edits it right there », Anthropic |
| 2 | Nouveauté | Brouillon ouvert à côté de la conversation ; sélection d'un passage, consigne, modification de ce seul passage (FV) |
| 3 | Date | 12 juin 2026 (FV, changelog) — dans la fenêtre de 6 mois |
| 4 | Problème résolu | Réécriture complète non voulue lors d'une petite correction |
| 5 | Cible | Individual, Team, Enterprise (FV) |
| 6 | Cas concrets | Lettre de motivation : ouverture et paragraphe d'expérience retouchés (HY) |
| 7 | Avant / après | Relecture complète à chaque correction → 2 min (HY) |
| 8 | Maturité | Disponibilité générale (FV) |
| 9 | Canada | Canada dans la politique des régions d'Anthropic (FV, ép. 1) |
| 10 | Plateformes | Discussion et Cowork (FV) ; plateformes précises NT |
| 11 | Intégrations | Artefacts (FV) |
| 12 | Prix | Inclus dans Pro (FV) ; CAD NT |
| 13 | Essai | « Individual » inclut l'offre gratuite ? (IN) |
| 14 | Limites gratuites / quotas | NT |
| 15 | Sécurité | Sans objet particulier |
| 16 | Confidentialité | Réglages généraux du compte (NT spécifique) |
| 17 | Entraînement | NT |
| 18 | Stockage | NT |
| 19 | Conformité | NT |
| 20 | Limites techniques | Aucune limite listée (FV) ; formats de fichiers NT |
| 21 | Limites opérationnelles | NT |
| 22 | Risques | Enjolivement d'un parcours ; chiffres ajoutés (HY) |
| 23 | Apprentissage | Très faible |
| 24 | Intérêt | Élevé (usage quotidien) |
| 25 | Verdict | **À TESTER** |

## 5. Astuce : la vision de Copilot avec la caméra du téléphone (Microsoft, Personnel/Famille/Premium) — ASTUCE

| Champ | Analyse |
|---|---|
| Offre | Personnel, Famille ou Premium avec compte Microsoft personnel (FV, « Get started with vision in Microsoft Copilot », mise à jour 6 nov. 2026) |
| Inclusion | Premium : « Extensive usage for visual AI assistance from your screen or camera » (FV, page canadienne) ; quotas NT |
| Fonctionnement | Uniquement pendant une conversation vocale ; écran (Windows ou web) ou caméra (application mobile) ; explique, peut mettre en évidence, ne clique ni ne tape (FV) |
| Date | Fonction établie (pas une nouveauté) |
| Cas | Programmer un thermostat (19 °C la nuit, 21 °C de 6 h à 8 h en semaine), guidage étape par étape (HY) |
| Canada | Copilot offert dans plus de 170 marchés, exclusions : Chine (hors Hong Kong) et pays sous embargo (FV) ; vision : régions NT |
| Langues | Français parmi les langues vocales des comptes personnels (FV) ; vision NT |
| Prix | Personnel 11,50 $ CA/mois ou 115 $ CA/an ; Famille 14,50 $ CA/mois ou 145 $ CA/an ; Premium 27 $ CA/mois ou 270 $ CA/an (FV, microsoft.com/en-ca) |
| Confidentialité | Chaque conversation avec vision indépendante (FV) ; audio et vidéo supprimés après 48 h ; transcriptions conservées comme les conversations écrites (FV, « How vision in Microsoft Copilot works ») ; entraînement sur les images NT |
| Risques | Mauvaise lecture du modèle ; documents personnels filmés en arrière-plan (HY) ; aucune économie chiffrée promise |
| Verdict | **À TESTER** |

## Sources
- Anthropic, Claude in Chrome is now generally available (26 août 2026) : https://claude.com/changelog/claude-in-chrome-generally-available
- Anthropic, Claude in Chrome is generally available (article) : https://claude.com/resources/articles/claude-in-chrome-generally-available
- Anthropic, Memory now works across chat and Cowork (25 août 2026) : https://claude.com/changelog/memory-across-chat-and-cowork
- Anthropic, Managing memory (centre d'aide) : https://support.claude.com/en/articles/11817273
- Anthropic, Interactive connectors can now open the whole tool in Claude (10 nov. 2026) : https://claude.com/changelog/interactive-connectors-full-tool
- Anthropic, article sur les connecteurs interactifs (10 nov. 2026) : https://claude.com/resources/articles/interactive-connectors-full-tool
- Anthropic, Highlight part of a draft and Claude edits it right there (12 juin 2026) : https://claude.com/changelog/edit-drafts-in-place
- Anthropic, notes de version (pages 1 à 4) : https://claude.com/changelog
- Anthropic, Supported Regions Policy : https://www.anthropic.com/legal/supported-regions
- Microsoft, Get started with vision in Microsoft Copilot : https://support.microsoft.com/microsoft-365-copilot/get-started-vision-microsoft-365-copilot
- Microsoft, How vision in Microsoft Copilot works : https://support.microsoft.com/microsoft-365-copilot/how-vision-microsoft-365-works
- Microsoft, Supported regions and languages in Microsoft Copilot : https://support.microsoft.com/en-us/Microsoft-Copilot/supported-regions-and-languages-in-microsoft-copilot
- Microsoft Canada, comparer les offres : https://www.microsoft.com/en-ca/microsoft-365/buy/compare-all-microsoft-365-products
