# Local'IA, épisode 1 : fiche des sources (13 décembre 2026)

Fenêtre de veille : 13 juin 2026 au 13 décembre 2026. Étiquettes : FV fait vérifié (lu sur la source officielle), DÉ déclaration de l'éditeur, RI résultat indépendant, CA calcul, HY hypothèse, IN incertitude, NT non trouvé.

## 1. Outil `fm` et kit Python Foundation Models (Apple), mac OS 27

| Critère | Contenu | Étiquette |
|---|---|---|
| Nom et éditeur | `fm` (ligne de commande) et Foundation Models SDK pour Python, Apple | FV |
| Nouveauté exacte | `fm` préinstallé « à partir de macOS 27 » ; `fm respond`, `fm chat`, `fm schema object` (sortie JSON structurée) ; SDK Python : texte, image, flux, génération guidée, appel d'outils | FV (WWDC26, séance 334) |
| Date de lancement | Présenté à la WWDC (juin 2026) ; mac OS 27 disponible le 14 sept. 2026 | FV (Apple Newsroom, 14 sept. 2026) |
| Problème résolu | Modèle de langue local, gratuit, scriptable, sans installation | HY |
| Cible | Tout utilisateur de Mac à puce Apple sous mac OS 27 | FV |
| Cas concrets | Notes de réunion → décisions et actions ; extraction de factures avec schéma | HY |
| Avant / après | Texte collé dans un assistant en ligne → traitement local en quelques secondes | HY |
| Maturité | Version 1, livrée avec le système | FV |
| Disponibilité au Canada | mac OS 27 disponible ; langues du modèle local non trouvées dans les sources lues | IN |
| Plateformes | Mac à puce Apple (SDK : Python ≥ 3.10, Xcode installé) | FV |
| Intégrations | Terminal, scripts, Python, Jupyter | FV |
| Prix | Inclus dans mac OS | FV |
| Essai | Sans objet | — |
| Limites / quotas | Modèle local « toujours disponible » ; option `--model pcc` (Private Cloud Compute) soumise à des limites d'usage | FV |
| Sécurité | Information de sécurité non trouvée dans les sources publiques consultées | NT |
| Confidentialité | Par défaut le modèle sur l'appareil ; `--model pcc` envoie la demande au nuage privé d'Apple → contraire à la règle de l'auditeur | FV + HY |
| Entraînement sur les données | NT | NT |
| Stockage | NT | NT |
| Conformité | NT | NT |
| Limites techniques | Petit modèle, tâches ciblées ; qualité en français non mesurée | HY / IN |
| Limites opérationnelles | Exige mac OS 27 | FV |
| Risques | Erreurs d'attribution, confusion de montants | HY |
| Apprentissage | Faible (Terminal) | HY |
| Intérêt | Brique locale gratuite, immédiate | HY |
| Verdict | À TESTER (sans l'option PCC) | |

Sources : https://developer.apple.com/videos/play/wwdc2026/334/ ; https://www.apple.com/newsroom/2026/09/major-updates-for-apples-software-platforms-are-now-available/

## 2. Qwen4-35B-A3B (Alibaba, équipe Qwen)

| Critère | Contenu | Étiquette |
|---|---|---|
| Nom et éditeur | Qwen4-35B-A3B, Qwen (Alibaba) | FV |
| Nouveauté exacte | Premier modèle Qwen 4 en poids ouverts ; mélange d'experts : ~35 G paramètres principaux, ~3,8 G actifs (billet) / « 3B activated » (fiche), + ~20,5 G de plongements n-grammes, ~56 G au total ; contexte 1 048 576 jetons ; entrée texte, image, vidéo | FV |
| Date de lancement | Billet Hugging Face du 4 déc. 2026 ; dépôt créé le 3 déc. 2026 (UTC) | FV |
| Problème résolu | Modèle « de taille moyenne de grande qualité pour les installations locales » | DÉ |
| Performances | « Comparable » à Qwen 3.8 Flash Next ; chiffres en image seulement | DÉ |
| Disponibilité au Canada | Téléchargement libre | FV |
| Plateformes | M L X (mlx-lm, oMLX), llama.cpp, Ollama, LM Studio (quantifications liées) | FV (fiche) |
| Ollama | Ajout dans v0.40.21 (4 déc. 2026) relevé sur releasebot.io, non confirmé sur la page officielle | IN |
| Prix / licence | Gratuit, Apache 2.0 | FV |
| Taille des fichiers | unsloth MLX 4 bits ≈ 35 Go ; GGUF UD-IQ1_S ≈ 21,3 Go ; UD-IQ2_XXS ≈ 23,4 Go ; UD-IQ4_NL ≈ 33,1 Go (API Hugging Face, 13 déc. 2026) | FV + CA |
| Adéquation 24 Go | Non réaliste (fichiers ≥ 21 Go + système + contexte) | CA |
| Sécurité / confidentialité | Exécution locale : aucune donnée envoyée par le modèle lui-même | HY |
| Entraînement sur les données | Sans objet en local | — |
| Limites techniques | Mémoire du contexte long non chiffrée par l'éditeur | NT |
| Risques | Versions très compressées dégradées ; lecture d'images imparfaite | HY |
| Verdict | PAS PRIORITAIRE sur 24 Go ; À SURVEILLER pour un Mac Studio | |

Repère hors fenêtre (socle) : Gemma 4 26B-A4B QAT Q4_0 (Google), fichier `gemma-4-26B_q4_0-it.gguf` ≈ 14,4 Go + module vision ≈ 1,2 Go (dépôt créé le 1er mai 2026, API Hugging Face) — FV.

Sources : https://huggingface.co/Qwen/Qwen4-35B-A3B ; https://huggingface.co/blog/qwen4 ; https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF ; https://huggingface.co/unsloth/Qwen4-35B-A3B-MLX-4bit ; https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-gguf ; https://releasebot.io/updates/ollama

## 3. Recherche web privée : SearXNG + Open WebUI (astuce de fondation, hors fenêtre) ; recherche web d'Ollama

| Critère | Contenu | Étiquette |
|---|---|---|
| Nom et éditeur | SearXNG (métamoteur libre) ; Open WebUI (interface libre) | FV |
| Nouveauté | Aucune dans la fenêtre : astuce de fondation, dite comme telle à l'antenne | FV |
| Fonctionnement | SearXNG agrège les résultats d'autres services ; « Users are neither tracked nor profiled » | DÉ (doc Open WebUI) |
| Réglages | `json` dans `formats` de `settings.yml` (sinon 403) ; `SEARXNG_QUERY_URL` se terminant par `/search?q=<query>` ; Réglages > Admin > Outils > Recherche web ; bouton par conversation, réinitialisé au rechargement | FV |
| Ce qui sort | La requête est transmise aux moteurs interrogés | FV (agrégation) + HY |
| Sécurité | Le guide propose d'ouvrir le port à 0.0.0.0 : déconseillé ici, garder 127.0.0.1 | FV + HY |
| Recherche web d'Ollama | Compte Ollama gratuit + clé API ; requête POST vers ollama.com/api/web_search ; durée de conservation non indiquée | FV / NT |
| Prix | Gratuits (logiciels libres) ; Ollama : compte gratuit, quotas non indiqués | FV / NT |
| Astuce | Faire écrire et afficher la requête par le modèle local, sans nom, montant, adresse ni numéro de compte | HY |
| Verdict | SearXNG : À TESTER ; recherche web d'Ollama : PAS PRIORITAIRE (règle de l'auditeur) | |

