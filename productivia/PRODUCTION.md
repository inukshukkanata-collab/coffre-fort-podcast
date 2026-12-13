# Guide de production d'un épisode de Productiv'IA

Émission distincte de Coffre-Fort, dans le même dépôt (dossier `productivia/`). Exécutée chaque jour par une tâche planifiée (un épisode par jour, publié tôt le matin, heure de l'Est).
Flux (abonnement de l'auditeur) : https://inukshukkanata-collab.github.io/coffre-fort-podcast/productivia/prive.xml (feed.xml est généré aussi)

## 0. Ligne éditoriale (consignes de l'auditeur du 4 décembre 2026, texte d'origine, à respecter strictement)
L'émission a été relancée à zéro le 4 décembre 2026 : tous les épisodes précédents (y compris ceux de la relance du 2 décembre) ont été effacés et la numérotation repart à 1. Les épisodes 1, 2 et 3 de cette série ont été publiés le 4 décembre 2026 ; à partir du 5 décembre, un épisode par jour (4, 5, 6…). Ces consignes remplacent toutes les précédentes.

Texte de l'auditeur, tel quel :

> **Format (Antoine et Camille)**
>
> Un épisode d'environ 20 min par jour, publié vers 6 h, heure de l'Est, envoyé par e-mail et mis dans le flux.
> Seulement des voix Gemini 3.8 en français de France, écrites pour l'oreille. Les voix restent les mêmes tout au long de l'épisode et d'un épisode à l'autre.
>
> **Contenu**
>
> Jusqu'à 5 nouveaux outils ou fonctionnalités d'IA pour la productivité personnelle, sortis dans les 6 derniers mois au moment de la production, avec au moins un cas d'usage chacun.
> Priorité à Claude Pro et à Copilot dans Microsoft 365 Premium grand public, en vérifiant que la fonction est bien incluse dans l'offre.
> Gemini, ChatGPT, Perplexity, Kimi et DeepSeek sont inclus si leur nouveauté n'a pas d'équivalent dans ces deux offres, ou si elle y est supérieure.
> Si il manque de nouveautés ou fonctionnalités à mentionner pour en avoir 5 alors compléter en priorité avec des astuces / cas concrets d'utilisation de Claude Pro et Copilot MSFT 365 Premium puis secondairement de Gemini, ChatGPT, Perplexity, DeepSeek et Kimi.
> Le cœur de l'émission, ce sont les cas pratiques : la situation, la demande exacte, le résultat, la vérification, le piège et l'avant/après, plus un « pas à pas pour essayer ce soir ».
> Toute la productivité personnelle est couverte : courriel, agenda, documents, réunions, recherche, paperasse, finances personnelles, gestion de projets, tableaux de bord, tâches, prise de notes, gestion du temps, etc.
>
> **Rigueur**
>
> Les sources officielles passent d'abord, et la presse sert seulement à repérer. La date de lancement est toujours donnée.
> Aucun prix ni aucune actualité inventés, aucune hallucination, et aucun outil déjà traité n'est repris.
> La disponibilité au Canada est précisée, avec le prix en dollars canadiens quand il existe.
> Chaque info est classée en interne (fait vérifié, déclaration de l'éditeur, résultat indépendant, calcul, hypothèse ou incertitude), sans que ce soit dit à l'antenne.
> Chaque élément a une fiche écrite de 25 critères (prix, confidentialité, sécurité, limites…) et reçoit un verdict : À tester, À surveiller ou Pas prioritaire.

Application pratique :
- **Toujours 5 éléments par épisode** : d'abord les nouveautés (moins de 6 mois, date de lancement dite à l'antenne), puis, s'il en manque, des astuces / cas concrets de Claude Pro et de Copilot dans Microsoft 365 Premium (dire à l'antenne que ce sont des astuces et non des nouveautés), puis seulement des astuces Gemini, ChatGPT, Perplexity, DeepSeek, Kimi.
- **Inclusion dans l'offre** : vérifier sur une source officielle que la fonction est incluse dans Claude Pro ou dans Microsoft 365 Premium grand public (pas les licences professionnelles Microsoft 365 Copilot). Pour un autre outil, dire à l'antenne pourquoi il n'a pas d'équivalent ou fait mieux, et le justifier dans la fiche.
- **Au moins un cas pratique complet par élément** (situation, demande exacte, résultat, vérification, piège, avant/après), plus un pas à pas pour essayer ce soir. Un cas financier : rappeler que ce n'est pas un conseil financier personnalisé.
- **Pas de répétition** : aucun outil, fonctionnalité ni astuce déjà listé dans `outils-traites.md` (série relancée le 4 décembre 2026). Les cas pratiques sont nouveaux aussi.
- **Canada** : disponibilité au Canada et prix en dollars canadiens d'une page officielle canadienne ; sinon « Prix en dollars canadiens non vérifié au moment de l'enregistrement ». La France n'est pas mentionnée.
- **Étiquettes** (FV, DÉ, RI, CA, HY, IN, NT) dans la fiche écrite seulement ; à l'oral on parle naturellement, sans jamais présenter une déclaration de l'éditeur, une hypothèse ou une incertitude comme un fait.
- **Aucune hallucination** : ce qui n'a pas été lu sur une source officielle n'est pas dit. Sécurité non publique : « Information de sécurité non trouvée dans les sources publiques consultées. »
- Pages officielles bloquées depuis le conteneur (ex. help.openai.com, refusé par le proxy) : les lire avec le navigateur intégré si disponible, sinon ne rien affirmer.
- Durée : environ 20 minutes (19 à 21 min).
- Flux privés (itunes:block), comme Coffre-Fort et Deal'IA. L'auditeur est abonné dans Apple Podcasts à `productivia/prive.xml` (4 décembre 2026) : l'ancienne adresse `feed.xml`, soumise à Podcasts Connect, n'est plus acceptée par Apple pour l'abonnement par URL. `build_feed.py` génère les deux fichiers : toujours les publier ensemble ; ne jamais soumettre `prive.xml` à Podcasts Connect.

## 1. Numéro et continuité
- N = (plus grand `num` dans `episodes.json`) + 1 (1 si la liste est vide). Si un épisode porte déjà la date du jour en heure de l'Est (`TZ=America/Toronto date +%F`, comparée aux dix premiers caractères du champ `date` de `episodes.json`), ne rien faire. Le champ `date` s'écrit toujours avec la date et le décalage de l'heure de l'Est (-05:00 ou -04:00).
- Lire `outils-traites.md` (ne pas répéter un outil ou une fonctionnalité ; revérifier les « À surveiller ») et le script précédent pour le ton.

## 2. Veille (avant d'écrire)
- Commencer par les notes de version officielles de Claude (support.claude.com, article « Release notes ») et les nouveautés de Copilot grand public / Microsoft 365 Premium (blogue Microsoft Copilot, page Premium canadienne, centre d'aide Microsoft), sur 6 mois ; puis recherches web en mode « extended » : annonces IA des dernières 24 h et 7 jours, et notes de version des grands éditeurs (OpenAI / ChatGPT, Google / Gemini, Perplexity, Moonshot / Kimi, DeepSeek, etc.), en ne retenant hors Claude et Copilot que ce qui n'a pas d'équivalent dans ces deux offres ou y est supérieur.
- Lire les pages officielles avec l'agent `web-fetch` (plusieurs URL par agent, demander des citations courtes, les dates exactes, et de signaler ce qui est absent). Ne jamais deviner une URL : seulement celles trouvées par la recherche.
- Écarter : fonctions réservées aux entreprises (Team, Enterprise, licences Microsoft 365 Copilot), outils pour développeurs purs, levées de fonds, rumeurs, modèles sans usage concret, mises à jour mineures.
- Pour chaque élément retenu, remplir la fiche des 25 critères dans `sources/episode-NNN.md` (modèle : `sources/episode-001.md`) : nom et éditeur ; nouveauté exacte ; date de lancement ; problème résolu ; cible ; cas concrets ; avant / après ; maturité ; disponibilité au Canada ; Mac / Windows / Web / mobile ; intégrations ; prix (CAD si officiel) ; essai ; limites gratuites ou quotas ; sécurité ; confidentialité ; entraînement sur les données ; stockage ; conformité ; limites techniques ; limites opérationnelles ; risques ; apprentissage ; intérêt ; verdict. Chaque ligne porte son étiquette (FV fait vérifié, DÉ déclaration de l'éditeur, RI résultat indépendant, CA calcul, HY hypothèse, IN incertitude, NT non trouvé). Lister aussi les candidats écartés et pourquoi.

## 3. Script : `scripts/episode-NNN.md`
- Français, deux animateurs : ANTOINE et CAMILLE. Une réplique par ligne : `ANTOINE: texte` ou `CAMILLE: texte`. Sections `## Titre` (virgule musicale entre sections).
- Structure : ouverture (la méthode en deux phrases, ce qu'on découvre aujourd'hui et pourquoi) ; puis une section par élément (ce que c'est, date de lancement, disponibilité et prix au Canada, au moins un cas pratique complet, pas à pas pour ce soir, limites et confidentialité en bref, verdict), Claude Pro et Copilot Premium en premier quand il y en a ; conclusion avec récapitulatif des verdicts.
- 3 500 à 3 700 mots de répliques : environ 20 min avec Gemini 3.8 (3 600 mots ≈ 20 min 15 s mesuré le 3 déc. 2026). `grep -E "^(ANTOINE|CAMILLE):" scripts/episode-NNN.md | wc -w`
- Écrire pour l'oreille : pas de listes, pas d'URL, pas de symboles ; sigles espacés (« M C P », « C S V ») ; dates et prix en toutes lettres ; devise toujours précisée.

## 4. Audio (voix Gemini 3.8 uniquement)
```
cd <dépôt>/productivia
TTS_ENGINE=gemini GEMINI_TTS_MODELS=gemini-3.8-flash-tts python3 outils/gen_audio.py scripts/episode-NNN.md episodes/productivia-r4-NNN.mp3 "Productiv'IA, épisode N : <titre>" N
ffprobe -v error -show_entries format=duration -of default=nw=1 episodes/productivia-r4-NNN.mp3
```
- Règle stricte de l'auditeur : uniquement les voix Gemini 3.8 de l'émission (ANTOINE = Puck, CAMILLE = Kore), identiques dans tout l'épisode et d'un épisode à l'autre, en français de France (`GEMINI_TTS_LANG=fr-FR`, réglé par défaut dans `gen_audio.py`), via le module partagé `../outils/gemini_tts.py`. Aucun repli (ni Gemini 3.1, ni Supertonic, ni Piper). La dernière ligne affichée doit être `moteur : gemini`. Si toutes les clés sont épuisées : ne pas publier et le signaler.
- Les clés (GEMINI_API_KEY, GEMINI_API_KEY_2, …) tournent automatiquement ; ne jamais afficher ni écrire une clé. Quota partagé avec Coffre-Fort : éviter les régénérations inutiles.
- Durée visée environ 20 min (19 à 21 min) ; sinon ajuster le script et régénérer une fois au plus. Habillage musical propre à l'émission (`outils/musique.py`, fa majeur).

## 5. Publication
- Ajouter à `episodes.json` : `{"num": N, "titre": "Épisode N : <titre>", "description": "<2 à 3 phrases avec les éléments et leurs verdicts>", "date": "<AAAA-MM-JJ>T<HH:MM>:00-05:00", "fichier": "productivia-r4-NNN.mp3", "sources": [{"titre": "...", "url": "..."}]}` (-04:00 en heure d'été). Les sources officielles apparaissent dans la description de l'épisode.
- Mettre à jour `outils-traites.md`.
- `python3 outils/build_feed.py . https://inukshukkanata-collab.github.io/coffre-fort-podcast/productivia`
  (régénère aussi les pages de partage `index.html` et `e/NNN.html` : les ajouter au commit avec `git add -A`). Fichiers MP3 nommés `productivia-r4-NNN.mp3` et GUID du flux préfixés `productivia-r4-` (relance du 4 décembre 2026, puis suppression des épisodes 5 à 8 le 13 décembre 2026 et reprise à l'épisode 9 le 14 décembre : préfixe r4 pour les nouveaux fichiers) pour qu'Apple Podcasts ne serve jamais l'audio en cache d'un ancien épisode de même numéro. Ne jamais réutiliser un nom de fichier : un épisode refait prend un suffixe (`productivia-r4-NNNb.mp3`) et un champ `guid` nouveau dans `episodes.json`.
- Commit (« Productiv'IA, épisode N : <titre> ») et push sur `main` (`git pull --rebase origin main` avant). GitHub Pages publie en une à deux minutes. Vérifier que le MP3 et le flux répondent HTTP 200.

## 6. E-mail
- Gmail `send_message` à inukshuk.kanata@gmail.com uniquement.
- Objet : `Productiv'IA, épisode N : <titre>`
- Corps en texte brut : une phrase d'intro avec la durée et ce qu'on découvre, le lien direct
  `https://inukshukkanata-collab.github.io/coffre-fort-podcast/productivia/episodes/productivia-r4-NNN.mp3`,
  puis une ligne « Partager cet épisode : https://inukshukkanata-collab.github.io/coffre-fort-podcast/productivia/e/NNN.html »,
  « Au programme » avec un tiret par élément (nom, éditeur, verdict), puis les sources principales.
- Pas de pièce jointe : envoyer le lien.
