# Productiv'IA (série relancée le 4 décembre 2026), épisode 7 : fiches d'analyse et sources

Recherche : 8 décembre 2026 (heure de l'Est), pages officielles lues le jour même (claude.com/changelog pages 1 à 5 ; centre d'aide Anthropic ; Anthropic Academy ; blogue Google ; android.com/intl/fr_ca/auto ; Microsoft Canada ; blogue Tech Community Microsoft Copilot). Fenêtre d'antériorité : 8 juin 2026 → 8 décembre 2026. Ligne éditoriale du 4 décembre 2026 (PRODUCTION.md, section 0).
Étiquettes : **FV** fait vérifié (source officielle lue), **DÉ** déclaration de l'éditeur, **RI** résultat indépendant, **CA** calcul, **HY** hypothèse, **IN** incertitude, **NT** non trouvé dans les sources consultées.

Composition : 2 nouveautés (1 Claude, 1 Gemini sans équivalent chez Claude/Copilot) + 3 astuces (Claude Pro ×2, Microsoft 365 Premium ×1), conformément à la règle de complément. Les cas pratiques (Sophie, Marc, Nadia et Karim, Julien, Hélène, montants, dates, lieux) sont des exemples fictifs (HY).
Info pratique dite à l'antenne : Claude Sonnet 4.6 quitte le sélecteur de modèles le 8 décembre 2026 (Free, Pro, Max, Ultra), passer à Sonnet 5.5 (FV, changelog 24 nov. 2026).

