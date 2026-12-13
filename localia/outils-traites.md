# Éléments déjà traités dans Local'IA

Émission lancée le 13 décembre 2026. Une ligne par élément. Ne pas re-présenter sans nouveauté réelle ; revérifier les « À SURVEILLER ».

| Épisode | Élément (éditeur) | Brique | Nouveauté | Date | Verdict | À suivre |
|---|---|---|---|---|---|---|
| 1 | `fm` et SDK Python Foundation Models (Apple) | Modèle local intégré | Outil préinstallé dans mac OS 27, schémas JSON, kit Python | 2026-09-14 (mac OS 27) | À TESTER | Qualité en français ; langues ; nouveautés mac OS 27.x |
| 1 | Qwen4-35B-A3B (Qwen) | Modèle ouvert | MoE 35B/≈3B actifs + 20B plongements, contexte 1M, vision, Apache 2.0 | 2026-12-04 | PAS PRIORITAIRE (24 Go) / À SURVEILLER (Mac Studio) | Variantes plus petites (27B, Air ?) ; support officiel Ollama/LM Studio |
| 1 | SearXNG + Open WebUI (astuce de fondation) ; recherche web d'Ollama | Recherche web privée | Aucune (fondation) | — | À TESTER ; Ollama : PAS PRIORITAIRE | Nouveautés Open WebUI 0.13 (MCP, Tether) |
| 1 | Mac Studio M5 Max / M5 Ultra, Mac mini M5 Pro (Apple) ; LM Link (LM Studio) | Matériel et lien entre Mac | M5, jusqu'à 512 Go, grappe RDMA Thunderbolt 5 ; LM Link en aperçu | 2026-08-25 | À SURVEILLER | Prix CAD des configurations à 64/128/256/512 Go ; tests de vitesse indépendants |

## Pistes pour les prochains épisodes (non traitées)
- Le meilleur modèle pour 24 Go (Gemma 4 12B / 26B-A4B en QAT comme socle ; nouveautés à comparer).
- Interfaces : LM Studio (moteur « Splash » sur M3+ et mac OS 26.4+, v0.4.25 du 19 sept. 2026), Open WebUI 0.13, Jan, Msty.
- Mémoire à long terme et recherche dans ses documents (RAG local), embeddings (EmbeddingGemma 2 ?).
- Voix locale (reconnaissance et synthèse), lecture d'écran et d'images (Molmo 3 dans Ollama, déc. 2026).
- Agents et MCP locaux : outils qui agissent sur le Mac, garde-fous.
- Décodage spéculatif (MTP, DFlash) pour accélérer sur Apple Silicon.
- Mise en grappe RDMA de plusieurs Mac ; exo.
- Équivalents locaux par fonction phare : projets / artefacts (Claude), recherche approfondie (ChatGPT, Gemini), Copilot dans les documents Office.
