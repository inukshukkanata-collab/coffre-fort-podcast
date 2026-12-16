# Éléments déjà traités dans Local'IA

Émission lancée le 13 décembre 2026. Une ligne par élément. Ne pas re-présenter sans nouveauté réelle ; revérifier les « À SURVEILLER ».

| Épisode | Élément (éditeur) | Brique | Nouveauté | Date | Verdict | À suivre |
|---|---|---|---|---|---|---|
| 1 | `fm` et SDK Python Foundation Models (Apple) | Modèle local intégré | Outil préinstallé dans mac OS 27, schémas JSON, kit Python | 2026-09-14 (mac OS 27) | À TESTER | Qualité en français ; langues ; nouveautés mac OS 27.x |
| 1 | Qwen4-35B-A3B (Qwen) | Modèle ouvert | MoE 35B/≈3B actifs + 20B plongements, contexte 1M, vision, Apache 2.0 | 2026-12-04 | PAS PRIORITAIRE (24 Go) / À SURVEILLER (Mac Studio) | Variantes plus petites (27B, Air ?) ; support officiel Ollama/LM Studio |
| 1 | SearXNG + Open WebUI (astuce de fondation) ; recherche web d'Ollama | Recherche web privée | Aucune (fondation) | — | À TESTER ; Ollama : PAS PRIORITAIRE | Nouveautés Open WebUI 0.13 (MCP, Tether) |
| 1 | Mac Studio M5 Max / M5 Ultra, Mac mini M5 Pro (Apple) ; LM Link (LM Studio) | Matériel et lien entre Mac | M5, jusqu'à 512 Go, grappe RDMA Thunderbolt 5 ; LM Link en aperçu | 2026-08-25 | À SURVEILLER | Prix CAD des configurations à 64/128/256/512 Go ; tests de vitesse indépendants |
| 2 | Qwen3.8-27B (Qwen) | Modèle ouvert (cerveau) | Dense 27B, vision, MTP, contexte 262K, Apache 2.0 ; GGUF IQ4_XS 14,35 Go | 2026-08 (mi-août) | À TESTER | Qualité en français ; successeur dense de Qwen 4 |
| 2 | Décodage spéculatif DFlash / DSpark / MTP (LM Studio 0.4.22) | Moteur / vitesse | Assistants de rédaction, llama.cpp ≥ 2.29.1 ; fichier MTP Qwen3.8-27B 1,37 Go | 2026-08-28 | À TESTER | Présence de MTP dans la liste ; prise en charge MLX |
| 2 | Splash (Inco AI) dans LM Studio 0.4.25+ | Moteur | Moteur réglé par modèle, ≈ 2× plus rapide (DÉ) ; LM Studio exige ≥ 36 Go ; version indépendante testée sur 24 Go | 2026-09-18 | À SURVEILLER (24 Go) / À TESTER (≥ 36 Go) | Baisse du seuil mémoire ; nouveaux modèles pris en charge |
| 2 | Molmo 3 (Ai2) | Vision | Vision 3D, pointage, 4B (4,5 Go) et 8B (7,4 Go) dans Ollama ; anglais seulement | 2026-12-03 | À TESTER | Version multilingue ; MLX |
| 3 | Open WebUI Desktop 0.1 (Open WebUI) | Interface | Application Mac recentrée sur Open WebUI local, llama.cpp optionnel, AGPL-3.0, « aucune télémétrie » (DÉ) | 2026-11-03/04 | À TESTER | Emplacement des données ; maturité |
| 3 | Open WebUI 0.14.0 | Mémoire / documents | Mémoire par projet (« Folder only »), citations au paragraphe et page PDF, reclassement, réindexation ; correctifs de sécurité | 2026-12-07 | À TESTER | Qualité de la mémoire avec Qwen3.8 ; licence à relire |
| 3 | EmbeddingGemma 2 (Google) | Recherche dans ses documents (RAG) | Plongement multimodal 740M (texte 270M), Ollama `embeddinggemma-2:270m` 304–378 Mo, Apache 2.0 | 2026-10-06 | À TESTER | Qualité en français (non nommé) |
| 3 | Ollama 0.40.22 : cache MLX sur disque | Moteur / mémoire de travail | Conversations MLX inactives rangées sur disque (24 h, 10 % du disque) ; OLLAMA_NO_CLOUD | 2026-12-05 (étiquette) / 12-11 (IN) | À SURVEILLER | Mesures sur M4 Pro ; extension aux GGUF |
| 4 | LFM3-Audio-2B (Liquid AI) | Voix (oreille + bouche) | ASR, TTS, traduction, 18 langues dont français ; GGUF Q4_K_M 1,1 Go + 0,17 Go ; licence LFM 1.0 (seuil 10 M$ US) | 2026-10-27 | À TESTER | Mesures en français ; voix nommées ; porte de transcription Ollama |
| 4 | Cohere Transcribe 2 / Nano (Cohere) | Voix (transcription) | 2B (4,29 Go) / 450M (0,91 Go), 14 langues, FLEURS FR 2,73 % (DÉ), Apache 2.0, MLX/Core ML | 2026-12-07 | À TESTER | Séparation des locuteurs ; application Mac clé en main |
| 4 | ZONOS3-Mini (Zyphra) | Voix (synthèse, clonage) | TTS 0,9B/100M actifs, 43 langues, serveur MLX local, < 150 ms sur M3 (DÉ), Apache 2.0 ; aucune protection anti-clonage | 2026-11-09 | À SURVEILLER | Mémoire sur Mac ; qualité en français ; API compatible OpenAI |
| 4 | Voix d'Ollama + réglages Audio d'Open WebUI | Voix + interface | /v1/audio/transcriptions (gemma4:e2b), /v1/audio/speech (0.40.8 ; mac OS 0.40.11), /v1/audio/translations (0.40.12) ; moteur STT local dans Open WebUI | 2026-10-24 (0.40.11) | À TESTER (dictée) / À SURVEILLER (vocal complet FR) | Voix française dans Ollama ; LFM3-Audio via la porte de transcription |

## Pistes pour les prochains épisodes (non traitées)
- Comparer Qwen3.8-27B (ép. 2) avec Gemma 4 12B / 26B-A4B en QAT (socle, mai 2026) pour le français.
- Interfaces : Jan, Msty ; AnythingLLM 1.21 (date à trouver, télémétrie par défaut) ; Open WebUI 0.13 (ordinateur, navigateur) pour l'épisode agents.
- RAG : reclassement local (reranker) ; Qwen3-VL-Embedding ; recherche de photos avec EmbeddingGemma 2 multimodal.
- Voix : serveur de synthèse française compatible OpenAI pour Open WebUI ; Voxtral TTS (mars 2026) comme astuce de fondation ; mode vocal temps réel (llama.cpp /v1/realtime avec LFM3-Audio) ; lecture d'écran (Molmo 3 traité ép. 2).
- Agents et MCP locaux : outils qui agissent sur le Mac, garde-fous.
- Décodage spéculatif : mesures réelles MTP sur M4 Pro (traité ép. 2) ; DFlash 2.
- Mise en grappe RDMA de plusieurs Mac ; exo.
- Équivalents locaux par fonction phare : projets / artefacts (Claude), recherche approfondie (ChatGPT, Gemini), Copilot dans les documents Office.
