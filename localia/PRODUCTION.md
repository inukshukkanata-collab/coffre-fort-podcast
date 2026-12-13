# Guide de production d'un épisode de Local'IA

Cinquième émission du dépôt (dossier `localia/`), distincte de Coffre-Fort, Productiv'IA, Deal'IA et Derrière l'écran. Créée le 13 décembre 2026 à la demande de l'auditeur. Exécutée chaque jour par une tâche planifiée : un épisode par jour, publié vers 6 h, heure de l'Est.
Flux : https://inukshukkanata-collab.github.io/coffre-fort-podcast/localia/feed.xml
Page de l'émission : https://inukshukkanata-collab.github.io/coffre-fort-podcast/localia/

## 0. Ligne éditoriale (demande de l'auditeur du 13 décembre 2026, à respecter strictement)

Texte d'origine de l'auditeur : « je cherche à trouver la meilleure façon d'avoir l'équivalent du maximum possible du meilleur des fonctionnalités de Claude, Copilot, Gemini, ChatGPT etc. mais uniquement en local sur son MacBook Pro M4 Pro 24 Go (mes données restent sur mon Mac). Si l'achat de hardware supplémentaire (environnement Mac) est nécessaire alors il faut en tenir compte. J'aimerais donc un podcast quotidien qui remonte 6 mois en arrière à compter de la diffusion de l'épisode et qui apporte des fonctionnalités, astuces, nouveautés… qui permet d'aider l'auditeur à se construire son propre assistant IA qui fonctionnerait uniquement en local (aucune donnée ne sort du Mac) avec quand même la possibilité de consulter internet pour des infos externes en temps réel (mais sans que mes données ne sortent du Mac) et qui se rapprocherait le plus du maximum possible du meilleur des fonctionnalités de Claude, Copilot, Gemini, ChatGPT etc. L'auditeur dispose d'un MacBook Pro 16 pouces nov. 2024, puce M4 Pro et 24 Go de mémoire vive mais il pourrait considérer acheter en complément un nouveau matériel Mac pour atteindre son objectif (Mac Studio par exemple ?) tout en conservant son MacBook Pro. »

### Format
- Un épisode d'**environ 20 minutes** par jour (19 à 21 min), publié vers **6 h, heure de l'Est**, envoyé par courriel et mis dans le flux.
- Deux animateurs fixes : **HUGO** (essaie tout, pratique) et **NORA** (vérifie, sources). **Voix Gemini 3.8 uniquement, en français de France** (fr-FR) : HUGO = **Iapetus**, NORA = **Laomedeia**. Ne jamais les changer.
- Texte **écrit pour l'oreille**.

### Contenu
- **Fenêtre : les 6 mois précédant la date de diffusion.** Jusqu'à 5 éléments par épisode (nouveautés, fonctions, astuces), chacun avec sa **date de sortie**. On en présente moins plutôt que de remplir. Une astuce « de fondation » plus ancienne est permise si elle est utile, mais elle est **dite comme telle** à l'antenne.
- **Le fil rouge : construire un assistant 100 % local** sur le MacBook Pro M4 Pro 24 Go, brique par brique : modèles ouverts, moteurs (Ollama, LM Studio, MLX, llama.cpp), interfaces, mémoire à long terme, recherche dans ses documents, **recherche web sans fuite de données**, voix, vision, agents et MCP locaux, automatisations, matériel complémentaire (Mac Studio, Mac mini, grappe), lien entre plusieurs Mac.
- **Toujours comparer** avec la fonction équivalente de Claude, ChatGPT, Gemini ou Copilot : ce qu'on atteint en local, ce qui manque encore.
- **La question des 24 Go** à chaque modèle : taille réelle des fichiers (API Hugging Face : `https://huggingface.co/api/models/<dépôt>/tree/main?recursive=true`), rentre-t-il, avec quelle marge. Sinon : quel Mac faudrait-il.
- **Règle d'or du web** : la requête sort, les données restent. Signaler tout service qui envoie des données hors du Mac (nuage, compte, télémétrie, Private Cloud Compute) : il ne respecte pas la règle, le dire.
- **Le cœur de l'émission, ce sont les cas pratiques** : situation, demande exacte, résultat, vérification, piège, avant / après (gains = hypothèses), plus un **« pas à pas pour essayer ce soir »**.
- **Matériel** : prix en dollars canadiens (communiqués canadiens d'Apple, boutique apple.com/ca) ; jamais de prix de configuration non lu. Aucun conseil d'achat présenté comme certitude : une opinion argumentée.

### Rigueur
- **Sources officielles d'abord** (annonces, documentation, notes de version, fiches de modèle, pages de prix). La presse et les agrégateurs ne servent qu'à **repérer** ; ce qui n'est confirmé que par un agrégateur est dit comme incertain.
- **Aucun prix, aucune actualité ni aucun chiffre inventé. Aucune hallucination.** Ce qui n'a pas été lu n'est pas dit. Sécurité non publique : « Information de sécurité non trouvée dans les sources publiques consultées. »
- **Pas de répétition** des éléments de `outils-traites.md` sans nouveauté réelle.
- **Étiquettes** dans la fiche écrite (FV, DÉ, RI, CA, HY, IN, NT) ; à l'oral, ne jamais présenter une déclaration de l'éditeur, une hypothèse ou une incertitude comme un fait.
- **Fiche de 25 critères** par élément (modèle : `sources/episode-001.md`) et **verdict : À tester, À surveiller ou Pas prioritaire**.

## 1. Numéro et continuité
- N = (plus grand `num` dans `episodes.json`) + 1. Si un épisode porte déjà la date du jour en heure de l'Est (`TZ=America/Toronto date +%F`, comparée aux dix premiers caractères du champ `date`), ne rien faire. Le champ `date` porte le décalage de l'heure de l'Est (-05:00, ou -04:00 en heure d'été).
- Lire `outils-traites.md` (pistes comprises) et le script précédent pour le ton et la continuité de la construction.

