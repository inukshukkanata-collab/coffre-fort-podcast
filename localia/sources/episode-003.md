# Local'IA, épisode 3 : fiche des sources (15 décembre 2026)

Fenêtre de veille : 15 juin 2026 au 15 décembre 2026. Étiquettes : FV fait vérifié (lu sur la source officielle), DÉ déclaration de l'éditeur, RI résultat indépendant, CA calcul, HY hypothèse, IN incertitude, NT non trouvé.

Thème : l'enveloppe de l'assistant (interface, mémoire, recherche dans ses documents).

## 1. Open WebUI Desktop 0.1 (Open WebUI)

| Critère | Contenu | Étiquette |
|---|---|---|
| Nom et éditeur | Open WebUI Desktop, projet Open WebUI | FV |
| Nouveauté exacte | Version 0.1 : l'application se concentre sur l'exécution locale d'Open WebUI ; retrait des connexions à des serveurs distants, de la barre flottante (voix, captures) et du terminal intégré ; option llama.cpp désactivée par défaut ; raccourci Cmd+Maj+O | FV (notes de version v0.1.0, blogue v0.13) |
| Date de lancement | Annoncée avec Open WebUI 0.13 (notes du 3 nov. 2026, billet de blogue du 4 nov. 2026). Versions 0.0.x antérieures (dès avril 2026, hors fenêtre) | FV (blogue) ; jour exact de la v0.1.0 : IN |
| Problème résolu | Installer l'interface sans Docker ni Python | HY |
| Brique de l'assistant | Interface | HY |
| Cas concrets | Assistant partagé du foyer avec comptes locaux ; modèle personnalisé « Correcteur » | HY |
| Avant / après | Outil de bidouilleur → outil de la maison | HY |
| Maturité | Jeune (0.1) ; versions 0.0.x qualifiées d'« Early Alpha » dans un ancien README | FV + IN |
| Disponibilité au Canada | Téléchargement libre | HY |
| Plateformes | mac OS 12+, build arm64 (Apple Silicon) ; 5 Go de disque | FV (README) |
| Intégrations | Se connecte à Ollama (adresse suggérée dans Open WebUI 0.14) ou llama.cpp intégré | FV |
| Prix | Gratuit | FV |
| Licence | AGPL-3.0 | FV |
| Taille / mémoire | Pas de modèle inclus ; empreinte mémoire de l'application non publiée | NT |
| Adéquation 24 Go | Un seul moteur à la fois (Ollama ou llama.cpp), sinon deux modèles chargés | HY |
| Sécurité | Information de sécurité non trouvée dans les sources publiques consultées | NT |
| Confidentialité | « Desktop does not collect usage data » ; internet requis pour l'installation et les mises à jour | DÉ + FV |
| Télémétrie | Aucune selon le README | DÉ |
| Stockage | Emplacement des données non précisé | NT |
| Limites techniques | Jeune version ; changements de cap entre versions | FV |
| Limites opérationnelles | Mises à jour automatiques optionnelles (Réglages → À propos) : connexion réseau | FV |
| Risques | Activer par erreur le moteur llama.cpp en plus d'Ollama | HY |
| Apprentissage | Faible | HY |
| Équivalent grands assistants | Interface proche de ChatGPT / Claude ; manquent les applications mobiles synchronisées | HY |
| Verdict | À TESTER | |

Sources : https://openwebui.com/blog/v0-13-0-your-model-gets-a-computer ; https://github.com/open-webui/desktop ; https://github.com/open-webui/desktop/releases ; https://newreleases.io/project/github/open-webui/desktop/release/v0.1.0 (repérage)

## 2. Open WebUI 0.14.0 (Open WebUI)

