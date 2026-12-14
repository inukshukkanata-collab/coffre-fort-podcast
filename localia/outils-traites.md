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

## Pistes pour les prochains épisodes (non traitées)
- Comparer Qwen3.8-27B (ép. 2) avec Gemma 4 12B / 26B-A4B en QAT (socle, mai 2026) pour le français.
- Interfaces : Open WebUI 0.13, Jan, Msty, LM Studio (Splash traité ép. 2).
- Mémoire à long terme et recherche dans ses documents (RAG local), embeddings (EmbeddingGemma 2 ?).
- Voix locale (reconnaissance et synthèse), lecture d'écran et de documents en français (Molmo 3 traité ép. 2).
- Agents et MCP locaux : outils qui agissent sur le Mac, garde-fous.
- Décodage spéculatif : mesures réelles MTP sur M4 Pro (traité ép. 2) ; DFlash 2.
- Mise en grappe RDMA de plusieurs Mac ; exo.
- Équivalents locaux par fonction phare : projets / artefacts (Claude), recherche approfondie (ChatGPT, Gemini), Copilot dans les documents Office.
