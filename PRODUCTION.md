# Guide de production d'un épisode de Coffre-Fort

Exécuté chaque jour vers 16 h 30 (heure de l'Est) par une tâche planifiée, pour un envoi vers 17 h. Tout se fait dans ce dépôt.

## 1. Choisir l'épisode
- Numéro N = (plus grand `num` dans `episodes.json`) + 1.
- Sujet : ligne N de `plan-serie.md` (au-delà, voir la consigne en tête de ce fichier).
- Lire le script précédent (`scripts/episode-<N-1>.md`, 3 chiffres) pour la continuité et le ton.

## 2. Écrire le script : `scripts/episode-NNN.md`
- Français, deux animateurs : THOMAS et ÉLISE. Une réplique par ligne au format `THOMAS: texte` ou `ÉLISE: texte`.
- Sections avec `## Titre` (une pause est insérée entre sections).
- 2 500 à 2 700 mots de répliques (environ 15 minutes avec les voix Supertonic et le montage enrichi : l'épisode 4, 2 564 mots, dure 14 min 56 s). Vérifier avec : `grep -E "^(THOMAS|ÉLISE):" scripts/episode-NNN.md | wc -w`
- Structure : ouverture et rappel de l'épisode précédent ; 4 à 6 sections de fond, concrètes et exactes ; exemple concret ; conclusion avec résumé et annonce du sujet N+1.
- Principes à respecter : 100 % local sur Mac, aucune donnée ne sort, aucune connexion aux institutions financières ; IA locale et explicable ; pas de conseil financier personnalisé.
- Écrire pour l'oreille : pas de listes à puces, pas de symboles, pas d'URL ; écrire les sigles avec des espaces (« C S V ») et les nombres en toutes lettres quand c'est ambigu.

### Ton conversationnel (style « deux amis qui discutent », pas « deux lecteurs de fiches »)
- Répliques courtes : en général une à trois phrases. Jamais plus de quatre phrases d'affilée pour la même voix ; découper un développement long avec une relance de l'autre animateur.
- Au moins une réplique sur quatre est une réaction ou une relance très courte, sur sa propre ligne : « D'accord. », « Ah oui ? », « Attends, attends. », « Exactement. », « Hmm, pas sûr. », « Sérieusement ? », « Vas-y, explique. ».
- Les deux animateurs ne savent pas tout : l'un pose les questions que l'auditeur se pose, l'autre répond, et les rôles s'inversent d'une section à l'autre. Désaccords polis et nuances bienvenus (« Je ne suis pas complètement d'accord… »).
- Langue parlée : « bon », « alors », « en fait », « tu vois », « hein », « honnêtement », tutoiement entre animateurs, phrases qui se reprennent (« C'est… en fait, c'est plus simple que ça. »). Une à deux hésitations « euh » ou points de suspension par minute au maximum, jamais deux de suite.
- Exemples concrets et vivants (« Prends un truc tout bête : tu achètes dix actions. »), petites touches d'humour ou d'anecdote personnelle plausibles, sans inventer de faits techniques.
- Éviter le ton de manuel : pas de « Premièrement… Deuxièmement… » en série, pas d'annonces de plan à chaque section ; les transitions naissent de la conversation.
- Ponctuation utile à la voix : « ? » pour une vraie intonation de question, « … » pour une hésitation, « ! » avec parcimonie. Pas de parenthèses ni de tirets incises (la voix ne les rend pas).

## 3. Générer l'audio
Moteur : Supertonic 3 (open source, exécution locale sur CPU, voix fixes M1 pour Thomas et F1 pour Élise). Repli automatique sur Piper si Supertonic échoue : l'épisode part quand même.
Si la consigne de la tâche planifiée parle encore de « Piper via outils/gen_audio.py », elle désigne ce même script : suivre les commandes ci-dessous telles quelles et ne pas forcer `TTS_ENGINE=piper`.
```
pip install -q supertonic piper-tts
mkdir -p /tmp/tts && cd /tmp/tts
for v in fr_FR-siwis-medium fr_FR-tom-medium; do
  curl -sL -o $v.tar.bz2 https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/vits-piper-$v.tar.bz2 && tar xjf $v.tar.bz2
done
cd <dépôt>
VOICES_DIR=/tmp/tts python3 outils/gen_audio.py scripts/episode-NNN.md episodes/coffre-fort-NNN.mp3 "Coffre-Fort, épisode N : <titre>" N
ffprobe -v error -show_entries format=duration -of default=nw=1 episodes/coffre-fort-NNN.mp3
```
- Compter environ 4 à 5 minutes de génération pour 15 minutes d'audio (le modèle, environ 400 Mo, se télécharge depuis Hugging Face au premier lancement).
- La dernière ligne affichée indique le moteur utilisé (`moteur : supertonic` ou `moteur : piper`). Si c'est Piper, publier quand même et le signaler en une phrase dans le résumé final de l'exécution (pas dans l'e-mail).
- Montage automatique (rien à faire) : générique d'ouverture et de fin, courte virgule musicale à chaque `## Titre`, réactions courtes (quatre mots ou moins) qui chevauchent légèrement la réplique précédente, silences variés. D'où l'intérêt d'écrire de vraies réactions courtes sur leur propre ligne.
- Durée visée : 14 à 16 minutes. Si elle est en dehors, ajuster le script et régénérer (une seule fois au maximum, pour rester dans l'horaire).
- `outils/gen_audio.py` contient une table de prononciation (noms d'apps anglais) : l'enrichir si un nouveau nom anglais apparaît.

## 4. Publier dans le flux
- Ajouter à `episodes.json` : `{"num": N, "titre": "Épisode N : <titre>", "description": "<2 phrases>", "date": "<AAAA-MM-JJ>T17:00:00-05:00", "fichier": "coffre-fort-NNN.mp3"}` (utiliser -04:00 en heure d'été).
- `python3 outils/build_feed.py . https://inukshukkanata-collab.github.io/coffre-fort-podcast`
- Commit (« Épisode N : <titre> ») et push sur `main`. GitHub Pages publie en une à deux minutes.

## 5. Envoyer l'e-mail
- Gmail `send_message` à inukshuk.kanata@gmail.com.
- Objet : `Coffre-Fort, épisode N : <titre>`
- Corps en texte brut : une phrase d'intro avec la durée, le lien direct
  `https://inukshukkanata-collab.github.io/coffre-fort-podcast/episodes/coffre-fort-NNN.mp3`,
  « Au programme » en 4 à 6 tirets, et l'annonce de l'épisode suivant.
- Les pièces jointes par référence de fichier sont refusées dans cet environnement : envoyer le lien.