## Candidats écartés
- Copilot (blogue Tech Community « What's New in Microsoft Copilot, November 2026 ») : Workspaces, Cowork Auto, Copilot dans OneNote, édition Office dans l'application, etc. : public « Frontier » / licences Microsoft 365 Copilot ; aucune offre Personnel, Famille ou Premium nommée (FV) → exclus.
- Copilot Home et Autopilot (25 sept. 2026) : licence Microsoft 365 Copilot, Autopilot en préversion privée pour organisations (selon article tiers citant blogs.microsoft.com ; non relu directement) → exclus.
- Perplexity Computer inclus dans Pro (25 nov. 2026) : équivalent de Cowork (Claude Pro) et de Copilot Cowork (Premium) → non retenu (règle d'équivalence).
- ChatGPT Live Dictation (nov. 2026) : uniquement presse ; page officielle help.openai.com bloquée par le proxy ; la page openai.com « Introducing GPT-Live » (8 juil. 2026) ne parle pas de dictée en direct (FV) → non retenu.
- Claude : MCP elicitation (24 nov. 2026, Pro/Max/Ultra) : technique, dépend du connecteur ; tâches MCP en arrière-plan (24 nov.) : technique ; refonte iOS (20 nov.) : visuelle ; Personal Finance (5 nov., banques É.-U. seulement et connexion bancaire, contraire à l'esprit de l'émission) ; Claude Duet (É.-U., liste d'attente) ; Claude Data (connecteurs d'entrepôt/CRM) ; offres organisation (Meetings, Projects bêta, Tag, Ship, auto-connect…).
- Android Drop de décembre 2026 hors Gemini/productivité : Tap to share, Ask Family Link (É.-U., anglais), Family Hub, monteur vidéo Google Photos, Gboard ASL, émojis 3D.

---

## 1. Cartes de quiz, de traduction et de lien dans l'application mobile Claude (Anthropic) — NOUVEAUTÉ

| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | « Quiz, translation, and link cards on mobile », Anthropic |
| 2 | Nouveauté | Les applications iPhone et Android affichent les cartes de quiz, de traduction et de lien déjà présentes sur le web (FV) |
| 3 | Date | 24 novembre 2026, « Generally available », déploiement en cours (« The cards are rolling out ») (FV) |
| 4 | Problème résolu | Réponses plus lisibles sur petit écran (HY) |
| 5 | Cible | Free, Pro, Max, Team, dernière version de l'application (FV) ; Enterprise non mentionné (NT) |
| 6 | Cas concrets | Traduire les consignes d'arrivée d'un chalet ; quiz de révision du permis à partir d'un texte collé (HY) |
| 7 | Avant / après | Traducteur séparé et fiches papier → tout dans l'application (HY) |
| 8 | Maturité | GA mais déploiement progressif (FV) |
| 9 | Canada | Aucune restriction géographique indiquée (NT) ; disponibilité au Canada supposée comme l'application Claude (HY) |
| 10 | Plateformes | iPhone et Android (FV) ; existait déjà sur le web (DÉ) |
| 11 | Intégrations | — |
| 12 | Prix | Inclus (aucun supplément indiqué) (FV/NT) ; prix Claude Pro en CAD non trouvé sur page officielle canadienne (NT) |
| 13 | Essai | Offre gratuite incluse (FV) |
| 14 | Limites / quotas | Limites habituelles de l'offre (HY) |
| 15 | Sécurité | Carte de lien : charge seulement l'icône du site, pas la page ni l'image ; demande avant d'ouvrir hors de l'application ; sur Android, un site mémorisé s'ouvre sans demander (FV) |
| 16 | Confidentialité | Rien de propre aux cartes (NT) ; règles habituelles des conversations (HY) |
| 17 | Entraînement | NT pour la fonction |
| 18 | Stockage | NT |
| 19 | Conformité | Team : les admins peuvent désactiver les cartes avec le même réglage que sur le web (FV) |
| 20 | Limites techniques | Langues des cartes de traduction non précisées (NT) ; fonctionnement détaillé des quiz non décrit (NT) |
| 21 | Limites opérationnelles | Titre et texte de la carte de lien écrits par Claude, pas par le site (FV) |
| 22 | Risques | Erreur de traduction sur un chiffre ; code d'accès laissé dans une conversation (HY) |
| 23 | Apprentissage | Nul (HY) |
| 24 | Intérêt | Moyen (HY) |
| 25 | Verdict | **À SURVEILLER** (déploiement progressif, documentation mince) |

Source : https://claude.com/changelog/cards-come-to-iphone-and-android

## 2. Gemini dans Android Auto : commandes de courriel et d'agenda (Google) — NOUVEAUTÉ (sans équivalent Claude/Copilot)

| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | Gemini dans Android Auto, Google (Android Drop de décembre 2026) |
| 2 | Nouveauté | Vérifier la boîte de réception, résumer de longs courriels, marquer d'une étoile, reprogrammer des événements d'agenda à la voix (FV, blog.google) |
| 3 | Date | 1er décembre 2026 (FV) |
| 4 | Problème résolu | Gérer courriel et agenda sans toucher au téléphone en conduisant (DÉ) |
| 5 | Cible | Conducteurs Android Auto avec Gemini (FV) |
| 6 | Cas concrets | Exemple de l'éditeur relayé par la presse : mettre à jour un rendez-vous déplacé d'une heure selon un courriel (RI, Android Authority) ; rendez-vous chez le dentiste, courriel de l'association de parents (HY) |
| 7 | Avant / après | Correction au bureau → deux phrases au volant + vérification à l'arrêt (HY) |
| 8 | Maturité | Déploiement progressif côté serveur (FV, android.com fr_CA) |
| 9 | Canada | Annonce : « countries where Android Auto and Gemini are supported » (FV, presse citant Google ; blog.google : disponibilité par pays où Android Auto et Gemini sont pris en charge) ; Canada dans la liste des pays Android Auto et Gemini intégré à Android Auto (FV, android.com/intl/fr_ca/auto) ; couverture du Canada pour les nouvelles commandes déduite (CA/IN) |
| 10 | Plateformes | Android 11 ou plus, application Gemini, pas limité aux Pixel (FV/RI) |
| 11 | Intégrations | Gmail, Google Agenda (FV) ; Tasks, Keep, applis Samsung (FV, billet du 20 nov. 2025) |
| 12 | Prix | Aucun prix mentionné (NT) |
| 13 | Essai | — |
| 14 | Limites / quotas | NT |
| 15 | Sécurité | Information de sécurité non trouvée dans les sources publiques consultées (NT) |
| 16 | Confidentialité | Pas de section dédiée dans les annonces (NT) ; politique générale Google (HY) |
| 17 | Entraînement | NT |
| 18 | Stockage | NT |
| 19 | Conformité | NT |
| 20 | Limites techniques | Gemini Live pas encore offert sur Android Auto (FV, fr_CA) |
| 21 | Limites opérationnelles | Mauvaise compréhension vocale possible (HY) |
| 22 | Risques | Distraction au volant ; résumé incomplet (HY) |
| 23 | Apprentissage | Faible (HY) |
| 24 | Intérêt | Élevé pour conducteurs Android/Gmail (HY) |
| 25 | Verdict | **À TESTER** (conducteurs Android Auto + Gmail/Agenda) |

Justification d'inclusion : aucune intégration Android Auto de Claude ni de Copilot annoncée sur les pages officielles consultées (NT) → pas d'équivalent.
Sources : https://blog.google/products-and-platforms/platforms/android/android-drop-december-2026/ ; https://www.android.com/intl/fr_ca/auto/ ; repérage : https://www.androidauthority.com/gemini-android-auto-gmail-calendar-controls-3741734/

## 3. Recherche (Research) dans Claude Pro (Anthropic) — ASTUCE

| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | Research, Anthropic |
| 2 | Astuce | Rapport sourcé sur les documents d'un voyage en voiture aux États-Unis avec enfants mineurs, sources officielles exigées dans la demande (HY) |
| 3 | Date | Fonction existante, plus de 6 mois (astuce, pas une nouveauté) |
| 4 | Problème résolu | Paperasse dispersée sur de nombreux sites (HY) |
| 5 | Cible | Offres payantes Pro, Max, Ultra, Team, Enterprise (FV) |
| 6 | Cas concrets | Voyage familial (HY) ; changement d'adresse (HY) |
| 7 | Avant / après | Soirée de 15 onglets → rapport + 30 min de vérification (HY) |
| 8 | Maturité | Disponible (FV) |
| 9 | Canada | NT spécifique ; Claude Pro offert au Canada (HY, épisodes précédents) |
| 10 | Plateformes | Web, Desktop, Mobile (FV) |
| 11 | Intégrations | Connecteurs sur web/bureau ; la Recherche sur mobile ignore les connecteurs (FV) |
| 12 | Prix | Inclus dans Pro (FV) ; CAD non trouvé (NT) |
| 13 | Essai | NT |
| 14 | Limites / quotas | Mêmes limites que les conversations, mais consommées plus vite (FV) |
| 15 | Sécurité | NT |
| 16 | Confidentialité | NT pour la fonction |
| 17 | Entraînement | NT |
| 18 | Stockage | NT |
| 19 | Conformité | Team/Enterprise : admins peuvent désactiver les modèles utilisés (FV) |
| 20 | Limites techniques | Activer d'abord la recherche web ; si Claude ne lance pas la recherche, lui demander « use the research tool » (FV) ; citations non mentionnées par la page (NT) → astuce : les exiger |
| 21 | Limites opérationnelles | Durée non indiquée (NT) |
| 22 | Risques | Résumé erroné, exigences qui changent, pas un avis juridique (HY) |
| 23 | Apprentissage | Faible (HY) |
| 24 | Intérêt | Élevé (HY) |
| 25 | Verdict | **À TESTER** |

Source : https://support.claude.com/en/articles/11088861-use-research-on-claude

## 4. Création d'images dans Copilot, Microsoft 365 Premium (Microsoft) — ASTUCE

| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | Création d'images par IA dans Copilot, Microsoft |
| 2 | Astuce | Illustration sans texte pour une affiche de collecte de jouets ; texte ajouté à la main dans Word/PowerPoint (HY) |
| 3 | Date | Fonction existante (astuce) |
| 4 | Problème résolu | Visuels pour événements personnels (HY) |
| 5 | Cible | Titulaire de l'abonnement Premium (FV : fonctions IA réservées au titulaire, non partageables) |
| 6 | Cas concrets | Affiche de quartier, invitation (HY) |
| 7 | Avant / après | Une heure de recherche d'image libre → quelques minutes (HY) |
| 8 | Maturité | Disponible (FV) |
| 9 | Canada | Offre Premium vendue au Canada (FV, microsoft.com/en-ca) |
| 10 | Plateformes | Copilot (web, applications) (HY) |
| 11 | Intégrations | Word, PowerPoint avec Copilot inclus dans Premium (FV, support.microsoft.com) |
| 12 | Prix | 27,00 $ CA/mois ou 270,00 $ CA/an (FV, page canadienne) |
| 13 | Essai | NT |
| 14 | Limites / quotas | « Extensive usage » ; limites d'usage s'appliquent, sans chiffre (FV/NT) |
| 15 | Sécurité | NT |
| 16 | Confidentialité | Règles propres à la création d'images non détaillées sur la page consultée (NT) |
| 17 | Entraînement | NT |
| 18 | Stockage | NT |
| 19 | Conformité | NT |
| 20 | Limites techniques | Texte déformé possible dans les images générées (HY, connaissance générale) |
| 21 | Limites opérationnelles | Réservé au titulaire (FV) |
| 22 | Risques | Imitation de marques ou logos ; photos de personnes sans accord (HY) |
| 23 | Apprentissage | Faible (HY) |
| 24 | Intérêt | Moyen à élevé (HY) |
| 25 | Verdict | **À TESTER** (abonnés Premium) |

Sources : https://www.microsoft.com/en-ca/microsoft-365/buy/compare-all-microsoft-365-products ; https://support.microsoft.com/en-us/topic/introducing-microsoft-365-premium-6ce57e9b-24ce-4f0c-8f12-4c0172fd0724

## 5. Créer une compétence (skill) en discutant avec Claude (Anthropic) — ASTUCE

| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | Skills (compétences), création par conversation, Anthropic |
| 2 | Astuce | Compétence « bilan de budget mensuel » à partir d'un relevé CSV téléchargé à la main et d'un exemple de bilan (HY) |
| 3 | Date | Fonction existante (astuce) |
| 4 | Problème résolu | Routines répétitives réexpliquées chaque mois (HY) |
| 5 | Cible | Free, Pro, Max, Ultra, Team, Enterprise (FV) |
| 6 | Cas concrets | Budget mensuel ; compte rendu de copropriété ; liste d'épicerie (HY) |
| 7 | Avant / après | 1 h/mois → une phrase + 10 min de vérification (HY) |
| 8 | Maturité | Disponible (FV) |
| 9 | Canada | NT spécifique (HY : comme Claude) |
| 10 | Plateformes | Applications Claude ; Claude Code ; API en bêta (FV) |
| 11 | Intégrations | Fichiers joints ; outils connectés mentionnés dans le tutoriel (FV) |
| 12 | Prix | Inclus (FV) ; CAD non trouvé (NT) |
| 13 | Essai | Offre gratuite incluse (FV) |
| 14 | Limites / quotas | NT |
| 15 | Sécurité | Exige l'exécution de code (« Code execution and file creation ») (FV) |
| 16 | Confidentialité | NT ; conseil : retirer les numéros de compte (HY) |
| 17 | Entraînement | NT |
| 18 | Stockage | Gérées dans Personnaliser > Compétences (FV) |
| 19 | Conformité | Team/Enterprise : activées par le propriétaire (FV) |
| 20 | Limites techniques | Vérifier dans les étapes que la compétence est chargée (FV, tutoriel) |
| 21 | Limites opérationnelles | Itérer : tester puis demander des corrections (FV) |
| 22 | Risques | Classement erroné ; pas un conseil financier personnalisé (HY) |
| 23 | Apprentissage | Moyen (HY) |
| 24 | Intérêt | Élevé (HY) |
| 25 | Verdict | **À TESTER** |

Information connexe : les styles personnalisés sont migrés automatiquement en compétences (désactivées par défaut), les styles prédéfinis Concise, Explanatory et Formal disparaissent (FV, support.claude.com/en/articles/10181068 ; date de migration NT).
Sources : https://support.claude.com/en/articles/12512180-what-are-skills ; https://academy.claude.com/tutorials/how-to-create-a-skill-with-claude-through-conversation ; https://support.claude.com/en/articles/10181068-configure-and-use-styles
