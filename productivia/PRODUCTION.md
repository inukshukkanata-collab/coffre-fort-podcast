# Guide de production d'un épisode de Productiv'IA

Émission distincte de Coffre-Fort, dans le même dépôt (dossier `productivia/`). Exécutée chaque jour par une tâche planifiée (un épisode par jour, publié tôt le matin, heure de l'Est).
Flux : https://inukshukkanata-collab.github.io/coffre-fort-podcast/productivia/feed.xml

## 0. Ligne éditoriale (consignes de l'auditeur du 2 décembre 2026, à respecter strictement)
L'émission a été relancée à zéro le 2 décembre 2026 : tous les anciens épisodes ont été effacés et la numérotation repart à 1. Ces consignes remplacent toutes les précédentes.

- **Jusqu'à 5 nouveaux outils ou fonctionnalités d'IA pour la productivité personnelle.** On en présente moins plutôt que de remplir. Recherche d'antériorité : une nouveauté doit avoir été lancée dans les **6 mois** précédant la génération de l'épisode, avec sa date de lancement annoncée.
- **Priorité à Claude (offre Pro) et à Copilot dans Microsoft 365 Premium grand public.** Vérifier sur une source officielle que la fonction est bien incluse dans ces offres (Pro pour Claude ; Premium grand public pour Microsoft, à ne pas confondre avec les licences professionnelles Microsoft 365 Copilot) ; sinon le dire (incertitude). Gemini, ChatGPT, Kimi, DeepSeek, etc. ne sont pas exclus, mais en dehors des nouveautés de Claude Pro et de Copilot Premium, **n'inclure que ce qui n'a pas d'équivalent dans Claude Pro ou Copilot Premium** (le dire à l'antenne et le justifier dans la fiche).
- **Chaque épisode fait découvrir une fonctionnalité de Claude Pro et une fonctionnalité de Copilot dans Microsoft 365 Premium**, chacune avec ses cas d'usage.
- **Le cœur de l'émission, ce sont les cas pratiques** : au moins **deux par fonctionnalité**, chacun avec la situation, la demande exacte formulée à l'outil, le résultat, la vérification à faire, le piège à éviter et l'avant / après ; plus un **« pas à pas pour essayer ce soir »** par fonctionnalité.
- **Toute la productivité est couverte** : courriel, agenda, documents, réunions, recherche, paperasse, **finances personnelles** (pleinement dans le champ), organisation, apprentissage, projets personnels, etc. Pour un cas financier, rappeler qu'il ne s'agit pas d'un conseil financier personnalisé.
- **Sources officielles avant tout** (annonces des éditeurs, documentation et centres d'aide, notes de version, pages tarifaires, pages sécurité et confidentialité). La presse ne sert qu'à **repérer** : chaque fait cité est confirmé sur une source officielle, sinon il n'est pas dit (ou présenté comme incertitude). **Jamais de prix inventé ni d'actualité inventée.** Si un prix n'est pas vérifiable : « Prix non vérifié au moment de l'enregistrement ».
- **Pas de répétition des outils ou fonctionnalités déjà traités** (vérifier `outils-traites.md`).
- **Canada seulement** : toujours préciser la disponibilité au Canada et les prix en **dollars canadiens** quand une page officielle canadienne les donne (sinon le dire, et citer le prix officiel avec sa devise). La France n'est plus mentionnée.
- **Étiquetage** de chaque information dans la fiche écrite : fait vérifié, déclaration de l'éditeur, résultat indépendant, calcul, hypothèse, incertitude. À l'oral, il n'est pas nécessaire de dire les étiquettes : on parle naturellement, mais sans jamais présenter une déclaration de l'éditeur, une hypothèse ou une incertitude comme un fait.
- **Chaque élément a une fiche écrite de 25 critères** (prix, confidentialité, sécurité, limites…) et reçoit un **verdict : À tester, À surveiller ou Pas prioritaire**.
- **Aucune hallucination permise.** Ce qui n'a pas été lu sur une source n'est pas dit. Sécurité non publique : « Information de sécurité non trouvée dans les sources publiques consultées. »
- Durée : **environ 20 minutes** (19 à 21 min).

## 1. Numéro et continuité
- N = (plus grand `num` dans `episodes.json`) + 1 (1 si la liste est vide). Si un épisode porte déjà la date du jour en heure de l'Est (`TZ=America/Toronto date +%F`, comparée aux dix premiers caractères du champ `date` de `episodes.json`), ne rien faire. Le champ `date` s'écrit toujours avec la date et le décalage de l'heure de l'Est (-05:00 ou -04:00).
- Lire `outils-traites.md` (ne pas répéter un outil ou une fonctionnalité ; revérifier les « À surveiller ») et le script précédent pour le ton.

## 2. Veille (avant d'écrire)
- Commencer par les notes de version officielles de Claude (support.claude.com, article « Release notes ») et les nouveautés de Copilot grand public / Microsoft 365 Premium (blogue Microsoft Copilot, page Premium canadienne, centre d'aide Microsoft), sur 6 mois ; puis recherches web en mode « extended » : annonces IA des dernières 24 h et 7 jours, et notes de version des grands éditeurs (OpenAI, Google / Gemini, Moonshot / Kimi, DeepSeek, Apple, Notion, Perplexity, etc.), en ne retenant hors Claude et Copilot que ce qui n'a pas d'équivalent dans ces deux offres.
- Lire les pages officielles avec l'agent `web-fetch` (plusieurs URL par agent, demander des citations courtes, les dates exactes, et de signaler ce qui est absent). Ne jamais deviner une URL : seulement celles trouvées par la recherche.
- Écarter : fonctions réservées aux entreprises (Team, Enterprise, licences Microsoft 365 Copilot), outils pour développeurs purs, levées de fonds, rumeurs, modèles sans usage concret, mises à jour mineures.
- Pour chaque élément retenu, remplir la fiche des 25 critères dans `sources/episode-NNN.md` (modèle : `sources/episode-001.md`) : nom et éditeur ; nouveauté exacte ; date de lancement ; problème résolu ; cible ; cas concrets ; avant / après ; maturité ; disponibilité au Canada ; Mac / Windows / Web / mobile ; intégrations ; prix (CAD si officiel) ; essai ; limites gratuites ou quotas ; sécurité ; confidentialité ; entraînement sur les données ; stockage ; conformité ; limites techniques ; limites opérationnelles ; risques ; apprentissage ; intérêt ; verdict. Chaque ligne porte son étiquette (FV fait vérifié, DÉ déclaration de l'éditeur, RI résultat indépendant, CA calcul, HY hypothèse, IN incertitude, NT non trouvé). Lister aussi les candidats écartés et pourquoi.

## 3. Script : `scripts/episode-NNN.md`
- Français, deux animateurs : ANTOINE et CAMILLE. Une réplique par ligne : `ANTOINE: texte` ou `CAMILLE: texte`. Sections `## Titre` (virgule musicale entre sections).
- Structure : ouverture (la méthode en deux phrases, ce qu'on découvre aujourd'hui et pourquoi) ; la fonctionnalité de Claude Pro (ce que c'est, date, disponibilité et prix au Canada, au moins deux cas pratiques complets, pas à pas pour ce soir, limites et confidentialité en bref, verdict) ; la fonctionnalité de Copilot dans Microsoft 365 Premium (même plan) ; éventuellement un à trois autres éléments sans équivalent ; conclusion avec récapitulatif des verdicts.
- 3 700 à 3 900 mots de répliques : environ 20 min avec Gemini. `grep -E "^(ANTOINE|CAMILLE):" scripts/episode-NNN.md | wc -w`
- Écrire pour l'oreille : pas de listes, pas d'URL, pas de symboles ; sigles espacés (« M C P », « C S V ») ; dates et prix en toutes lettres ; devise toujours précisée.

## 4. Audio (voix Gemini 3.8 uniquement)
```
cd <dépôt>/productivia
TTS_ENGINE=gemini GEMINI_TTS_MODELS=gemini-3.8-flash-tts python3 outils/gen_audio.py scripts/episode-NNN.md episodes/productivia-NNN.mp3 "Productiv'IA, épisode N : <titre>" N
ffprobe -v error -show_entries format=duration -of default=nw=1 episodes/productivia-NNN.mp3
```
- Règle stricte de l'auditeur : uniquement les voix Gemini 3.8 de l'émission (ANTOINE = Puck, CAMILLE = Kore), via le module partagé `../outils/gemini_tts.py`. Aucun repli (ni Gemini 3.1, ni Supertonic, ni Piper). La dernière ligne affichée doit être `moteur : gemini`. Si toutes les clés sont épuisées : ne pas publier et le signaler.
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
