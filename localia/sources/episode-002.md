# Local'IA, épisode 2 : fiche des sources (14 décembre 2026)

Fenêtre de veille : 14 juin 2026 au 14 décembre 2026. Étiquettes : FV fait vérifié (lu sur la source officielle), DÉ déclaration de l'éditeur, RI résultat indépendant, CA calcul, HY hypothèse, IN incertitude, NT non trouvé.

## 1. Qwen3.8-27B (Alibaba, équipe Qwen)

| Critère | Contenu | Étiquette |
|---|---|---|
| Nom et éditeur | Qwen3.8-27B, Qwen (Alibaba) | FV |
| Nouveauté exacte | Modèle dense de 27 G paramètres (fiche : 64 couches) ; contexte natif 262 144 jetons, extensible à 1 M (YaRN) ; entrée texte, image, vidéo ; mode réflexion par défaut, désactivable ; `reasoning_effort` xhigh (défaut) / medium / low ; entraîné avec MTP | FV (fiche du modèle) |
| Date de lancement | Collection Hugging Face « Updated Aug 13 » ; sortie publique le 14 août 2026 selon DataNorth (presse) ; citation de la fiche : août 2026 | FV (mois) + IN (jour exact) |
| Problème résolu | Cerveau polyvalent qui tient dans 24 Go | HY |
| Brique de l'assistant | Modèle de langue principal (le « cerveau »), vision incluse | HY |
| Cas concrets | Analyse d'un contrat (obligations, délais, résiliation, citation des articles) ; script Python de renommage de PDF | HY |
| Avant / après | Lecture de 12 pages → 1 page de synthèse à vérifier | HY |
| Maturité | Version stable, très téléchargée (≈ 3,98 M téléchargements sur la fiche, API HF du 14 déc. 2026) | FV |
| Disponibilité au Canada | Téléchargement libre | FV |
| Plateformes | llama.cpp, Ollama, LM Studio (quantifications listées sur la fiche) ; Ollama : `qwen3.8:27b` (18 GB) et `qwen3.8:27b-mlx` (18 GB) | FV |
| Intégrations | Appel d'outils, vision, réflexion (page Ollama) | FV |
| Prix | Gratuit (poids ouverts) | FV |
| Licence | Apache 2.0 | FV |
| Taille des fichiers | Unsloth GGUF : UD-Q4_K_M 16,56 Go ; UD-IQ4_XS 14,35 Go ; UD-Q3_K_XL 13,15 Go ; UD-IQ3_XXS 10,93 Go ; mmproj (vision) 0,93 Go ; MLX 4 bits (mlx-community) 16,07 Go (API Hugging Face, 14 déc. 2026) | FV |
| Adéquation 24 Go | Q4_K_M + vision + contexte : au bord ; IQ4_XS ou Q3_K_XL : 2 à 3 Go de marge en plus | CA + HY |
| Performances | Fiche : SWE-bench Pro 61,7 vs 53,4 (Opus 4.6 Max) ; OSWorld-Verified 84,3 vs 72,7 ; Opus devant sur Terminal Bench 2.1 (78,2 vs 73,0) et GPQA Diamond (91,3 vs 89,2) | DÉ |
| Langues / français | Liste des langues absente de la fiche | NT |
| Sécurité | Information de sécurité non trouvée dans les sources publiques consultées | NT |
| Confidentialité | Exécution locale : le modèle n'envoie rien ; vérifier les applications autour | HY |
| Télémétrie | Sans objet pour les poids ; dépend de l'application | HY |
| Stockage | 13 à 18 Go sur disque selon la version | FV + CA |
| Limites techniques | Réflexion « xhigh » par défaut : longue attente avant la réponse sur portable | HY |
| Limites opérationnelles | Peu de marge mémoire pour les autres applications | CA |
| Risques | Bibliothèques Python inventées ; erreurs de citation | HY |
| Apprentissage | Faible (Ollama, LM Studio) | HY |
| Équivalent grands assistants | Rédaction, synthèse, code du quotidien (ChatGPT, Claude) ; manque la vitesse et la finesse maximale | HY |
| Verdict | À TESTER (version IQ4_XS ≈ 14 Go, effort de réflexion moyen) | |

Sources : https://huggingface.co/Qwen/Qwen3.8-27B ; https://huggingface.co/unsloth/Qwen3.8-27B-GGUF ; https://huggingface.co/mlx-community/Qwen3.8-27B-4bit ; https://ollama.com/library/qwen3.8 ; https://datanorth.ai/news/alibaba-releases-qwen3-8-27b (repérage)

## 2. Décodage spéculatif avec assistants DFlash, DSpark et MTP (LM Studio 0.4.22)