| Critère | Contenu | Étiquette |
|---|---|---|
| Nom et éditeur | Open WebUI 0.14.0 | FV |
| Nouveauté exacte | Mémoires personnelles de projet (dans un dossier) ; option « Folder only » qui limite mémoire et recherche dans les anciennes conversations au projet ; citations au paragraphe, ouverture de la page citée d'un PDF ; reclassement (« Rerank results », « Decisions API ») ; « Reindex Vectors » en arrière-plan ; adresse Ollama suggérée | FV (notes de version) |
| Date de lancement | 7 décembre 2026 | FV (PyPI + GitHub) |
| Problème résolu | Contexte à recoller à chaque conversation ; citations vagues | HY |
| Brique de l'assistant | Mémoire et recherche dans ses documents | HY |
| Cas concrets | Projet « Rénovation » (dimensions, budget de 12 000 $ CA fictif) ; guide de régime de retraite en PDF avec citation | HY |
| Avant / après | Recoller le contexte → mémoire de projet ; chercher la page → clic sur la citation | HY |
| Maturité | Version majeure ; changements de schéma de base de données, outils renommés (mémoire → « update_memory »), méthodes « async def » obligatoires | FV |
| Disponibilité au Canada | Libre | HY |
| Plateformes | Python / Docker / Open WebUI Desktop | FV |
| Intégrations | Ollama, MCP (OAuth 2.1), CalDAV (iCloud, Fastmail, Nextcloud), iCal | FV |
| Prix | Gratuit | FV |
| Licence | Licence du projet Open WebUI (non relue ce jour) | IN |
| Taille / mémoire | Mémoire de projet : texte en base locale ; reclassement : modèle supplémentaire possible | HY |
| Adéquation 24 Go | Mémoire : négligeable ; reclassement : à éviter au début sur 24 Go | HY |
| Sécurité | Version de sécurité, correctifs non détaillés, mise à jour recommandée | FV |
| Confidentialité | Tout local par défaut ; synchronisation de calendriers et publication par lien = données hors du Mac (optionnel) | FV + HY |
| Télémétrie | Non mentionnée dans les notes | NT |
| Stockage | Base de données locale d'Open WebUI | HY |
| Limites techniques | La mémoire dépend de l'appel d'outil par le modèle | HY |
| Limites opérationnelles | Scripts et intégrations à revoir (API déplacées : /api/v1/system_model, /api/v1/runs) | FV |
| Risques | Réponse non soutenue par la citation | HY |
| Apprentissage | Moyen | HY |
| Équivalent grands assistants | Projets avec mémoire (Claude, ChatGPT) ; citations précises (NotebookLM) | HY |
| Verdict | À TESTER (mise à jour recommandée pour la sécurité) | |

Sources : https://github.com/open-webui/open-webui/releases/tag/v0.14.0 ; https://pypi.org/project/open-webui/

## 3. EmbeddingGemma 2 (Google)

