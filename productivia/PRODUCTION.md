# Guide de production d'un épisode de Productiv'IA

Émission distincte de Coffre-Fort, dans le même dépôt (dossier `productivia/`). Exécuté chaque jour par une tâche planifiée, pour un envoi vers 17 h (heure de l'Est).
Flux : https://inukshukkanata-collab.github.io/coffre-fort-podcast/productivia/feed.xml

## 0. La promesse (consignes de l'auditeur, à respecter strictement)
Faire découvrir chaque jour jusqu'à **5 nouveaux outils ou nouvelles fonctionnalités d'IA** à travers des cas d'usage concrets de productivité personnelle. **Environ 20 minutes** (19 à 21 min).

**Ligne éditoriale ajustée le 1er décembre 2026 (demande de l'auditeur, à partir de l'épisode 3) :**
- **Privilégier Claude (offre Pro) et Copilot dans Microsoft 365 (offre grand public Premium)**, pour que l'auditeur apprenne chaque jour de nouvelles fonctionnalités de ces deux abonnements. Viser au moins deux éléments sur trois issus de Claude Pro ou de Microsoft 365 Premium ; les autres outils restent possibles s'ils sont vraiment importants.
- **Finances personnelles en retrait (ajusté le 1er décembre 2026, à partir de l'épisode 4)** : le thème reste à l'esprit (au plus un cas d'usage financier par épisode environ, quand il est naturel), mais n'est plus le fil rouge. Couvrir largement la productivité personnelle : courriel, agenda, documents, présentations, réunions, organisation, recherche, apprentissage, paperasse, projets personnels. Si un cas financier est utilisé, rappeler qu'il ne s'agit pas de conseil financier personnalisé.
- **Insister sur les cas d'usage et cas pratiques** : c'est le cœur de l'émission. Pour chaque fonctionnalité, au moins **deux cas pratiques détaillés** (situation, demande exacte formulée à l'outil, résultat attendu, vérification à faire, piège à éviter), avec le « avant / après ». Ajouter un « pas à pas pour l'essayer ce soir ». Les 25 critères restent tous couverts dans la fiche écrite ; à l'oral, les traiter plus brièvement (en regroupant ceux qui sont non trouvés) pour laisser la place aux cas pratiques.
- L'auditeur vit au Canada (heure de l'Est) : toujours préciser la disponibilité au Canada et en France, et les prix en dollars canadiens quand la page officielle canadienne les donne.
- Vérifier que la fonctionnalité est bien incluse dans l'offre visée (Pro pour Claude ; Premium grand public pour Microsoft, à ne pas confondre avec les licences professionnelles Microsoft 365 Copilot) ; sinon le dire (INCERTITUDE).
- Sources, par ordre de préférence : 1. annonces officielles des éditeurs ; 2. documentation officielle ; 3. notes de version ; 4. pages tarifaires officielles ; 5. documentation sécurité / confidentialité ; 6. blogs techniques officiels ; 7. démonstrations officielles ; 8. tests indépendants reconnus si nécessaire. La presse sert seulement à **repérer** ; chaque fait cité doit être confirmé sur une source officielle (sinon : « selon tel média », et étiquette INCERTITUDE).
- Fenêtre de découverte : **jusqu'à 6 mois** en arrière. Priorité aux nouveautés des dernières 24 h et 7 jours quand elles existent ; sinon, puiser dans les fonctionnalités des 6 derniers mois non encore traitées (vérifier `outils-traites.md`). Toujours dire à l'antenne la date de lancement.
- **Ne jamais remplir artificiellement.** S'il n'y a pas cinq nouveautés réellement importantes, en présenter moins et le dire à l'antenne.
- **Ne jamais inventer un prix.** Si non vérifiable sur la page tarifaire officielle : « Prix non vérifié au moment de l'enregistrement. »
- Sécurité non publique : « Information de sécurité non trouvée dans les sources publiques consultées. »
- À l'oral, étiquettes explicites : « Fait vérifié : … », « Déclaration de l'éditeur : … » (+ dire si un benchmark indépendant existe), « Résultat indépendant : … », « Calcul : … », « Hypothèse : … », « Incertitude : … ».

## 1. Numéro et continuité
- N = (plus grand `num` dans `episodes.json`) + 1. Si un épisode porte déjà la date du jour en heure de l'Est (`TZ=America/Toronto date +%F`, comparée aux dix premiers caractères du champ `date` de `episodes.json`), ne rien faire. Le champ `date` s'écrit toujours avec la date et le décalage de l'heure de l'Est (-05:00 ou -04:00).
- Lire `outils-traites.md` (ne pas répéter un outil sans nouveauté réelle ; revérifier les « À SURVEILLER ») et le script précédent pour le ton.

## 2. Veille (avant d'écrire)
- Commencer par les notes de version officielles de Claude (support.claude.com, article « Release notes ») et les nouveautés de Copilot grand public / Microsoft 365 Premium (blogue Microsoft Copilot, page Premium, centre d'aide), sur 6 mois ; puis recherches web en mode « extended » : annonces IA des dernières 24 h et 7 jours (assistants, courriel, notes, agenda, documents, réunions, navigateurs, recherche, tâches, automatisation personnelle), plus les notes de version des grands éditeurs (OpenAI, Anthropic, Google / Gemini / Workspace, Microsoft 365 Copilot, Apple, Amazon, Notion, Mistral, Perplexity, etc.) et les nouveaux outils.
- Lire les pages officielles avec l'agent `web-fetch` (plusieurs URL par agent, demander des citations courtes, les dates exactes, et de signaler ce qui est absent). Ne jamais deviner une URL : seulement celles trouvées par la recherche.
- Écarter : fonctions réservées aux entreprises quand l'auditeur ne peut pas y accéder (sauf mention brève), outils pour développeurs purs, levées de fonds, rumeurs, modèles sans usage concret, mises à jour mineures.
- Pour chaque outil retenu, remplir la fiche des 25 critères dans `sources/episode-NNN.md` (modèle : `sources/episode-001.md`) : nom et éditeur ; nouveauté exacte ; date ; problème résolu ; cible ; cas concret ; avant / après ; maturité ; géographie ; Mac / Windows / Web / mobile ; intégrations ; prix ; essai ; limites gratuites ; sécurité ; confidentialité ; entraînement sur les données ; stockage ; conformité ; limites techniques ; limites opérationnelles ; risques ; apprentissage ; intérêt ; verdict À TESTER / À SURVEILLER / PAS PRIORITAIRE. Lister aussi les candidats écartés et pourquoi.

## 3. Script : `scripts/episode-NNN.md`
- Français, deux animateurs : ANTOINE et CAMILLE. Une réplique par ligne : `ANTOINE: texte` ou `CAMILLE: texte`. Sections `## Titre` (virgule musicale entre sections).
- Structure : ouverture (rappel de la méthode en 3 phrases, combien d'outils aujourd'hui et pourquoi) ; une section par outil couvrant les 25 critères à l'oral, verdict à la fin ; si utile, un « flux de travail de la semaine » qui enchaîne les fonctionnalités sur un cas pratique concret (modèle : épisodes 3 et 4) et un « point confidentialité » ; conclusion avec récapitulatif des verdicts et ce qu'on suivra demain.
- 3 700 à 3 900 mots de répliques : environ 20 min avec Gemini (repli Supertonic : environ 24 min, accepté si Gemini est indisponible). `grep -E "^(ANTOINE|CAMILLE):" scripts/episode-NNN.md | wc -w`
- Écrire pour l'oreille : pas de listes, pas d'URL, pas de symboles ; sigles espacés (« M C P », « C S V ») ; dates et prix en toutes lettres ; devise toujours précisée (dollars américains, euros…).

## 4. Audio
```
pip install -q supertonic piper-tts
mkdir -p /tmp/tts && cd /tmp/tts
for v in fr_FR-siwis-medium fr_FR-tom-medium; do
  curl -sL -o $v.tar.bz2 https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/vits-piper-$v.tar.bz2 && tar xjf $v.tar.bz2
done
cd <dépôt>/productivia
VOICES_DIR=/tmp/tts python3 outils/gen_audio.py scripts/episode-NNN.md episodes/productivia-NNN.mp3 "Productiv'IA, épisode N : <titre>" N
ffprobe -v error -show_entries format=duration -of default=nw=1 episodes/productivia-NNN.mp3
```
- Moteur principal : Gemini TTS via le module partagé `../outils/gemini_tts.py` (voix fixes ANTOINE = Puck, CAMILLE = Kore, distinctes de Coffre-Fort). La clé est un secret réseau de l'environnement (jamais dans le dépôt). Règle stricte de l'utilisateur : modèle `gemini-3.8-flash-tts` uniquement, lancé avec `TTS_ENGINE=gemini GEMINI_TTS_MODELS=gemini-3.8-flash-tts`, aucun repli (ni Gemini 3.1, ni Supertonic, ni Piper) ; si le quota est épuisé, ne pas publier. Cadence : un seul épisode d'environ 20 minutes par jour (demande du 2 décembre 2026). Habillage musical propre à l'émission (`outils/musique.py`, fa majeur).
- Durée visée environ 20 min (19 à 21 min) ; sinon ajuster le script et régénérer (chaque génération Gemini consomme deux ou trois requêtes du quota gratuit : éviter les régénérations inutiles).
- La table de prononciation `SUB` ne sert qu'à Supertonic et Piper ; Gemini reçoit le texte brut.
- Enrichir la table de prononciation `SUB` de `outils/gen_audio.py` pour chaque nouveau nom anglais (ordre : expressions longues avant les mots courts).

## 5. Publication
- Ajouter à `episodes.json` : `{"num": N, "titre": "Épisode N : <titre>", "description": "<2 à 3 phrases avec les outils et leurs verdicts>", "date": "<AAAA-MM-JJ>T17:00:00-05:00", "fichier": "productivia-NNN.mp3", "sources": [{"titre": "...", "url": "..."}]}` (-04:00 en heure d'été). Les sources (officielles en priorité) apparaissent dans la description de l'épisode.
- Mettre à jour `outils-traites.md`.
- `python3 outils/build_feed.py . https://inukshukkanata-collab.github.io/coffre-fort-podcast/productivia`
  (régénère aussi les pages de partage `index.html` et `e/NNN.html` : les ajouter au commit avec `git add -A`).
- Commit (« Productiv'IA, épisode N : <titre> ») et push sur `main`. GitHub Pages publie en une à deux minutes. Vérifier que le MP3 et le flux répondent HTTP 200.

## 6. E-mail
- Gmail `send_message` à inukshuk.kanata@gmail.com uniquement.
- Objet : `Productiv'IA, épisode N : <titre>`
- Corps en texte brut : une phrase d'intro avec la durée et le nombre d'outils, le lien direct
  `https://inukshukkanata-collab.github.io/coffre-fort-podcast/productivia/episodes/productivia-NNN.mp3`,
  puis une ligne « Partager cet épisode : https://inukshukkanata-collab.github.io/coffre-fort-podcast/productivia/e/NNN.html »
  (page avec lecteur et boutons de partage ; la page de l'émission permet d'en partager plusieurs à la fois),
  « Au programme » avec un tiret par outil (nom, éditeur, verdict), puis les sources principales.
- Pas de pièce jointe (refusées dans cet environnement) : envoyer le lien.
