# Coffre-Fort

Flux RSS du podcast : https://inukshukkanata-collab.github.io/coffre-fort-podcast/feed.xml

- `episodes/` : les MP3
- `scripts/` : les textes des épisodes
- `outils/` : génération audio (Supertonic 3, repli Piper) et du flux

## Productiv'IA (deuxième émission)

Flux RSS : https://inukshukkanata-collab.github.io/coffre-fort-podcast/productivia/feed.xml
Tout est dans `productivia/` (guide : `productivia/PRODUCTION.md`).

## Deal'IA (troisième émission)

Flux RSS : https://inukshukkanata-collab.github.io/coffre-fort-podcast/dealia/feed.xml
Tout est dans `dealia/` (guide : `dealia/PRODUCTION.md`).

## Derrière l'écran (quatrième émission, pour ados)

Flux RSS privé : https://inukshukkanata-collab.github.io/coffre-fort-podcast/derriere-lecran/feed.xml
Tout est dans `derriere-lecran/` (guide : `derriere-lecran/PRODUCTION.md`).

## Local'IA (cinquième émission)

Flux RSS : https://inukshukkanata-collab.github.io/coffre-fort-podcast/localia/feed.xml
Construire son assistant IA 100 % local sur Mac. Tout est dans `localia/` (guide : `localia/PRODUCTION.md`).

## Purge des anciens épisodes

`outils/purge.py` : une tâche planifiée quotidienne demande à l'auditeur, épisode par épisode, s'il veut supprimer ceux diffusés il y a 5 jours ou plus. Sur son accord, le MP3 et la page de partage sont retirés ; l'entrée reste dans `episodes.json` avec `"supprime"` (numérotation préservée) et `build_feed.py` l'ignore.