| Critère | Contenu | Étiquette |
|---|---|---|
| Nom et éditeur | EmbeddingGemma 2, Google DeepMind | FV |
| Nouveauté exacte | Modèle de plongement multimodal (texte, code, image, audio, vidéo) dans un même espace ; 740 M paramètres (texte 270 M, vision 170 M, audio 300 M) ; architecture Gemma 4 ; contexte 8 192 jetons ; 768 dimensions, troncature 512/256/128 | FV (blogue + fiche) |
| Date de lancement | 6 octobre 2026 | FV (blogue Google) |
| Problème résolu | Trouver les bons passages dans ses documents (maillon de la recherche augmentée) | HY |
| Brique de l'assistant | Recherche dans ses documents (RAG) | HY |
| Cas concrets | Documents de la maison (code d'erreur du lave-vaisselle, garantie) ; recherche dans son propre code | HY |
| Avant / après | Fouiller le tiroir → trente secondes | HY |
| Maturité | Stable ; ≈ 277 000 téléchargements de google/embeddinggemma-2 (API HF, 15 déc. 2026) | FV |
| Disponibilité au Canada | Téléchargement libre | FV |
| Plateformes | Ollama (`embeddinggemma-2`), LM Studio, MLX, llama.cpp, sentence-transformers (selon le blogue) | DÉ + FV (page Ollama) |
| Intégrations | Open WebUI (moteur de plongement Ollama) | HY |
| Prix | Gratuit | FV |
| Licence | Apache 2.0 + politique d'usage interdit de Gemma | FV |
| Taille / mémoire | Ollama : 270m 304 à 378 Mo ; 440m 671 à 714 Mo ; 570m 918 à 990 Mo ; 740m / latest 1,3 Go. HF : unsloth UD-Q4_K_XL 0,176 Go, Q8_0 0,31 Go, BF16 0,558 Go, mmproj Q8_0 0,555 Go ; google safetensors 1,489 Go | FV (page Ollama, API HF du 15 déc.) |
| Adéquation 24 Go | Cerveau IQ4_XS 14,35 Go + bibliothécaire texte < 0,4 Go : ≈ 3 % de plus | CA |
| Performances | MTEB multilingue v2 61,36 (v1 : 61,15) ; MTEB Code 78,68 (v1 : 68,76) | DÉ |
| Langues / français | « 100+ languages », français non nommé ; qualité inégale selon les langues | FV + NT |
| Sécurité | Aucun réglage de sécurité ni modération intégrés (fiche) | FV |
| Confidentialité | Calcul local, fonctionne hors ligne (blogue) | DÉ |
| Télémétrie | Sans objet pour les poids | HY |
| Stockage | Index vectoriel local ; troncature jusqu'à 6× moins d'espace | DÉ |
| Limites techniques | Préfixes de tâche nécessaires pour le texte ; float16 déconseillé ; 128 dimensions dégradent le multimodal | FV |
| Limites opérationnelles | Réindexation complète obligatoire au changement de modèle | HY |
| Risques | Mauvais passages transmis au cerveau → réponse à côté | HY |
| Apprentissage | Moyen | HY |
| Équivalent grands assistants | Bibliothécaire invisible des projets Claude, ChatGPT, NotebookLM (sur leurs serveurs) | HY |
| Verdict | À TESTER (version texte 270m) | |

Note : modèle de plongement par défaut d'Open WebUI (all-MiniLM-L6-v2) selon insiderllm.com, guide utilisé pour repérage seulement (IN).

Sources : https://blog.google/innovation-and-ai/technology/developers-tools/embeddinggemma-2/ ; https://ai.google.dev/gemma/docs/embeddinggemma/model_card_2 ; https://ollama.com/library/embeddinggemma-2 ; https://huggingface.co/unsloth/embeddinggemma-2-GGUF ; https://insiderllm.com/guides/best-local-llms-rag/ (repérage)

## 4. Ollama 0.40.22 : cache des conversations MLX sur disque

| Critère | Contenu | Étiquette |
|---|---|---|
| Nom et éditeur | Ollama 0.40.22 | FV |
| Nouveauté exacte | Le moteur MLX range les conversations inactives sur disque et reprend au dernier point de sauvegarde (après déchargement, changement de modèle ou redémarrage) | FV (notes de version) |
| Date de lancement | Étiquette datée du 5 déc. 2026 sur GitHub ; version finale signalée le 11 déc. par Releasebot | FV + IN |
| Problème résolu | Relecture complète de l'historique au retour dans une longue conversation | HY |
| Brique de l'assistant | Moteur / mémoire de travail | HY |
| Cas concrets | Retour le soir à l'analyse de contrat du matin | HY |
| Avant / après | Relecture de l'historique → reprise d'un état sauvegardé | DÉ + HY |
| Maturité | Toute récente | FV |
| Disponibilité au Canada | Libre | HY |
| Plateformes | Mac (moteur MLX) ; ne concerne pas les GGUF d'après la lecture des notes | FV + IN |
| Intégrations | Variables OLLAMA_KV_CACHE_POLICY (balanced, lean, warm), OLLAMA_KV_CACHE_DISK_SIZE, OLLAMA_KV_CACHE_DISK_TTL, OLLAMA_KV_CACHE_DIR, OLLAMA_NOPRUNE | FV (FAQ) |
| Prix | Gratuit | FV |
| Licence | MIT (Ollama) | HY |
| Taille / mémoire | Jusqu'à 10 % du disque, 24 h d'expiration, 5 % du disque toujours libre ; désactivé si limite < 1 Gio | FV (FAQ) |
| Adéquation 24 Go | Utile ; mais Qwen3.8-27B MLX = 18 Go (vs GGUF IQ4_XS 14,35 Go conseillé à l'ép. 2) | FV + CA |
| Sécurité | NT | NT |
| Confidentialité | Exécutions locales invisibles pour Ollama (FAQ) ; conversations écrites dans un cache disque local ; désactivation du nuage : `OLLAMA_NO_CLOUD=1` ou `disable_ollama_cloud` | FV + DÉ |
| Télémétrie | Compte Ollama : métadonnées d'usage limitées ; local non visible | DÉ |
| Stockage | Cache disque local | FV |
| Limites techniques | MLX seulement | FV |
| Limites opérationnelles | Espace disque | CA |
| Risques | Conversations persistantes sur un Mac partagé | HY |
| Apprentissage | Faible (automatique) | FV |
| Équivalent grands assistants | Reprise instantanée des conversations chez ChatGPT / Claude | HY |
| Verdict | À SURVEILLER | |

Sources : https://github.com/ollama/ollama/releases/tag/v0.40.22 ; https://docs.ollama.com/faq ; https://releasebot.io/updates/ollama (repérage)

## Candidats écartés
- AnythingLLM 1.21 (Mintplex Labs) : choix de l'emplacement des données ; date absente du journal officiel (IN) ; télémétrie PostHog anonyme activée par défaut, désactivable (FV, README). https://docs.anythingllm.com/changelog/v1.21.0 ; https://github.com/mintplex-labs/anything-llm
- DeepSeek V4.1 Flash dans Ollama : ≥ 300 Go de mémoire, Mac Studio 512 Go recommandé (FV, notes Ollama 0.40.22).
- Qwen3-VL-Embedding, plongement multimodal de Mistral : non datés dans les sources lues (IN).
- Open WebUI 0.13 (utilisation d'ordinateur, navigateur, terminal) : reporté à l'épisode sur les agents.
