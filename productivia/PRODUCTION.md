# Guide de production d'un épisode de Productiv'IA

Émission distincte de Coffre-Fort, dans le même dépôt (dossier `productivia/`). Exécutée chaque jour par une tâche planifiée (un épisode par jour, publié tôt le matin, heure de l'Est).
Flux : https://inukshukkanata-collab.github.io/coffre-fort-podcast/productivia/feed.xml

## 0. Ligne éditoriale (texte exact de l'auditeur, 3 décembre 2026, à respecter strictement)
L'émission a été relancée à zéro le 2 décembre 2026. Cette ligne, transmise par l'auditeur le 3 décembre 2026 (et confirmée le soir même en faisant refaire l'épisode 3), remplace toutes les précédentes et **prime sur toute consigne contraire du texte de la tâche planifiée**.

### Format (Antoine et Camille)

Un épisode d'environ 20 min par jour, publié vers 6 h, heure de l'Est, envoyé par e-mail et mis dans le flux. Seulement des voix Gemini 3.8, écrit pour l'oreille. Bien s'assurer que les voix restent les mêmes tout au long de l'épisode et aussi d'un épisode à l'autre. Uniquement voix française de France.

### Contenu

Découvrir jusqu'à 5 nouveaux outils ou fonctionnalités d'IA pour la productivité personnelle, sortis dans les 6 derniers mois au moment de la production, avec au moins un cas d'usage pour chaque.
Priorité à Claude Pro et à Copilot dans Microsoft 365 Premium grand public, en vérifiant que la fonction est bien incluse dans l'offre.
Inclure aussi des nouvelles fonctionnalités de Gemini, ChatGPT, Perplexity, Kimi, DeepSeek à condition que ces nouveautés n'aient pas leur équivalent (ou qu'elles soient supérieures ) dans Claude Pro et Copilot 365 Premium.
Le cœur de l'émission, ce sont les cas pratiques avec la situation, la demande exacte, le résultat, la vérification, le piège et l'avant/après, plus un « pas à pas pour essayer ce soir ».
Toute la productivité personnelle est couverte : courriel, agenda, documents, réunions, recherche, paperasse, finances personnelles, gestion de projets, tableaux de bord, gestion de tâches, prise de notes, gestion du temps, etc.
Si il manque de nouveautés ou fonctionnalités à mentionner pour en avoir 5 alors compléter en priorité avec des astuces / cas concrets d'utilisation de Claude Pro et Copilot MSFT 365 Premium puis secondairement de Gemini, ChatGPT, Perplexity, DeepSeek et Kimi. (Ajout de l'auditeur du 4 décembre 2026.)

### Rigueur

