# Productiv'IA (série relancée le 4 décembre 2026), épisode 8 : fiches d'analyse et sources

Recherche : 9 décembre 2026 (heure de l'Est), pages officielles lues le jour même (claude.com/changelog ; centre d'aide Anthropic ; documentation Claude Science ; centre d'aide Microsoft ; notes de version de Gemini). Fenêtre d'antériorité : 9 juin 2026 → 9 décembre 2026. Ligne éditoriale du 4 décembre 2026 (PRODUCTION.md, section 0).
Étiquettes : **FV** fait vérifié (source officielle lue), **DÉ** déclaration de l'éditeur, **RI** résultat indépendant, **CA** calcul, **HY** hypothèse, **IN** incertitude, **NT** non trouvé dans les sources consultées.

Composition : 3 nouveautés Claude (mode vocal avec outils connectés et français ; Reflect, rappels de pause et heures calmes ; Claude Science dans Claude) + 2 astuces (Microsoft 365 Premium ×1 : discuter avec un document dans Word ; Claude Pro ×1 : photos de reçus des achats des Fêtes mises en tableau), conformément à la règle de complément : aucune nouveauté grand public de Copilot de moins de 6 mois dont l'inclusion dans Microsoft 365 Premium est confirmée par une page officielle n'a été trouvée (voir écartés). Les cas pratiques (Julie, Martin, Sandrine, Paul, Léa, montants, dates) sont des exemples fictifs (HY).

## Candidats écartés
- Intuit QuickBooks dans Claude (8 déc. 2026) : « available on all plans in the US » (FV) → États-Unis seulement, logiciel comptable d'entreprise → exclus.
- Claude Tag dans Slack, page Plugins Enterprise, auto-connect, contrôle de l'accès mobile, étiquettes de sensibilité, AWS AI Factories, Terraform, Managed Agents (nov.-déc. 2026) : offres organisation ou développeurs (FV) → exclus.
- Claude Dashboards (8 oct. 2026) : entrepôts de données (Redshift, BigQuery, Snowflake…) et Salesforce (FV) ; Claude Motion : Team et Enterprise (FV) → exclus.
- Accès au réseau local dans le navigateur de Claude Desktop (29 oct. 2026) : permission technique, aucun cas d'usage décrit (FV) → mineur.
- Smart reports (10 sept. 2026) : Enterprise seulement (FV) → exclus.
- Copilot dans Excel, « Record a skill » (page d'aide datée du 2 déc. 2026, « rolling out to production ») : la page ne dit pas quelles offres l'incluent (NT) ; un article tiers ne le confirme pas non plus → inclusion dans Premium non vérifiée → à revérifier.
- Compétences dans Copilot Chat (page du 19 nov. 2026) : « available only to users with Microsoft Copilot (Premium) », formule qui désigne la licence professionnelle Copilot et non l'abonnement Microsoft 365 Premium grand public (IN) → exclus faute de confirmation.
- Nouvelle application Copilot et échéance du 31 décembre 2026 : déjà mentionnée à l'épisode 1 (fiche Copilot Cowork) → simple rappel à l'antenne, pas un élément.
- ChatGPT (nov.-déc. 2026, repérés via Releasebot ; help.openai.com bloquée par le proxy) : Tax Checkup, films et spectacles, cartes-cadeaux, Health : États-Unis seulement ; ChatGPT Space (20 nov., Plus) : équivalent des artefacts et de Claude Docs ; GPT-6.2 : modèle sans usage concret nouveau → non retenus.
- Gemini (17-19 nov. 2026) : utilisation de l'ordinateur sur Mac, appels aux commerces, transfert de courriel, textos, Google Pay : États-Unis et anglais (FV) → exclus. Tâches gratuites : déjà traitées (ép. 1).
- Perplexity Computer (25 nov.) : équivalent de Cowork (déjà écarté ép. 7).

Rappel pratique dit à l'antenne : comptes personnels Copilot, se connecter à la nouvelle application avant le 31 décembre 2026 pour conserver les conversations admissibles (FV, support.microsoft.com « Copilot app updates for personal, work, and school accounts »).

---

## 1. Mode vocal de Claude avec outils connectés et français (Anthropic) — NOUVEAUTÉ

| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | Voice mode (mode vocal) sur Claude Opus, Sonnet et Haiku, avec outils connectés et nouvelles langues, Anthropic |
| 2 | Nouveauté | Le mode vocal fonctionne avec Opus, Sonnet et Haiku (changement de modèle en cours de conversation), peut utiliser les outils connectés, et parle beaucoup plus de langues dont le français (FV) |
| 3 | Date | 23 juillet 2026, bêta (FV, changelog) |
| 4 | Problème résolu | Faire le point sur ses courriels et son agenda les mains occupées (HY) |
| 5 | Cible | Toutes les offres (Free, Pro, Max, Ultra, Team, Enterprise) (FV) |
| 6 | Cas concrets | Bilan de la semaine à voix haute en préparant le souper (Gmail + Google Agenda) ; brouillon de réponse dicté (HY) |
| 7 | Avant / après | Ouvrir trois applications au téléphone → une conversation à voix haute, transcription conservée (HY) |
| 8 | Maturité | Bêta ; langues autres que l'anglais en bêta (FV) |
| 9 | Canada | Aucune restriction géographique indiquée pour la fonction (NT) ; Canada parmi les régions prises en charge par Anthropic (FV, ép. précédentes) |
| 10 | Plateformes | Mobile (conçu d'abord pour le téléphone), bureau, web ; aussi depuis l'Apple Watch (FV) |
| 11 | Intégrations | Gmail, Google Agenda, Google Docs, Slack, recherche web (FV, centre d'aide) |
| 12 | Prix | Inclus (FV) ; Free : Haiku et un seul outil connecté ; offres payantes : autres modèles et tous les outils (FV) ; prix Pro en CAD non vérifié (NT) |
| 13 | Essai | Offre gratuite incluse avec limites (FV) |
| 14 | Limites / quotas | Compte dans les limites d'utilisation habituelles de l'offre (FV) ; plusieurs outils à la fois peuvent ajouter un court délai (FV) |
| 15 | Sécurité | Étape d'approbation avant action non décrite sur la page d'aide (NT) |
| 16 | Confidentialité | « Your speech is converted to text, the recording is deleted, and the transcript is saved in your chat history » (FV) ; partage facultatif des enregistrements pour améliorer le service (Free, Pro, Max, Ultra) (FV) |
| 17 | Entraînement | Enregistrements audio : seulement si l'utilisateur choisit de les partager (FV) ; transcriptions : règles habituelles (HY) |
| 18 | Stockage | Transcription dans l'historique des conversations (FV) |
| 19 | Conformité | Enterprise : désactivation via le soutien (FV) |
| 20 | Limites techniques | Claude Fable non disponible en vocal (FV) ; voix prédéfinies en nombre limité (FV) ; mains libres conçu pour un endroit calme, appuyer pour parler recommandé dans le bruit (FV) |
| 21 | Limites opérationnelles | Langue réglée dans Réglages > Capacités > Voix > Langue parlée (FV) |
| 22 | Risques | Erreur de compréhension d'un nom ou d'une heure ; envoi non souhaité si on demande d'agir (HY) ; transcription conservée (FV) |
| 23 | Apprentissage | Faible (HY) |
| 24 | Intérêt | Élevé pour les parents et les personnes souvent en mouvement (HY) |
| 25 | Verdict | **À TESTER** (en français, avec vérification à l'écran) |

Sources : https://claude.com/changelog/voice-mode-models-tools-languages ; https://support.claude.com/en/articles/11101966-use-voice-mode

---

## 2. Reflect (bilan mensuel), rappels de pause et heures calmes (Anthropic) — NOUVEAUTÉ

| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | Monthly recap (Reflect), break reminders et quiet hours, Anthropic |
| 2 | Nouveauté | Bilan mensuel de l'utilisation de Claude (thèmes, jour et heure les plus actifs, nombre de conversations, temps estimé, répartition des sujets, pistes) ; rappels de pause après un temps quotidien choisi ; heures calmes avec rappel à l'ouverture (FV) |
| 3 | Date | 9 juillet 2026, bêta (FV, changelog) |
| 4 | Problème résolu | Savoir où passe son temps et fixer des limites à son usage de l'IA (HY) |
| 5 | Cible | Free, Pro, Max, Ultra ; pas Team ni Enterprise (FV) |
| 6 | Cas concrets | Repérer que l'on utilise Claude tard le soir et fixer des heures calmes ; objectifs avec suivis planifiés (Pro) (HY sur le scénario) |
| 7 | Avant / après | Impression vague → chiffres et thèmes, limites choisies (HY) |
| 8 | Maturité | Bêta, déploiement progressif (FV) |
| 9 | Canada | NT spécifique ; comme Claude (HY) |
| 10 | Plateformes | Bilan : web, Claude Desktop, iOS et Android ; rappels et heures calmes réglés sur le web ou Desktop, appliqués aussi sur mobile (FV) |
| 11 | Intégrations | Inclut les tâches Cowork et sessions Claude Code dans le nuage ; exclut incognito, santé, Personal Finance, sessions locales ; contenu brut des services connectés exclu, résumés possibles (FV) |
| 12 | Prix | Inclus (FV) ; Pro, Max, Ultra : objectifs avec suivis planifiés (FV) ; CAD non vérifié (NT) |
| 13 | Essai | Offre gratuite incluse (FV) |
| 14 | Limites / quotas | Distinct des limites d'utilisation de l'offre (FV) |
| 15 | Sécurité | Sujets sensibles ou de détresse non détaillés, ressources de soutien possibles (FV) |
| 16 | Confidentialité | Exige la mémoire activée (FV) ; bilans conservés jusqu'à suppression ; « Delete stored reflections », irréversible, ne supprime pas les conversations (FV) |
| 17 | Entraînement | NT |
| 18 | Stockage | Bilans enregistrés, identiques entre appareils ; présents dans l'export de données ; bilans des mois antérieurs susceptibles d'être supprimés à partir du 7 déc. 2026 (FV) |
| 19 | Conformité | — |
| 20 | Limites techniques | « Time spent » est une estimation, exclut en général l'utilisation de l'ordinateur ; le rappel peut compter le temps où Claude est ouvert dans une autre fenêtre (FV) |
| 21 | Limites opérationnelles | « Neither is a hard lock » : on peut toujours continuer (FV) ; aucun interrupteur séparé pour le bilan : désactiver « Generate memory from chats » (FV) ; effet sur notifications et tâches planifiées non décrit (NT) |
| 22 | Risques | Prendre l'estimation pour une mesure exacte ; mémoire activée non souhaitée (HY) |
| 23 | Apprentissage | Nul (HY) |
| 24 | Intérêt | Moyen à élevé (gestion du temps) (HY) |
| 25 | Verdict | **À TESTER** |

Sources : https://claude.com/changelog/monthly-recap-and-break-reminders ; https://support.claude.com/en/articles/15672559-see-your-monthly-recap ; https://support.claude.com/en/articles/15672868-set-break-reminders-and-quiet-hours

---

## 3. Claude Science dans Claude (Anthropic) — NOUVEAUTÉ

| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | Claude Science in Claude, Anthropic |
| 2 | Nouveauté | Les outils de recherche de Claude Science arrivent dans Claude (web et application de bureau) sous forme de plugins ; l'application autonome ferme (FV) |
| 3 | Date | 2 décembre 2026, bêta (FV, changelog) ; application autonome utilisable jusqu'au 16 déc. 2026 (FV) |
| 4 | Problème résolu | Analyser un fichier de données, produire figures et tableaux, choisir un test statistique, sans coder (DÉ) |
| 5 | Cible | Pro, Max, Ultra d'abord ; Team et Enterprise ensuite (FV) |
| 6 | Cas concrets | Comparer la consommation d'électricité de deux hivers à partir d'un C S V téléchargé à la main (HY) |
| 7 | Avant / après | Tableur et calculs à la main → figure et explication du test en une demande (HY) |
| 8 | Maturité | Bêta ; ne fonctionne pas encore dans la nouvelle version des projets (FV) |
| 9 | Canada | NT spécifique ; comme Claude (HY) |
| 10 | Plateformes | Ajout sur ordinateur seulement (claude.ai/science), « You can't add them on a phone or tablet » (FV) |
| 11 | Intégrations | Plugin « Research and analysis » ; plugins « Life sciences » reliés à PubMed, ClinicalTrials, ChEMBL, bioRxiv (FV) |
| 12 | Prix | Inclus dans Pro (aucun supplément mentionné) (FV/NT) ; CAD non vérifié (NT) |
| 13 | Essai | Pas d'offre gratuite (FV : Pro et plus) |
| 14 | Limites / quotas | NT spécifique |
| 15 | Sécurité | Claude peut demander d'approuver le code avant de l'exécuter (FV) ; outil « Reviewer » pour faire vérifier son travail (FV) |
| 16 | Confidentialité | Exige l'exécution de code ; réglages « Allow plugin-listed web requests » et « Use the internet while making files » activés par l'installation (FV) |
| 17 | Entraînement | NT |
| 18 | Stockage | Données en mémoire effacées quand la conversation est inactive, rechargées au besoin (FV) |
| 19 | Conformité | Enterprise : API de conformité (FV) ; « not intended for clinical or diagnostic use » (FV) |
| 20 | Limites techniques | Conversation non incognito requise pour la première analyse (FV) |
| 21 | Limites opérationnelles | Nommer « Claude Science » dans la demande (FV) |
| 22 | Risques | Conclusions tirées d'un petit échantillon ; corrélation prise pour une cause (HY) |
| 23 | Apprentissage | Moyen (HY) |
| 24 | Intérêt | Moyen pour le grand public, élevé pour les curieux de données (HY) |
| 25 | Verdict | **À SURVEILLER** (outil de recherche en bêta, pensé d'abord pour les chercheurs) |

Sources : https://claude.com/changelog/claude-science-moving-into-claude ; https://claude.com/docs/claude-science-in-claude/overview ; https://claude.com/docs/claude-science-in-claude/get-started

---

## 4. Astuce Microsoft 365 Premium : discuter avec un document dans Word (Microsoft) — ASTUCE

| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | Chat with Copilot about your Word document, Microsoft |
| 2 | Astuce | Poser des questions précises à une longue police d'assurance auto avant son renouvellement, avec références vers les passages du document (HY sur le scénario ; références FV) |
| 3 | Date | Fonction existante (astuce) |
| 4 | Problème résolu | Comprendre un long contrat sans tout lire d'un coup (HY) |
| 5 | Cible | Crédits d'IA utilisables dans Word pour Personnel, Famille, Premium et Pro (FV, FAQ Microsoft) ; sur Famille et Premium, réservé au titulaire (FV) |
| 6 | Cas concrets | Police d'assurance auto ; bail ; conditions d'un forfait cellulaire (HY) |
| 7 | Avant / après | Lecture de 30 pages → questions ciblées, réponses avec références (HY) |
| 8 | Maturité | Disponible ; « Chat with Copilot » sur un passage surligné encore en déploiement (FV) |
| 9 | Canada | Microsoft 365 Premium vendu au Canada (FV, ép. 1 et 4) |
| 10 | Plateformes | Word pour Microsoft 365 (Windows), Mac, web, iPad (FV) |
| 11 | Intégrations | Image collée dans la zone de demande (FV) |
| 12 | Prix | Premium 27 $ CA/mois ou 270 $ CA/an (FV, microsoft.com/en-ca, ép. 1 et 4, non relu aujourd'hui) |
| 13 | Essai | NT aujourd'hui |
| 14 | Limites / quotas | Crédits d'IA (montants non précisés sur la FAQ) (FV/NT) |
| 15 | Sécurité | NT |
| 16 | Confidentialité | NT pour la fonction ; conseil : retirer numéros de police inutiles (HY) |
| 17 | Entraînement | NT |
| 18 | Stockage | NT |
| 19 | Conformité | — |
| 20 | Limites techniques | Longueur maximale non indiquée (NT) ; Copilot considère tout le document mais ne cite pas toujours le contenu de la fin (FV, page « Create a summary ») ; ouverture des PDF dans Word non décrite (NT) |
| 21 | Limites opérationnelles | Résumé automatique en tête de document : licence professionnelle seulement (FV) |
| 22 | Risques | Réponse fausse sur une exclusion ; le contrat fait foi, appeler l'assureur (HY) |
| 23 | Apprentissage | Faible (HY) |
| 24 | Intérêt | Élevé (HY) |
| 25 | Verdict | **À TESTER** |

Sources : https://support.microsoft.com/en-gb/word/copilot/chat-with-copilot-about-your-word-document ; https://support.microsoft.com/en-au/office/create-a-summary-of-your-document-with-copilot-in-word-79bb7a0a-3bf7-41fe-8c09-56f855b669bf ; https://support.microsoft.com/en-us/microsoft-365-copilot/frequently-asked-questions-about-copilot-in-microsoft-365-subscriptions

---

## 5. Astuce Claude Pro : photos des reçus des Fêtes mises en tableau (Anthropic) — ASTUCE

| # | Critère | Analyse |
|---|---|---|
| 1 | Nom, éditeur | Téléversement d'images dans Claude, Anthropic |
| 2 | Astuce | Photographier les reçus des achats des Fêtes et obtenir un tableau (magasin, date, article, montant, date limite de retour indiquée sur le reçu) (HY sur le scénario) |
| 3 | Date | Fonction existante (astuce) |
| 4 | Problème résolu | Retrouver un reçu et ne pas rater une date de retour ou d'échange (HY) |
| 5 | Cible | Toutes offres ; limites par offre non détaillées sur la page (FV/NT) |
| 6 | Cas concrets | Reçus des cadeaux ; garanties d'électroménagers ; dépenses d'une fête partagée entre amis (HY) |
| 7 | Avant / après | Boîte à chaussures de reçus → tableau trié par date limite (HY) |
| 8 | Maturité | Disponible (FV) |
| 9 | Canada | Comme Claude (HY) |
| 10 | Plateformes | Applications Claude (HY : prise de photo sur mobile) |
| 11 | Intégrations | Images JPEG, PNG, GIF, WebP ; jusqu'à 20 fichiers par conversation ; 500 Mo par fichier ; images jusqu'à 8 000 × 8 000 pixels, 1 000 × 1 000 ou plus recommandé (FV) |
| 12 | Prix | Inclus (FV/NT) ; CAD non vérifié (NT) |
| 13 | Essai | Offre gratuite (HY) |
| 14 | Limites / quotas | 20 fichiers par conversation (FV) |
| 15 | Sécurité | NT |
| 16 | Confidentialité | Reçus : quatre derniers chiffres de carte, nom ; à masquer (HY) |
| 17 | Entraînement | NT |
| 18 | Stockage | Dans la conversation (HY) |
| 19 | Conformité | — |
| 20 | Limites techniques | Reçus thermiques pâles, photo floue : erreurs de lecture (HY) |
| 21 | Limites opérationnelles | Les politiques de retour ne sont pas toujours imprimées sur le reçu : vérifier sur le site du magasin (HY) |
| 22 | Risques | Montant ou date mal lu (HY) |
| 23 | Apprentissage | Nul (HY) |
| 24 | Intérêt | Élevé en décembre (HY) |
| 25 | Verdict | **À TESTER** |

Source : https://support.claude.com/en/articles/8241126