| Critère | Contenu | Étiquette |
|---|---|---|
| Nom et éditeur | LM Studio (Element Labs), version 0.4.22 | FV |
| Nouveauté exacte | « Support for DFlash, DSpark, and MTP assistant drafters » ; requiert le moteur llama.cpp 2.29.1 ou plus ; 0.4.24 (9 sept.) : meilleure compatibilité DSpark et DFlash | FV (notes de version) |
| Date de lancement | 28 août 2026 | FV |
| Fondation | Décodage spéculatif dans LM Studio depuis 0.3.10 (18 février 2025), présenté comme fondation | FV |
| Problème résolu | Vitesse de génération d'un modèle dense sur portable | HY |
| Brique de l'assistant | Moteur / performance | HY |
| Cas concrets | Réécriture de script (code, prévisible) ; lettre de réclamation (texte moins prévisible) | HY |
| Avant / après | Une configuration unique → deux profils (avec assistant pour le code, sans pour la rédaction) | HY |
| Maturité | Récente ; la documentation générale ne mentionne pas encore MTP | FV + IN |
| Disponibilité au Canada | Oui (application gratuite) | HY |
| Plateformes | Moteur llama.cpp, format GGUF ; MLX non mentionné | FV |
| Intégrations | Section « Speculative Decoding » du panneau latéral, mode Power User ; le modèle assistant doit partager le vocabulaire du modèle principal | FV (documentation) |
| Prix | Gratuit | FV (site) |
| Licence | Application propriétaire gratuite | HY |
| Taille / mémoire | Fichier `MTP/mtp-Qwen3.8-27B-Q4_0.gguf` : 1,37 Go (API Hugging Face) ; avec Q4_K_M ≈ 18,9 Go hors contexte | FV + CA |
| Adéquation 24 Go | Raisonnable avec IQ4_XS (≈ 15,7 Go) ; serré avec Q4_K_M | CA |
| Sécurité | NT | NT |
| Confidentialité | Tout est local dans LM Studio | HY |
| Télémétrie | Non vérifiée pour cet épisode | NT |
| Stockage | +1,37 Go | FV |
| Limites techniques | « La vitesse peut ne pas augmenter, voire diminuer » si l'assistant est trop lent ou peu juste ; gain moindre sur texte créatif | DÉ (documentation) |
| Limites opérationnelles | Apparition des assistants MTP dans la liste non vérifiée | IN |
| Risques | Aucun sur la qualité (texte identique à celui du modèle principal, principe du décodage spéculatif) ; risque mémoire | HY |
| Apprentissage | Moyen (mode avancé) | HY |
| Équivalent grands assistants | Technique d'accélération des services en ligne | HY |
| Intérêt | Mesurable immédiatement (jetons par seconde affichés) | FV |
| Verdict | À TESTER avec chronomètre ; À SURVEILLER si MTP absent de la liste | |

Sources : https://lmstudio.ai/changelog/lmstudio-v0.4.22 ; https://lmstudio.ai/changelog/lmstudio ; https://lmstudio.ai/docs/app/advanced/speculative-decoding ; https://lmstudio.ai/changelog/lmstudio-v0.3.10 ; https://huggingface.co/unsloth/Qwen3.8-27B-GGUF

## 3. Splash (Inco AI), moteur pour Apple Silicon, intégré à LM Studio