## 2. Veille (avant d'écrire)
- Recherches web en mode « extended » sur la fenêtre de 6 mois et sur les dernières 24 h / 7 jours : notes de version d'Ollama, LM Studio, MLX / mlx-lm, llama.cpp, Open WebUI, Jan, exo ; nouveaux modèles ouverts (Qwen, Gemma, Mistral, Llama, DeepSeek, gpt-oss, Phi…) ; Apple (mac OS, Foundation Models, matériel, communiqués canadiens) ; outils de recherche web privée (SearXNG…), voix, RAG, MCP, agents locaux.
- Lire les pages officielles (WebFetch) ; ne jamais deviner une URL. Sur GitHub, seules les pages web publiques sont lisibles (l'API GitHub est limitée au dépôt de l'émission).
- Fiche des 25 critères par élément dans `sources/episode-NNN.md` : nom et éditeur ; nouveauté exacte ; date ; problème résolu ; brique de l'assistant ; cas concrets ; avant / après ; maturité ; disponibilité au Canada ; plateformes (mac OS, puce minimale) ; intégrations ; prix (CAD si officiel) ; licence ; taille / mémoire nécessaire et adéquation 24 Go ; sécurité ; confidentialité (ce qui sort du Mac) ; télémétrie ; stockage ; limites techniques ; limites opérationnelles ; risques ; apprentissage ; équivalent chez Claude / ChatGPT / Gemini / Copilot ; intérêt ; verdict. Lister aussi les candidats écartés.

## 3. Script : `scripts/episode-NNN.md`
- Une réplique par ligne : `HUGO: texte` ou `NORA: texte`. Sections `## Titre` (virgule musicale entre sections).
- Structure : ouverture (rappel bref de l'objectif, programme du jour) ; un bloc par élément (ce que c'est, date, prix / licence, adéquation 24 Go, deux cas pratiques complets, pas à pas pour ce soir, limites et confidentialité, comparaison avec les grands assistants, verdict) ; « ce qu'on a écarté » ; conclusion avec récapitulatif des verdicts et où en est la construction.
- **3 650 à 3 750 mots de répliques** (épisode 1 : 3 729 mots, 20 min 47 s). `grep -E "^(HUGO|NORA):" scripts/episode-NNN.md | wc -w`
- Écrire pour l'oreille : pas de listes, pas d'URL, pas de symboles ; sigles espacés (« M L X », « R A G », « M C P ») ; nombres, dates et prix en toutes lettres ; devise toujours précisée.

## 4. Audio (voix Gemini 3.8 uniquement)
```
cd <dépôt>/localia
TTS_ENGINE=gemini GEMINI_TTS_MODELS=gemini-3.8-flash-tts python3 outils/gen_audio.py scripts/episode-NNN.md episodes/localia-NNN.mp3 "Local'IA, épisode N : <titre>" N
ffprobe -v error -show_entries format=duration -of default=nw=1 episodes/localia-NNN.mp3
```
- Uniquement HUGO = Iapetus, NORA = Laomedeia, fr-FR, via `../outils/gemini_tts.py`. Aucun repli (ni Gemini 3.1, ni Supertonic, ni Piper). Dernière ligne affichée : `moteur : gemini`. Si toutes les clés sont épuisées : ne pas publier et le signaler.
- Clés GEMINI_API_KEY, GEMINI_API_KEY_2, … : rotation automatique ; ne jamais afficher ni écrire une clé. Quota partagé avec les autres émissions : éviter les régénérations.
- Durée 19 à 21 min ; sinon ajuster et régénérer une fois au plus. Habillage musical propre (`outils/musique.py`, ré majeur). Pochette : `outils/cover.py`.

## 5. Publication
- Ajouter à `episodes.json` : `{"num": N, "titre": "Épisode N : <titre>", "description": "<2 à 3 phrases avec les éléments et leurs verdicts>", "date": "<AAAA-MM-JJ>T<HH:MM>:00-05:00", "fichier": "localia-NNN.mp3", "sources": [{"titre": "...", "url": "..."}]}`.
- Mettre à jour `outils-traites.md`.
- `python3 outils/build_feed.py . https://inukshukkanata-collab.github.io/coffre-fort-podcast/localia` (régénère `feed.xml`, `index.html`, `e/NNN.html` : `git add -A localia`). GUID : `localia-NNN`. Ne jamais réutiliser un nom de MP3.
- Commit (« Local'IA, épisode N : <titre> ») et push sur `main` (`git pull --rebase origin main` avant). Vérifier que le MP3 et le flux répondent HTTP 200 après une à deux minutes.

## 6. Courriel
- Gmail `send_message` à inukshuk.kanata@gmail.com uniquement. Objet : `Local'IA, épisode N : <titre>`.
- Corps en texte brut : une phrase d'intro avec la durée et ce qu'on découvre ; le lien direct `https://inukshukkanata-collab.github.io/coffre-fort-podcast/localia/episodes/localia-NNN.mp3` ; « Partager cet épisode : https://inukshukkanata-collab.github.io/coffre-fort-podcast/localia/e/NNN.html » ; « Au programme » avec un tiret par élément (nom, éditeur, verdict) ; puis les sources principales. Pas de pièce jointe.