Sources : https://docs.openwebui.com/features/chat-conversations/web-search/providers/searxng ; https://docs.ollama.com/capabilities/web-search

## 4. Mac Studio M5 Max / M5 Ultra, Mac mini M5 Pro (Apple) et LM Link (LM Studio)

| Critère | Contenu | Étiquette |
|---|---|---|
| Date | Annonce 25 août 2026 ; livraisons dès le 22 sept. 2026 ; 512 Go « fin octobre » | FV |
| Prix au Canada | Mac Studio M5 Max dès 3 499 $ CA (éducation 3 219 $) ; M5 Ultra dès 7 799 $ CA (éducation 7 229 $) ; Mac mini M5 Pro dès 2 399 $ CA ; Mac mini M6 dès 1 249 $ CA | FV (Newsroom Canada) |
| Configurations de départ (boutique CA) | M5 Max 18 cœurs CPU / 32 GPU / 36 Go / 512 Go ; M5 Ultra 96 Go / 1 To | FV |
| Prix avec 128 ou 512 Go | Non lisible sur la page | NT |
| Mémoire et bande passante | M5 Max jusqu'à 128 Go, jusqu'à 614 Go/s ; M5 Ultra jusqu'à 512 Go, 1,2 To/s ; Mac mini M5 Pro jusqu'à 64 Go, 307 Go/s | FV |
| IA | « run enormous LLMs entirely on device » ; accélérateurs neuronaux dans chaque cœur GPU | DÉ |
| Grappe | Thunderbolt 5 (120 Gb/s) + RDMA ; « jusqu'à 3x » plus rapide avec 4 systèmes (tests Apple, juillet 2026) | DÉ |
| LM Link | Aperçu ; connexions chiffrées de bout en bout via Tailscale ; conversations hors des serveurs de LM Studio ; liste des appareils connue du service (découverte) ; gratuit pendant l'aperçu, offres gratuites et payantes annoncées | FV / DÉ |
| Date de LM Link | Lancement initial non trouvé ; LM Studio 0.4.20 (22 juil. 2026) ajoute l'usage avec Bionic | NT / FV |
| Siri (écarté) | « Certain Apple Intelligence features that rely on server-side models are subject to daily usage limits » | FV |
| DeepSeek V4.1 Flash (écarté) | « requires at least 300 GB of VRAM » (notes Ollama via releasebot) | IN |
| Verdict | À SURVEILLER (pas d'achat avant d'avoir mesuré la pression mémoire sur le portable) | |

Sources : https://www.apple.com/ca/newsroom/2026/08/apple-introduces-new-mac-studio-with-m5-max-and-m5-ultra/ ; https://www.apple.com/newsroom/2026/08/apple-introduces-new-mac-studio-with-m5-max-and-m5-ultra/ ; https://www.apple.com/ca/newsroom/2026/09/the-new-mac-mini-and-mac-studio-are-available-today/ ; https://www.apple.com/ca/shop/buy-mac/mac-studio ; https://lmstudio.ai/link ; https://lmstudio.ai/docs/lmlink/basics/faq ; https://lmstudio.ai/changelog/lmstudio

## Candidats écartés
- Siri d'Apple (mac OS 27) : fonctions dépendantes de modèles serveur, limites quotidiennes.
- DeepSeek V4.1 Flash : ≥ 300 Go de mémoire.
- Open WebUI 0.13.x (MCP, Tether) : année des versions non lisible sur la page consultée → à revérifier pour un prochain épisode.
- Ollama 0.40.22 (pagination des conversations M L X sur disque) : source agrégateur seulement → à confirmer.
