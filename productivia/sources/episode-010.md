# Productiv'IA (série relancée le 4 décembre 2026), épisode 10 : fiches d'analyse et sources

Recherche : 14 décembre 2026 (heure de l'Est), pages officielles lues le jour même (claude.com/changelog ; centre d'aide Anthropic ; centre d'aide Microsoft ; microsoft.com/en-ca ; blog.google ; gemini.google/ca). Fenêtre d'antériorité : 14 juin 2026 → 14 décembre 2026. Ligne éditoriale du 4 décembre 2026 (PRODUCTION.md, section 0).
Étiquettes : **FV** fait vérifié (source officielle lue), **DÉ** déclaration de l'éditeur, **RI** résultat indépendant, **CA** calcul, **HY** hypothèse, **IN** incertitude, **NT** non trouvé dans les sources consultées.

Composition : 2 nouveautés (la nouvelle application Copilot pour les comptes personnels, avec migration avant le 31 décembre 2026 ; Nano Banana 3 dans l'application Gemini, 8 décembre 2026) + 3 astuces (Claude Pro ×2 : connecteur Google Agenda pour planifier janvier, connecteur Google Drive pour rassembler les reçus de l'année ; Microsoft 365 Premium ×1 : mode « Study and learn » de Copilot), conformément à la règle de complément : aucune nouveauté grand public de Claude de moins de 6 mois, incluse dans Pro, offerte au Canada et non encore traitée, n'a pu être confirmée sur une source officielle (voir écartés). Les cas pratiques (Julie, Mathieu, Sophie, montants, dates) sont des exemples fictifs (HY).

## Candidats écartés
- Claude, voix sur CarPlay et plusieurs comptes sur mobile (29 oct. 2026) : annoncés sur le compte X officiel d'Anthropic selon la presse (iPhone in Canada, 29 oct. 2026), mais x.com illisible depuis le conteneur et rien sur la page d'aide « Use voice mode » ni « Log in to your Claude account » (NT) → rien affirmé, reste en piste.
- Claude Data (10 nov. 2026, offres payantes) : exige un connecteur de données (entrepôt, CRM) ; pas de fichier CSV ni de Google Sheets mentionné (FV) → pas grand public.
- Claude, semaine du 7 au 11 déc. 2026 : retrait de Dispatch (dépréciation), invitations d'artefacts avec un compte existant (mineur), Explore (Team/Enterprise, profils publics Ultra), QuickBooks (États-Unis), réglages d'organisation (FV) → exclus.
- Claude Fable 5.2 (9 nov. 2026) : modèle, sans fonction nouvelle pour l'utilisateur (règle : modèles sans usage concret écartés).
- ChatGPT (help.openai.com toujours illisible depuis le conteneur) : connexion 1Password (2 déc. 2026, Plus, Pro, Business), prédictions du compositeur (Pro), adresses courriel des « dots » (Pro), Tax Checkup, recherche de films et d'événements, cartes-cadeaux (États-Unis) — repérés via Releasebot, non lus sur la source officielle → rien affirmé.
- Gemini : nouvelles applications connectées (Any.do, Read AI, etc., 10 déc. 2026) : pays et offres non précisés (NT), équivalent chez Claude (répertoire de connecteurs) → non retenu. Compétences dans Gemini dans Chrome (10 déc. 2026) : équivalent des compétences de Claude → non retenu. Gemini 4 Live (voix locales hors Canada), Gemini Transcribe (API) → exclus.
- Copilot : nouveautés de novembre et décembre 2026 (Cowork Auto, Workspaces, Brand Kit, compétences, « Record a skill ») : comptes professionnels ou inclusion dans Premium non confirmée (FV, techcommunity « What's new in Microsoft Copilot – November 2026 ») → exclus. Fonction =COPILOT() d'Excel : retirée le 14 sept. 2026 (FV). Aperçus audio dans OneDrive : anglais seulement (FV). « Coaching by Copilot » dans Outlook : comptes personnels non mentionnés (NT) → exclus.

---

## 1. La nouvelle application Copilot pour les comptes personnels (Microsoft) — NOUVEAUTÉ

| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | Application Copilot mise à jour (« updated Copilot app »), Microsoft |
| 2 | Nouveauté | Nouvelle interface qui réunit discussion, création d'images et Microsoft 365 ; accès à Word, Excel, Outlook, aux fichiers et au contenu Microsoft 365 depuis l'application ; connexion du courriel, de l'agenda et du stockage en nuage d'un compte personnel (FV) ; les Projets deviennent des « Notebooks » (FV) |
| 3 | Date | Date de lancement non publiée (NT) ; pages d'aide datées du 1er décembre 2026 (FV) ; **date limite : se connecter avant le 31 décembre 2026** pour conserver les conversations et contenus admissibles ; après, migration impossible (FV) |
| 4 | Problème résolu | Une seule application pour discuter avec Copilot et travailler dans ses fichiers Office (DÉ) |
| 5 | Cible | Comptes personnels (compte Microsoft, ou connexion Google ou Apple) (FV, page de dépannage) ; repérage : Notebookcheck |
| 6 | Cas concrets | Vérifier sa migration, retrouver ses Projets devenus Notebooks, mettre de côté les réponses importantes avant le 31 décembre (HY) |
| 7 | Avant / après | Ancienne application et historique éparpillé → une application, historique migré, fichiers dans OneDrive (FV/HY) |
| 8 | Maturité | Disponible ; migration progressive (« most updates are automatic ») (FV) |
| 9 | Canada | Régions non mentionnées sur les pages consultées (NT) ; Cowork (préversion) : États-Unis et Canada seulement (FV, page crédits) |
| 10 | Plateformes | Bureau, web (redirection automatique), mobile (nouvelle application à télécharger parfois) (FV) |
| 11 | Intégrations | Word, Excel, Outlook, OneDrive, courriel, agenda (FV) |
| 12 | Prix | Gratuit dans des limites ; abonnés Microsoft 365 : limites plus élevées (FV) ; Premium : 27 $ CA/mois ou 270 $ CA/an (FV, microsoft.com/en-ca/microsoft-365/premium) |
| 13 | Essai | Version gratuite (FV) |
| 14 | Limites / quotas | Premium : utilisation « Extensive » pour la discussion, le raisonnement approfondi et les Pages (FV, page crédits, déc. 2026) |
| 15 | Sécurité | Comptes personnels et professionnels séparés, sélecteur de compte (FV) |
| 16 | Confidentialité | Plusieurs comptes personnels liés : historiques fusionnés dans le compte Microsoft (FV) |
| 17 | Entraînement | Non précisé sur ces pages (NT) |
| 18 | Stockage | Fichiers partagés et générés dans Copilot stockés dans OneDrive (FV) |
| 19 | Conformité | — (NT) |
| 20 | Limites techniques | Retirés : discussion de groupe, Podcasts, Deep Research (18 août 2026), Copilot sur téléviseurs Samsung et LG (1er déc. 2026) (FV) ; pas d'export complet de l'historique décrit (NT) |
| 21 | Limites opérationnelles | Copilot Tasks passe à Cowork : mémoires de Tasks non migrées, liens partagés inactifs, tâches planifiées désactivées par défaut ; Personnel et Famille perdent Cowork (Premium ou Pro requis) (FV) |
| 22 | Risques | Ne pas se connecter avant le 31 décembre : perte de l'historique admissible (FV) |
| 23 | Apprentissage | Faible (HY) |
| 24 | Intérêt | Élevé et urgent pour quiconque a un historique Copilot (HY) |
| 25 | Verdict | **À TESTER** (et à faire avant le 31 décembre) |

Vérification de la migration (FV, page de dépannage) : se connecter à copilot.com ; si l'on est redirigé vers la nouvelle expérience, le compte a migré ou est en cours ; si l'on reste sur copilot.microsoft.com, il migrera plus tard. En cas de contenu manquant : redémarrer l'application, suivre le lien vers les anciennes conversations, réessayer plus tard.

Sources : https://support.microsoft.com/en-us/microsoft-365-copilot/learning/changes-microsoft-copilot-app ; https://support.microsoft.com/en-us/microsoft-365-copilot/troubleshoot-content-copilot-app ; https://support.microsoft.com/en-us/microsoft-365-copilot/ai-credits-and-limits-for-microsoft-365-subscriptions ; https://www.microsoft.com/en-ca/microsoft-365/premium

---

## 2. Nano Banana 3 dans l'application Gemini (Google) — NOUVEAUTÉ

| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | Nano Banana 3 et nouvelle expérience d'images de l'application Gemini, Google |
| 2 | Nouveauté | Galerie de modèles et de styles ; styles personnalisés (images de référence, couleurs, polices) partageables et appelés par @nom ; édition objet par objet ; fonds transparents ; jusqu'à 4 images à la fois (10 pour AI Pro et Ultra) (FV) ; séparation en calques, recoloration par code hexadécimal, texte dans l'image (FV, page du modèle) |
| 3 | Date | 8 décembre 2026 (FV) |
| 4 | Problème résolu | Visuels cohérents d'une fois à l'autre et retouches ciblées sans tout régénérer (DÉ) |
| 5 | Cible | « Tous les utilisateurs de Gemini de 18 ans et plus » (FV) |
| 6 | Cas concrets | Pictogrammes au même style pour un tableau de routine du matin des enfants et des étiquettes de bacs de rangement, sur fond transparent (HY) |
| 7 | Avant / après | Images disparates trouvées en ligne → une série cohérente créée en une soirée (HY) |
| 8 | Maturité | Déploiement mondial commencé le 8 déc. 2026 ; fonctions variables selon le produit (FV) |
| 9 | Canada | « Rolling out globally » (FV) ; Gemini gratuit offert au Canada (FV, gemini.google/ca) ; Canada non nommé sur la page de Nano Banana 3 (IN) |
| 10 | Plateformes | Application Gemini (web : gemini.google.com/images), Recherche, Gemini Notebook (FV) |
| 11 | Intégrations | Google Pics, Docs, Slides, Drive : abonnés AI Pro et Ultra (FV) |
| 12 | Prix | Gratuit (limites) ; AI Plus 6,99 $ CA/mois, AI Pro 26,99 $ CA/mois, Ultra dès 139,99 $ CA/mois (FV, gemini.google/ca/advanced) |
| 13 | Essai | Offre gratuite (FV) |
| 14 | Limites / quotas | Limites selon l'abonnement, non chiffrées pour les images (FV/NT) ; rechargement aux cinq heures jusqu'à une limite hebdomadaire (FV) |
| 15 | Sécurité | Filigrane invisible SynthID et Content Credentials C2PA sur chaque image (FV) |
| 16 | Confidentialité | Non précisé sur les pages consultées (NT) |
| 17 | Entraînement | Non précisé sur les pages consultées (NT) |
| 18 | Stockage | Non précisé (NT) |
| 19 | Conformité | — (NT) |
| 20 | Limites techniques | Langues du texte dans l'image non listées (NT) ; rendu du français à vérifier (IN) |
| 21 | Limites opérationnelles | 18 ans et plus (FV) |
| 22 | Risques | Fautes dans le texte de l'image ; photos de personnes réelles (HY) |
| 23 | Apprentissage | Faible (HY) |
| 24 | Intérêt | Moyen à élevé pour les familles et les petits projets visuels (HY) |
| 25 | Verdict | **À TESTER** (gratuit ; garder le texte hors de l'image ou le vérifier) |

Pourquoi hors Claude et Copilot : aucune création d'images trouvée dans les pages de Claude consultées (NT) ; Copilot crée et modifie des images (FV, page Premium canadienne ; astuce de l'ép. 7 supprimé), mais les styles personnalisés réutilisables par @nom et les fonds transparents n'ont pas été trouvés dans la documentation Microsoft consultée (NT) → nouveauté sans équivalent confirmé.

Sources : https://blog.google/innovation-and-ai/products/gemini-app/nano-banana-3-gemini-app/ ; https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/ ; https://gemini.google/ca/advanced/

---

## 3. Astuce Claude Pro : planifier janvier avec le connecteur Google Agenda (Anthropic) — ASTUCE

| Critère | Analyse |
|---|---|
| Fonction | Connecteur Google Agenda : voir événements et agendas (y compris partagés), créer, modifier, supprimer des événements, trouver des disponibilités communes, répondre aux invitations, événements récurrents (FV) |
| Offre | « Available for all users on Claude and Claude Desktop » (FV) ; activation : bouton plus > Connecteurs (FV) |
| Approbation | Hors mode Auto, chaque action exige une approbation explicite (FV) |
| Cas | Planifier la rentrée de janvier : repérer les soirs libres, bloquer deux séances de sport et une heure de paperasse par semaine en événements récurrents (HY) |
| Vérification | Relire chaque événement proposé avant d'approuver ; contrôler les fuseaux horaires (HY) |
| Piège | Mode Auto : actions sans demande sauf signalement (FV) → le laisser désactivé pour l'agenda (HY) |
| Confidentialité | Pas d'entraînement sur les données des connecteurs Gmail, Drive, Agenda (FV) ; accès seulement sur demande ; données supprimées avec la conversation (FV) |
| Prix / Canada | Claude Pro en CAD non vérifié (NT) |
| Verdict | **À TESTER** |

Source : https://support.claude.com/en/articles/10166901-use-google-workspace-connectors

---

## 4. Astuce Claude Pro : rassembler les reçus de l'année avec le connecteur Google Drive (Anthropic) — ASTUCE

| Critère | Analyse |
|---|---|
| Fonction | Connecteur Google Drive : chercher et lire Google Docs, Sheets, Slides, PDF, images et fichiers Office ; téléverser, créer des dossiers ; partager, déplacer ou mettre à la corbeille seulement les fichiers créés par Claude (FV) |
| Limite | « Images embedded in documents are not processed » (FV) |
| Cas | Lister dans un tableau les reçus de dons et de frais médicaux de 2026 rangés dans Drive, avec le nom du fichier, la date, le montant, et « à vérifier » quand l'info manque (HY) ; ce n'est pas un conseil fiscal ni financier personnalisé |
| Vérification | Pointer trois lignes au hasard contre le PDF ; total recalculé soi-même (HY) |
| Piège | Reçu scanné en image dans un document Word : non lu (FV) ; reçus hors de Drive oubliés (HY) |
| Confidentialité | Pas d'entraînement sur les données des connecteurs (FV) ; données stockées avec la conversation, supprimées avec elle (FV) |
| Prix / Canada | Claude Pro en CAD non vérifié (NT) |
| Verdict | **À TESTER** |

Source : https://support.claude.com/en/articles/10166901-use-google-workspace-connectors

---

## 5. Astuce Microsoft 365 Premium : le mode « Étudier et apprendre » de Copilot (Microsoft) — ASTUCE

| Critère | Analyse |
|---|---|
| Fonction | Modes de conversation : Réponse rapide, Think Deeper (jusqu'à 10 secondes, modèles de raisonnement d'OpenAI), Study and learn (explique et guide vers la réponse au lieu de la donner, quiz, étapes), Smart, Search (FV) |
| Offre | Article destiné aux comptes personnels : Microsoft 365 Personal, Family, Premium et Pro (FV) ; Study and learn offert à tous les utilisateurs de Copilot (FV) ; Premium : raisonnement approfondi en utilisation « Extensive » (FV) |
| Étapes | Taper la demande, cliquer sur « Quick response » sous la zone de saisie, choisir le mode ; le mode reste actif jusqu'à ce qu'on le désactive (FV) |
| Cas | Apprendre les tableaux croisés dynamiques d'Excel en vingt minutes avant de faire le bilan des dépenses de l'année, avec quiz à la fin (HY) |
| Vérification | Refaire l'exercice soi-même sur un vrai fichier (HY) |
| Piège | Le mode guide au lieu de répondre : le quitter pour une réponse directe (FV/HY) ; certains modes exigent d'être connecté (FV) |
| Prix / Canada | Premium 27 $ CA/mois ou 270 $ CA/an (FV) |
| Verdict | **À TESTER** |

Source : https://support.microsoft.com/en-us/microsoft-copilot/conversation-modes-in-microsoft-copilot ; https://support.microsoft.com/en-us/microsoft-365-copilot/ai-credits-and-limits-for-microsoft-365-subscriptions