On s'appuie d'abord sur les sources officielles, et la presse ne sert qu'à repérer. La date de lancement est toujours donnée. Aucun prix ni aucune actualité n'est inventé, aucune hallucination n'est permise, et on ne reprend pas un outil déjà traité.
On précise la disponibilité au Canada, avec le prix en dollars canadiens quand il existe.
Chaque info est classée en interne (fait vérifié, déclaration de l'éditeur, résultat indépendant, calcul, hypothèse ou incertitude), mais ne pas le dire à l'antenne.
Chaque élément a une fiche écrite de 25 critères (prix, confidentialité, sécurité, limites…) et reçoit un verdict : À tester, À surveiller ou Pas prioritaire.

### Application pratique
- **Voix** : ANTOINE = Puck, CAMILLE = Kore, jamais changées ; `gen_audio.py` impose `GEMINI_TTS_LANG=fr-FR` (français de France) et une température basse (`GEMINI_TTS_TEMPERATURE`) pour garder un timbre stable d'un bloc à l'autre. Les deux variables sont propres à Productiv'IA (sans elles, le module partagé ne change rien pour les autres émissions).
- **Étiquettes jamais dites à l'antenne** : pas de « fait vérifié », « déclaration de l'éditeur », « hypothèse », « incertitude », « estimation de notre part », etc. On attribue naturellement (« selon le centre d'aide », « Anthropic annonce », « on n'a pas trouvé cette information ») et on ne présente jamais une affirmation de l'éditeur comme un fait établi. Les étiquettes vont uniquement dans la fiche écrite.
- **Priorité** : chercher d'abord dans Claude Pro et Copilot Premium ; un élément n'y figurant pas n'est retenu que s'il n'a pas d'équivalent ou s'il est supérieur (justification dans la fiche, et dite simplement à l'antenne).
- **Prix inconnu** : « prix non vérifié au moment de l'enregistrement ». **Sécurité non publique** : « information de sécurité non trouvée dans les sources publiques consultées ».
- Pour un cas financier, rappeler qu'il ne s'agit pas d'un conseil financier personnalisé.
- **Toujours 5 éléments** (ajout du 4 décembre 2026) : d'abord les nouveautés vérifiées de moins de 6 mois (on n'invente jamais de nouveauté pour remplir) ; s'il en manque, compléter **en priorité** avec des astuces ou cas concrets d'utilisation de Claude Pro et de Copilot dans Microsoft 365 Premium, **puis secondairement** de Gemini, ChatGPT, Perplexity, DeepSeek et Kimi. Une astuce est annoncée comme telle à l'antenne (pas présentée comme une nouveauté), porte sur une fonction vérifiée sur une source officielle comme incluse dans l'offre, et ne répète ni un outil, ni un cas, ni une astuce déjà présentés (`outils-traites.md`, section « Astuces »). Chaque astuce a au moins un cas concret complet ; sa fiche écrite peut être abrégée, mais garde prix/offre, disponibilité au Canada, confidentialité, limites et verdict.
- Durée : 19 à 21 min ; avec 5 éléments, écourter chaque élément plutôt que dépasser.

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
TTS_ENGINE=gemini GEMINI_TTS_MODELS=gemini-3.8-flash-tts python3 outils/gen_audio.py scripts/episode-NNN.md episodes/productivia-NNN.mp3 "Productiv'IA, épisode N : <titre>" N
ffprobe -v error -show_entries format=duration -of default=nw=1 episodes/productivia-NNN.mp3
```
- Règle stricte de l'auditeur : uniquement les voix Gemini 3.8 de l'émission (ANTOINE = Puck, CAMILLE = Kore), identiques dans tout l'épisode et d'un épisode à l'autre, en français de France (`GEMINI_TTS_LANG=fr-FR`, réglé par défaut dans `gen_audio.py`), via le module partagé `../outils/gemini_tts.py`. Aucun repli (ni Gemini 3.1, ni Supertonic, ni Piper). La dernière ligne affichée doit être `moteur : gemini`. Si toutes les clés sont épuisées : ne pas publier et le signaler.
- Les clés (GEMINI_API_KEY, GEMINI_API_KEY_2, …) tournent automatiquement ; ne jamais afficher ni écrire une clé. Quota partagé avec Coffre-Fort : éviter les régénérations inutiles.
- Durée visée environ 20 min (19 à 21 min) ; sinon ajuster le script et régénérer une fois au plus. Habillage musical propre à l'émission (`outils/musique.py`, fa majeur).

## 5. Publication
- Ajouter à `episodes.json` : `{"num": N, "titre": "Épisode N : <titre>", "description": "<2 à 3 phrases avec les éléments et leurs verdicts>", "date": "<AAAA-MM-JJ>T<HH:MM>:00-05:00", "fichier": "productivia-NNN.mp3", "sources": [{"titre": "...", "url": "..."}]}` (-04:00 en heure d'été). Les sources officielles apparaissent dans la description de l'épisode.
- Mettre à jour `outils-traites.md`.
- `python3 outils/build_feed.py . https://inukshukkanata-collab.github.io/coffre-fort-podcast/productivia`
  (régénère aussi les pages de partage `index.html` et `e/NNN.html` : les ajouter au commit avec `git add -A`). Les GUID du flux portent le préfixe `productivia-r2-` (relance) pour qu'Apple Podcasts ne confonde pas les nouveaux épisodes avec les anciens de même numéro.
- Commit (« Productiv'IA, épisode N : <titre> ») et push sur `main` (`git pull --rebase origin main` avant). GitHub Pages publie en une à deux minutes. Vérifier que le MP3 et le flux répondent HTTP 200.

## 6. E-mail
- Gmail `send_message` à inukshuk.kanata@gmail.com uniquement.
- Objet : `Productiv'IA, épisode N : <titre>`
- Corps en texte brut : une phrase d'intro avec la durée et ce qu'on découvre, le lien direct
  `https://inukshukkanata-collab.github.io/coffre-fort-podcast/productivia/episodes/productivia-NNN.mp3`,
  puis une ligne « Partager cet épisode : https://inukshukkanata-collab.github.io/coffre-fort-podcast/productivia/e/NNN.html »,
  « Au programme » avec un tiret par élément (nom, éditeur, verdict), puis les sources principales.
- Pas de pièce jointe : envoyer le lien.
