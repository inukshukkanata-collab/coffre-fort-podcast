# Local'IA, épisode 4 : fiche des sources (16 décembre 2026)

Fenêtre de veille : 16 juin 2026 au 16 décembre 2026. Étiquettes : FV fait vérifié (lu sur la source officielle), DÉ déclaration de l'éditeur, RI résultat indépendant, CA calcul, HY hypothèse, IN incertitude, NT non trouvé.

Thème : la voix de l'assistant (reconnaissance vocale = oreilles, synthèse vocale = bouche) et son branchement dans l'interface.

## 1. LFM3-Audio-2B (Liquid AI)

| Critère | Contenu | Étiquette |
|---|---|---|
| Nom et éditeur | LFM3-Audio-2B, Liquid AI | FV |
| Nouveauté exacte | Modèle audio de 2 B : entrée texte ou audio 16 kHz, sortie texte, parole 24 kHz ou les deux ; transcription (ASR), synthèse (TTS), traduction de la parole ; nouveau : compréhension des sons, raisonnement audio, appel d'outils, conversation vocale en flux | FV (blogue LFM3 + doc Liquid) |
| Date de lancement | 27 octobre 2026 (famille LFM3) ; Ollama 0.40.12 du 27 oct. | FV |
| Problème résolu | Une seule brique locale pour l'oreille et la bouche | HY |
| Brique de l'assistant | Voix (reconnaissance + synthèse) | HY |
| Cas concrets | Note vocale → transcription → courriel ; lecture d'un article à voix haute | HY |
| Avant / après | Retaper ses notes → quelques secondes en local | HY |
| Maturité | Nouvelle génération ; pas de section « limitations » dans la doc | FV + NT |
| Disponibilité au Canada | Téléchargement libre | HY |
| Plateformes | Ollama (`lfm3-audio`, support Apple d'abord selon notes 0.40.12), MLX-VLM 0.8.0, llama.cpp ≥ b11960 (`llama serve`, port 9931, `/v1/realtime`), Transformers, ONNX | FV |
| Intégrations | API compatible OpenAI via llama.cpp ; appel d'outils | FV |
| Prix | Gratuit | FV |
| Licence | LFM Open License v1.0 : usage commercial gratuit sous un seuil de revenus annuels de 10 M$ US, accord requis au-delà | FV (texte de licence sur Hugging Face) |
| Taille / mémoire | GGUF Q4_K_M 1,10 Go + mmproj Q4_K_M 0,17 Go ; Q8_0 1,85 Go ; BF16 3,47 Go ; Ollama : 1,7 à 2,1 Go | FV (API Hugging Face, page Ollama) |
| Adéquation 24 Go | Avec Qwen3.8-27B IQ4_XS (14,35 Go) + EmbeddingGemma 2 (≈0,3 Go) : ≈ 16 à 17 Go de fichiers ; marge mince mais réelle | CA |
| Sécurité | Information de sécurité non trouvée dans les sources publiques consultées | NT |
| Confidentialité | Tout en local ; internet seulement pour le téléchargement | HY |
| Télémétrie | Non mentionnée | NT |
| Stockage | Fichiers du modèle sur le disque | HY |
| Limites techniques | Voix TTS : seulement « female » ou « male », pas de voix nommée ; aucun chiffre publié en français | FV + NT |
| Limites opérationnelles | Consignes système en anglais (« Perform ASR in French », « Perform TTS in French using a female voice ») | FV |
| Risques | Erreurs de noms propres et de chiffres ; accent québécois non mesuré | HY |
| Apprentissage | Faible avec Ollama | HY |
| Équivalent grands assistants | Mode vocal de ChatGPT, Gemini Live : modèles plus gros, voix plus naturelles, interruption ; tout sur serveurs | HY |
| Chiffres éditeur | Premier jeton dès 50 ms ; WER ASR anglais 6,2 ; UTMOSv2 3,8 ; codec ≈ 87× temps réel sur un fil d'un M4 Max | DÉ |
| Verdict | À TESTER | |

Sources : https://www.liquid.ai/blog/lfm3 ; https://docs.liquid.ai/lfm/models/lfm3-audio-2b ; https://huggingface.co/LiquidAI/LFM3-Audio-2B-GGUF ; https://huggingface.co/LiquidAI/LFM3-Audio-2B/blob/main/LICENSE ; https://ollama.com/library/lfm3-audio ; https://github.com/ollama/ollama/releases/tag/v0.40.12 ; https://www.i-scoop.eu/liquid-ai-lfm3/ (repérage)

## 2. Cohere Transcribe 2 et Transcribe 2 Nano (Cohere)

| Critère | Contenu | Étiquette |
|---|---|---|
| Nom et éditeur | Cohere Transcribe 2 (`cohere-transcribe-2.0`) et Transcribe 2 Nano, Cohere (Canada) | FV |
| Nouveauté exacte | Reconnaissance vocale seule ; 2 B et 450 M paramètres ; 14 langues dont le français ; 30 % d'erreurs en moins en anglais que la première version (DÉ) | FV + DÉ |
| Date de lancement | 7 décembre 2026 (journal des modifications) ; dépôt créé le 4 déc. | FV |
| Problème résolu | Transcrire de longs enregistrements sensibles sans service en ligne | HY |
| Brique de l'assistant | Voix (oreille, travail par lots) | HY |
| Cas concrets | Réunion d'une heure → décisions, montants, responsables avec citation ; archives de notes vocales → bibliothécaire (ép. 3) | HY |
| Avant / après | Réécouter une heure → vérifier un compte rendu | HY |
| Maturité | Deuxième version ; rapport technique du 7 déc. | FV |
| Disponibilité au Canada | Téléchargement libre, sans formulaire | FV |
| Plateformes | Transformers ≥ 5.27 (Python 3.11+), vLLM ; sur puce Apple : mlx-audio (MLX), FluidAudio (Core ML), cohere-metal, version MLX 4 bits | FV (fiche) |
| Intégrations | vLLM : flux par WebSocket avec segmentation ; API hébergée de Cohere (non locale) | FV |
| Prix | Gratuit en local | FV |
| Licence | Apache 2.0 | FV |
| Taille / mémoire | Transcribe 2 : 4,29 Go (safetensors) ; Nano : 0,91 Go | FV (API Hugging Face) |
| Adéquation 24 Go | Grand modèle + Qwen3.8-27B ≈ 18,6 Go de fichiers : serré ; travailler en séquence (transcrire, décharger, résumer) ou prendre Nano | CA + HY |
| Sécurité | Information de sécurité non trouvée dans les sources publiques consultées | NT |
| Confidentialité | Local si poids téléchargés ; l'API Cohere et l'espace de démonstration Hugging Face envoient l'audio hors du Mac (ne respectent pas la règle d'or) | FV + HY |
| Télémétrie | Non mentionnée | NT |
| Stockage | Fichiers du modèle et transcriptions sur le disque | HY |
| Limites techniques | Pas de flux natif ; pas de vocabulaire personnalisé ni de consigne libre ; pas de séparation des locuteurs ; découpage auto au-delà de 35 s ; préciser la langue sous 4 s ; horodatage évalué en anglais, français, néerlandais | FV |
| Limites opérationnelles | Installation Python ou outils MLX ; pas d'application clé en main officielle | HY |
| Risques | Attribution des propos impossible sans séparation des voix | HY |
| Apprentissage | Moyen | HY |
| Équivalent grands assistants | Transcription et résumé de réunions dans ChatGPT, Gemini, Copilot (Teams) : sur serveurs | HY |
| Chiffres éditeur | FLEURS français : 2,73 % de WER (Transcribe 2), 4,31 % (Nano), 4,29 % (version 03-2026) ; un concurrent (MAI-Transcribe-2.5) à 2,15 % | DÉ |
| Verdict | À TESTER (Nano d'abord sur 24 Go) | |

Sources : https://docs.cohere.com/changelog/transcribe-2 ; https://huggingface.co/CohereLabs/cohere-transcribe-2.0 ; https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano ; https://the-decoder.com/coheres-transcribe-2-tops-open-weight-speech-recognition-benchmarks/ (repérage)

## 3. ZONOS3-Mini (Zyphra)

| Critère | Contenu | Étiquette |
|---|---|---|
| Nom et éditeur | ZONOS3-Mini, Zyphra | FV |
| Nouveauté exacte | Synthèse vocale avec clonage de voix à partir d'un court échantillon ; ≈ 0,9 B paramètres, ≈ 100 M actifs par jeton | FV (fiche) |
| Date de lancement | 9 novembre 2026 | FV (page Zyphra ; dépôt HF créé le 9 nov.) |
| Problème résolu | Voix de synthèse rapide et naturelle en local | HY |
| Brique de l'assistant | Voix (bouche) | HY |
| Cas concrets | Écouter un résumé de rapport en voiture ; cloner SA propre voix | HY |
| Avant / après | Voix système robotique → voix naturelle (à vérifier en français) | HY |
| Maturité | Récent ; installation par scripts | FV |
| Disponibilité au Canada | Téléchargement libre | HY |
| Plateformes | Serveur MLX pour Apple Silicon (`uv sync --locked --package zonos3-mlx`, fichiers `gguf/*`, écoute sur 127.0.0.1:1919) ; C++/GGML (Metal) ; WebGPU dans le navigateur ; SGLang/vLLM (NVIDIA) | FV (dépôt GitHub, fiche) |
| Intégrations | Format d'API du serveur MLX non vérifié (compatibilité OpenAI non confirmée) | NT |
| Prix | Gratuit | FV |
| Licence | Apache 2.0 (poids) ; code du dépôt MIT | FV |
| Taille / mémoire | Dépôt complet ≈ 30,9 Go (plusieurs variantes) ; dossier gguf : backbone 0,66 Go, zac 2,2 Go, zac-encoder 4,03 Go, ssl-teacher 1,55 Go… ; aucune exigence mémoire publiée pour Mac (≈ 9 Go cités pour le serveur CUDA) | FV (API HF) + NT |
| Adéquation 24 Go | Inconnue ; probablement quelques Go | IN |
| Sécurité | Aucune protection contre le clonage abusif mentionnée (ni filigrane ni consentement) | NT |
| Confidentialité | Serveur MLX local ; version navigateur dite « on-device », envoi de données non précisé | FV + IN |
| Télémétrie | Non mentionnée | NT |
| Stockage | Fichiers du modèle sur le disque | HY |
| Limites techniques | Langues non listées sur la page Zyphra (43 selon la fiche HF) ; aucune mesure en français | FV + NT |
| Limites opérationnelles | Installation technique (terminal, Python, scripts) | FV |
| Risques | Usurpation de voix ; accent étranger en français | HY |
| Apprentissage | Élevé | HY |
| Équivalent grands assistants | Voix naturelles de ChatGPT / Gemini, sans clonage de sa propre voix, sur serveurs | HY |
| Chiffres éditeur | Premier son < 150 ms sur MacBook Air M3 ; 1er des modèles ouverts sur le « Zyphra TTS Capability Index v1 » (classement maison) | DÉ |
| Verdict | À SURVEILLER | |

Sources : https://zyphra.com/our-work/zonos3-mini ; https://github.com/Zyphra/ZONOS3-Mini ; https://huggingface.co/Zyphra/ZONOS3-Mini ; https://beevr.ai/blog/open-source-ai-models-november-2026 (repérage)

## 4. Assemblage : voix d'Ollama branchée dans Open WebUI

| Critère | Contenu | Étiquette |
|---|---|---|
| Nom et éditeur | Points d'accès audio d'Ollama + réglages Audio d'Open WebUI | FV |
| Nouveauté exacte | Ollama : `/v1/audio/speech` (ajouté en 0.40.8) ; « Ollama can now generate speech on macOS » (0.40.11) ; `/v1/audio/transcriptions` (modèles à entrée audio, ex. `gemma4:e2b`, découpage aux pauses, flux SSE) ; `/v1/audio/translations` (0.40.12). Open WebUI : moteur STT « OpenAI » avec adresse locale personnalisée | FV (docs Ollama, notes de version, docs Open WebUI) |
| Date de lancement | 0.40.11 : 24 octobre 2026 ; 0.40.12 : 27 octobre 2026 ; version d'ajout de la transcription non trouvée | FV + IN |
| Problème résolu | Parler à son assistant dans l'interface, sans service en ligne | HY |
| Brique de l'assistant | Voix + interface | HY |
| Cas concrets | Dictée dans Open WebUI : « Quelles sont les trois choses à faire demain d'après le projet Rénovation ? » | HY |
| Avant / après | Taper → dicter | HY |
| Maturité | Récent ; TTS d'Ollama anglais seulement | FV |
| Disponibilité au Canada | Libre | HY |
| Plateformes | Ollama mac OS ; Open WebUI (Desktop, Docker, Python) | FV |
| Intégrations | Open WebUI : Whisper local par défaut (modèle `base`, faster-whisper) ; serveur compatible OpenAI (`AUDIO_STT_ENGINE=openai`, `AUDIO_STT_OPENAI_API_BASE_URL`) ; TTS « OpenAI-style endpoint » ; Kokoro.js dans le navigateur | FV |
| Prix | Gratuit | FV |
| Licence | Ollama MIT ; Open WebUI : licence du projet (non relue ce jour) | IN |
| Taille / mémoire | `gemma4:e2b` 4,6 à 7,5 Go selon la variante ; Phonon : point de contrôle anglais de 31 M | FV (pages Ollama) |
| Adéquation 24 Go | Gemma 4 E2B + Qwen3.8-27B ≈ 19 à 22 Go : trop lourd ensemble ; LFM3-Audio plus raisonnable (compatibilité avec la porte de transcription non vérifiée) | CA + IN |
| Sécurité | Information de sécurité non trouvée dans les sources publiques consultées | NT |
| Confidentialité | Moteur « OpenAI » avec adresse par défaut = envoi à OpenAI ; moteurs hébergés (Azure, Mistral, Deepgram, ElevenLabs) = données hors du Mac ; Web API : l'enregistrement n'atteint pas le serveur, mais traitement du navigateur non précisé | FV + IN |
| Télémétrie | Non mentionnée | NT |
| Stockage | Enregistrements transcrits gardés dans `DATA_DIR/cache/audio/transcriptions` | FV |
| Limites techniques | Pas de voix française dans Ollama (Phonon anglais) ; appel « Standard » impossible avec Web API | FV |
| Limites opérationnelles | Docker : 127.0.0.1 désigne le conteneur | FV |
| Risques | Oublier de changer l'adresse du moteur OpenAI | HY |
| Apprentissage | Moyen | HY |
| Équivalent grands assistants | Mode vocal en un bouton (ChatGPT, Gemini Live, Copilot Voice, Claude) | HY |
| Ce qui manque | Voix de réponse française branchée simplement ; interruption naturelle | HY |
| Verdict | À TESTER (dictée) ; conversation vocale complète en français : À SURVEILLER | |

Sources : https://docs.ollama.com/capabilities/audio ; https://docs.ollama.com/capabilities/speech ; https://github.com/ollama/ollama/blob/main/docs/api/openai-compatibility.mdx ; https://github.com/ollama/ollama/releases/tag/v0.40.11 ; https://ollama.com/library/gemma4 ; https://docs.openwebui.com/features/voice/ ; https://docs.openwebui.com/features/voice/speech-to-text

## Candidats écartés

- Voxtral TTS (Mistral) : 26 mars 2026, hors fenêtre (astuce de fondation possible plus tard).
- Chatterbox Multilingual V3 (Resemble AI) : billet du 10 juin 2026, hors fenêtre ; filigrane PerTh activé par défaut (FV).
- whisper.cpp 1.9.5 : 6 octobre 2026 selon un agrégateur seulement (IN), notes officielles non lues.
- Phonon (Ollama) : synthèse vocale anglaise seulement.
- AURA (Kyutai, 18 nov.) : avatar vidéo piloté par la voix, licence non commerciale, hors sujet.
- Qwen3-TTS, Kokoro-82M, Parakeet TDT v3 : dates hors fenêtre ou non trouvées.