| Critère | Contenu | Étiquette |
|---|---|---|
| Nom et éditeur | Splash, Inco AI ; intégré à LM Studio | FV |
| Nouveauté exacte | Moteur réglé par modèle (noyaux Metal, plan mémoire, assistant DFlash 2 livré) | FV (billet LM Studio, README) |
| Dates | Billet LM Studio 18 sept. 2026 ; LM Studio 0.4.25 le 19 sept. ; 0.4.27 (29 oct.) contrôles mémoire et pré-remplissage Neural Engine ; 0.4.29 (25 nov.) GGUF et MLX ; 0.4.30 (5 déc.) budgets de réflexion | FV |
| Problème résolu | Vitesse | DÉ |
| Brique de l'assistant | Moteur | HY |
| Cas concrets | Comparaison avant achat d'un Mac Studio ; essai de l'application indépendante | HY |
| Performances | M5 Pro 48 Go, Qwen3.8-27B : 74 jetons/s (≈ 2× le moteur suivant) ; vs llama.cpp mêmes poids : 74 vs 16 (M5 Pro) | DÉ |
| Exigences LM Studio | « M3 ou plus récent, macOS 26.4 ou plus, au moins 36 Go de mémoire unifiée » ; 48 Go recommandés ; Bionic 1.1.5+ | FV (billet) |
| Application indépendante | Apache 2.0, GitHub ; documentation « Smaller GGUFs on 24 GB Macs » : Qwen3.8-27B UD-IQ3_XXS 43,5 jetons/s (code) sur un Mac M6 24 Go, contexte annoncé 53 241 jetons ; réserve système ≈ 3 Gio ; suspension possible sous forte pression mémoire | FV (README, docs/performance.md) + DÉ (chiffres) |
| Disponibilité au Canada | Téléchargement libre | HY |
| Plateformes | Mac M3+ (M1, M2 non pris en charge), macOS 26.4+ | FV |
| Intégrations | Serveur local 127.0.0.1:8000 compatible OpenAI / Anthropic ; lancement d'agents de programmation | FV (README) |
| Prix | Gratuit | FV |
| Licence | Apache 2.0 (poids : licences propres) | FV |
| Adéquation 24 Go | Non dans LM Studio (minimum 36 Go) ; possible en indépendant avec fichiers très compressés, mesuré sur une autre puce | FV + CA |
| Sécurité | Information de sécurité non trouvée dans les sources publiques consultées | NT |
| Confidentialité | Serveur local ; les outils branchés par-dessus peuvent communiquer avec internet | HY |
| Télémétrie | Non mentionnée dans le README | NT |
| Stockage | Cache SSD jusqu'à 32 Gio par défaut | FV |
| Limites techniques | Liste courte de modèles pris en charge | FV |
| Limites opérationnelles | Peu de mémoire laissée aux autres applications | FV (docs) |
| Risques | Écritures SSD (cache) ; suspension sous pression mémoire | FV |
| Apprentissage | Moyen | HY |
| Équivalent grands assistants | Vitesse des services en ligne | HY |
| Verdict | À SURVEILLER sur 24 Go ; À TESTER en priorité sur un Mac ≥ 36 Go (critère d'achat) | |

Sources : https://lmstudio.ai/blog/splash-engine ; https://lmstudio.ai/changelog/lmstudio/lmstudio-v0.4.25 ; https://lmstudio.ai/changelog/lmstudio-v0.4.30 ; https://raw.githubusercontent.com/incoai/splash/main/README.md ; https://raw.githubusercontent.com/incoai/splash/main/docs/performance.md

## 4. Molmo 3 (Ai2, Allen Institute for AI)

| Critère | Contenu | Étiquette |
|---|---|---|
| Nom et éditeur | Molmo 3 (4B et 8B), Ai2 | FV |
| Nouveauté exacte | Vision avec compréhension 3D (profondeur, distances, orientation), pointage, segmentation, boîtes 3D, multi-images et vidéo | FV (blogue, fiche) |
| Date de lancement | 3 décembre 2026 (blogue Ai2) | FV |
| Problème résolu | Comprendre et mesurer des photos localement | HY |
| Brique de l'assistant | Vision | HY |
| Cas concrets | Compter les vis d'un meuble à monter ; estimer une distance dans un salon | HY |
| Avant / après | Ruban à chaque idée → dégrossissage sur photo | HY |
| Performances | Depth-Eval 83,0 vs 62,0 (Gemini 4 Argon) ; Distance-Eval 76,0 % vs 58,3 % (Gemini 4 Argon) et 55,2 % (GPT-6 Astra) ; segmentation 68,7 vs 69,5 (Gemini devant) | DÉ |
| Maturité | Toute nouvelle | FV |
| Disponibilité au Canada | Téléchargement libre | HY |
| Plateformes | Ollama `molmo3:4b` 4,5 GB, `molmo3:8b` 7,4 GB, contexte 16K, « Mac uniquement pour l'instant » ; Transformers, vLLM ; MLX non mentionné | FV |
| Langues | Anglais uniquement (fiche) | FV |
| Prix | Gratuit | FV |
| Licence | Apache 2.0 ; données d'entraînement en partie réservées à la recherche non commerciale (à vérifier selon l'usage) | FV |
| Adéquation 24 Go | Large marge (4,5 ou 7,4 Go) | FV + CA |
| Sécurité | NT | NT |
| Confidentialité | Local, photos non envoyées | HY |
| Télémétrie | Selon l'application (Ollama) | HY |
| Stockage | 4,5 à 7,4 Go | FV |
| Limites techniques | Anglais seulement ; estimation, pas mesure | FV + HY |
| Limites opérationnelles | Pas adapté aux documents en français | HY |
| Risques | Erreurs sur pièces qui se chevauchent | HY |
| Apprentissage | Faible | HY |
| Équivalent grands assistants | Compréhension d'images de ChatGPT, Gemini, Claude (en français) | HY |
| Verdict | À TESTER (4B) pour photos et espace ; pas pour les documents en français | |

Sources : https://allenai.org/blog/molmo3 ; https://huggingface.co/allenai/Molmo3-8B ; https://ollama.com/library/molmo3

## Candidats écartés ou suivis
- Qwen3.8-Max : 2 400 G paramètres (annonce Qwen, page en chinois lue partiellement) ; licence propre selon DataNorth (presse, IN) ; hors de portée de tout Mac → écarté.
- Suivi épisode 1, LM Link : LM Studio 0.4.30 (5 déc. 2026) échange de clés post-quantique, macOS 13+ requis ; 0.4.31 (9 déc.) correction de l'appel d'outils de Qwen4 en MLX. Verdicts inchangés.
- Splash avec Qwen4-35B-A3B sur 24 Go : non mesuré par l'éditeur (experts et table PLE lus depuis le SSD) → non présenté.
