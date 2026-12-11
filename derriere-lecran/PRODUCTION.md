# Guide de production de Derrière l'écran

Quatrième émission du dépôt (dossier `derriere-lecran/`), distincte de Coffre-Fort, Productiv'IA et Deal'IA. Émission de prévention sur les réseaux sociaux pour des ados de 14 à 17 ans (les enfants de l'auditeur, 14 et 16 ans). **Aucune cadence définie** : un épisode seulement à la demande de l'auditeur (épisode 1 le 5 décembre 2026). Aucune tâche planifiée.
Flux privé : https://inukshukkanata-collab.github.io/coffre-fort-podcast/derriere-lecran/feed.xml (itunes:block). **Ne jamais le soumettre à Apple Podcasts Connect ni à un annuaire** : s'abonner seulement par URL.

## Ligne éditoriale
- Deux personnages fixes : INES (médecin et chercheuse : neurosciences, sociologie, plateformes) et THEO (16 ans, défend sincèrement son usage, drôle, a raison quand il a raison). Ton grand frère / grande sœur, jamais de sermon ni de culpabilisation. On dit à l'antenne que ce sont des personnages et que tout ce qu'ils citent est réel.
- **Preuves non négociables** : chaque affirmation factuelle a une source vérifiable (étude évaluée par les pairs, rapport officiel, document interne rendu public, décision de justice, déclaration publique datée), lue sur la source elle-même ou un compte rendu fiable. Aucune statistique sans source. À l'oral, on dit clairement ce qui est prouvé, probable, débattu, allégué (procès en cours) ou anecdotique. On donne la réponse de l'entreprise quand elle existe.
- Toujours présenter le débat scientifique honnêtement (Orben et Przybylski, Odgers, contre Haidt ; corrélation contre causalité ; expériences).
- Contexte canadien de l'auditeur : préciser quand une protection ne s'applique qu'aux États-Unis ; ressources canadiennes (Cyberaide.ca).
- Structure : accroche vécue, 3 ou 4 blocs « argument de l'ado puis réponse », un test en direct, un plan d'action concret, un défi de la semaine.
- Fiche des sources : `sources/episode-NNN.md` (étiquette pour chaque fait). Thèmes à venir possibles : TikTok, Snapchat, YouTube Shorts, jeux vidéo et microtransactions, sextorsion, IA compagnons, sommeil.

## Script
`scripts/episode-NNN.md`, une réplique par ligne `INES: ...` ou `THEO: ...`, sections `## Titre`. Environ 3 600 à 3 750 mots de répliques pour 20 minutes : `grep -E "^(INES|THEO):" scripts/episode-NNN.md | wc -w`. Écrire pour l'oreille : nombres et dates en toutes lettres, sigles espacés, pas d'URL.

## Audio (Gemini 3.8 uniquement)
```
cd <dépôt>/derriere-lecran
TTS_ENGINE=gemini GEMINI_TTS_MODELS=gemini-3.8-flash-tts python3 outils/gen_audio.py scripts/episode-NNN.md episodes/derriere-lecran-NNN.mp3 "Derrière l'écran, épisode N : <titre>" N
```
Voix fixes : INES = Gacrux, THEO = Fenrir, fr-FR, via `../outils/gemini_tts.py`. Quota partagé avec les autres émissions (trois requêtes par épisode). Habillage musical propre (`outils/musique.py`, mi mineur). Pochette : `outils/cover.py`.

## Publication
Ajouter l'épisode à `episodes.json`, puis `python3 outils/build_feed.py . https://inukshukkanata-collab.github.io/coffre-fort-podcast/derriere-lecran` (régénère `feed.xml`, `index.html`, `e/NNN.html`). Commit et push sur `main`. Ne jamais réutiliser un nom de MP3.

## Courriel
Gmail à inukshuk.kanata@gmail.com uniquement. Objet `Derrière l'écran, épisode N : <titre>`. Corps : intro avec la durée, lien MP3, page de partage, adresse du flux, au programme, lien vers la fiche des sources et sources principales.
