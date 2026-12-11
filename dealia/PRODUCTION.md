# Guide de production d'un épisode de Deal'IA

Troisième émission du dépôt (dossier `dealia/`), distincte de Coffre-Fort et de Productiv'IA, qui fonctionne sur le même principe que Productiv'IA. Exécutée chaque jour par une tâche planifiée : un épisode par jour, publié vers 6 h, heure de l'Est.
Flux : https://inukshukkanata-collab.github.io/coffre-fort-podcast/dealia/feed.xml
Page de l'émission : https://inukshukkanata-collab.github.io/coffre-fort-podcast/dealia/

Émission créée le 3 décembre 2026 à la demande de l'auditeur. Nom « Deal'IA » adopté tel que proposé.

## 0. Ligne éditoriale (consignes de l'auditeur du 3 décembre 2026, à respecter strictement)

### Format
- Un épisode d'**environ 20 minutes** par jour (19 à 21 min), publié vers **6 h, heure de l'Est**, envoyé par courriel et mis dans le flux Apple Podcasts.
- Deux animateurs fixes : **JULIEN** et **CLAIRE**. **Seulement des voix Gemini 3.8, en français de France** (fr-FR) : JULIEN = **Orus**, CLAIRE = **Sulafat**. Les mêmes voix tout au long de l'épisode et d'un épisode à l'autre ; ne jamais les changer.
- Texte **écrit pour l'oreille**.

### Public visé (au Canada uniquement)
- Investisseur en capital-investissement (private equity).
- Banquier d'affaires spécialisé en rachats d'entreprises du lower mid market (PME avec un BAIIA inférieur à 5 M$).
- Administrateur de PME du lower mid market.
- PDG d'une PME du lower mid market.

### Contenu
- **Jusqu'à 5 nouveaux outils ou fonctionnalités d'IA**, sortis dans les **6 derniers mois** au moment de la production (date de lancement annoncée), avec **au moins un cas d'usage concret pour l'un de ces quatre rôles**. On en présente moins plutôt que de remplir.
- **Priorité à Claude Pro et à Copilot dans Microsoft 365 Premium grand public**, en vérifiant sur une source officielle que la fonction est bien incluse dans l'offre (Pro pour Claude ; Premium grand public pour Microsoft, à ne pas confondre avec les licences professionnelles Microsoft 365 Copilot). Si l'inclusion n'est pas écrite noir sur blanc, le dire (incertitude).
- **Gemini, ChatGPT, Perplexity, Kimi, DeepSeek et les outils spécialisés du métier** (salles de données virtuelles, vérification diligente, modélisation, CRM de deal flow) sont inclus **seulement si leur nouveauté n'a pas d'équivalent dans Claude Pro ou Copilot 365 Premium, ou si elle y est supérieure** (le dire à l'antenne et le justifier dans la fiche).
- **Le cœur de l'émission, ce sont les cas pratiques** : le rôle concerné, la situation, la demande exacte formulée à l'outil, le résultat, la vérification, le piège et l'avant / après, plus un **« pas à pas pour essayer ce soir »** par élément.
- **Tout le cycle est couvert** : recherche de cibles et deal sourcing, analyse de mémorandums d'information, modélisation LBO et évaluation, vérification diligente financière, juridique et fiscale, analyse de contrats et de baux, rédaction de lettres d'intention, préparation des conseils d'administration, suivi des KPI et tableaux de bord de portefeuille, plan des 100 jours, relations avec les prêteurs, gouvernance, succession et sortie. Varier les rôles et les étapes d'un épisode à l'autre.
- **Ancrage canadien** : fiscalité, réglementation (Loi 25 au Québec, LPRPDE), financement (BDC, banques à charte), réalités des PME familiales et des transferts d'entreprise. Exemples situés dans différentes provinces. Ne citer une règle que si elle a été lue sur une source officielle ; sinon rester général.

### Rigueur
- **Sources officielles d'abord** (annonces des éditeurs, centres d'aide, notes de version, pages tarifaires, pages sécurité et confidentialité). La presse ne sert qu'à **repérer**. La **date de lancement** est toujours donnée, ainsi que la **disponibilité au Canada** et le **prix en dollars canadiens** quand une page officielle canadienne le donne (sinon : « Prix en dollars canadiens non vérifié au moment de l'enregistrement », et citer le prix officiel avec sa devise).
- **Aucun prix, aucune actualité ni aucun chiffre inventé. Aucune hallucination permise.** Ce qui n'a pas été lu sur une source n'est pas dit. Sécurité non publique : « Information de sécurité non trouvée dans les sources publiques consultées. »
- **On ne reprend pas un outil déjà présenté sans nouveauté réelle** (vérifier `outils-traites.md`).
- **Étiquetage** de chaque information dans la fiche écrite : fait vérifié (FV), déclaration de l'éditeur (DÉ), résultat indépendant (RI), calcul (CA), hypothèse (HY), incertitude (IN), non trouvé (NT). À l'oral, pas besoin de dire les étiquettes, mais ne jamais présenter une déclaration, une hypothèse ou une incertitude comme un fait (les gains de temps des « avant / après » sont des hypothèses et doivent être dits comme telles).
- **Chaque élément a une fiche écrite de 25 critères** et reçoit un **verdict : À tester, À surveiller ou Pas prioritaire**.
- **Confidentialité** rappelée à l'antenne : aucune donnée de transaction réelle ou de client dans les outils grand public (ententes de confidentialité, mandats) ; anonymiser ; signaler quand une offre entreprise est nécessaire.
- **Jamais de conseil financier, juridique ou fiscal personnalisé.**

## 1. Numéro et continuité
- N = (plus grand `num` dans `episodes.json`) + 1 (1 si la liste est vide). Si un épisode porte déjà la date du jour en heure de l'Est (`TZ=America/Toronto date +%F`, comparée aux dix premiers caractères du champ `date`), ne rien faire. Le champ `date` s'écrit avec le décalage de l'heure de l'Est (-05:00, ou -04:00 en heure d'été).
- Lire `outils-traites.md` (pas de répétition ; revérifier les « À surveiller » ; pistes) et le script précédent pour le ton.

## 2. Veille (avant d'écrire)
- Commencer par les notes de version officielles de Claude (support.claude.com, article « Release notes ») et les nouveautés de Copilot dans Excel, Word, PowerPoint, Outlook et l'application Copilot pour les abonnements grand public (centre d'aide Microsoft, blogue Microsoft 365, page canadienne de comparaison des offres), sur 6 mois ; puis recherches web en mode « extended » : annonces IA récentes des grands éditeurs et des outils spécialisés (capital-investissement, fusions et acquisitions, vérification diligente, gouvernance, finance de PME), en ne retenant hors Claude et Copilot que ce qui n'a pas d'équivalent.
- Lire les pages officielles avec l'agent `web-fetch` (plusieurs URL par agent ; demander des citations courtes, les dates exactes, et ce qui est absent). Ne jamais deviner une URL.
- Écarter : fonctions réservées aux entreprises **quand on les présenterait comme grand public** (on peut les citer dans « ce qu'on a écarté » ou comme outil spécialisé, en le disant), rumeurs, levées de fonds, modèles sans usage concret, mises à jour mineures, fonctions non disponibles au Canada.
- Fiche des 25 critères par élément dans `sources/episode-NNN.md` (modèle : `sources/episode-001.md`) : nom et éditeur ; nouveauté exacte ; date de lancement ; problème résolu ; rôles visés ; cas concrets ; avant / après ; maturité ; disponibilité au Canada ; plateformes ; intégrations ; prix (CAD si officiel) ; essai ; limites ou quotas ; sécurité ; confidentialité ; entraînement sur les données ; stockage ; conformité (Loi 25, LPRPDE si documenté) ; limites techniques ; limites opérationnelles ; risques ; apprentissage ; intérêt ; verdict. Chaque ligne porte son étiquette. Lister aussi les candidats écartés et pourquoi.

## 3. Script : `scripts/episode-NNN.md`
- Français, deux animateurs : JULIEN et CLAIRE. Une réplique par ligne : `JULIEN: texte` ou `CLAIRE: texte`. Sections `## Titre` (virgule musicale entre sections).
- Structure : ouverture (rappel bref de la méthode, programme du jour) ; pour chaque élément : ce que c'est, date, offre, disponibilité et prix au Canada, un ou deux cas pratiques complets (rôle, situation, demande exacte, résultat, vérification, piège, avant / après), pas à pas pour ce soir, limites et confidentialité en bref, verdict ; « ce qu'on a écarté » ; conclusion avec récapitulatif des verdicts.
- **3 500 à 3 650 mots de répliques** : environ 20 min avec Gemini (épisode 1 : 3 536 mots). `grep -E "^(JULIEN|CLAIRE):" scripts/episode-NNN.md | wc -w`
- Écrire pour l'oreille : pas de listes, pas d'URL, pas de symboles ; sigles espacés (« P M E », « B A I I A », « P D G ») ; dates, montants et pourcentages en toutes lettres ; devise toujours précisée.

## 4. Audio (voix Gemini 3.8 uniquement)
```
cd <dépôt>/dealia
TTS_ENGINE=gemini GEMINI_TTS_MODELS=gemini-3.8-flash-tts python3 outils/gen_audio.py scripts/episode-NNN.md episodes/dealia-NNN.mp3 "Deal'IA, épisode N : <titre>" N
ffprobe -v error -show_entries format=duration -of default=nw=1 episodes/dealia-NNN.mp3
```
- Règle stricte : uniquement les voix Gemini 3.8 de l'émission (JULIEN = Orus, CLAIRE = Sulafat), langue fr-FR, via le module partagé `../outils/gemini_tts.py`. Aucun repli (ni Gemini 3.1, ni Supertonic, ni Piper). La dernière ligne affichée doit être `moteur : gemini`. Si toutes les clés sont épuisées : ne pas publier et le signaler.
- Les clés (GEMINI_API_KEY, GEMINI_API_KEY_2, …) tournent automatiquement ; ne jamais afficher ni écrire une clé. Quota partagé avec Coffre-Fort et Productiv'IA : éviter les régénérations inutiles.
- Durée visée 19 à 21 min ; sinon ajuster le script et régénérer une fois au plus. Habillage musical propre à l'émission (`outils/musique.py`, la mineur).

## 5. Publication
- Ajouter à `episodes.json` : `{"num": N, "titre": "Épisode N : <titre>", "description": "<2 à 3 phrases avec les éléments, les rôles visés et les verdicts>", "date": "<AAAA-MM-JJ>T06:00:00-05:00", "fichier": "dealia-NNN.mp3", "sources": [{"titre": "...", "url": "..."}]}` (heure réelle de publication ; -04:00 en heure d'été).
- Mettre à jour `outils-traites.md`.
- `python3 outils/build_feed.py . https://inukshukkanata-collab.github.io/coffre-fort-podcast/dealia` (régénère aussi `index.html` et `e/NNN.html` : `git add -A dealia`). GUID : `dealia-NNN`.
- Commit (« Deal'IA, épisode N : <titre> ») et push sur `main` (`git pull --rebase origin main` avant ; les deux autres émissions poussent aussi sur main). Vérifier que le MP3 et le flux répondent HTTP 200 après une à deux minutes.

## 6. Courriel
- Gmail `send_message` à inukshuk.kanata@gmail.com uniquement.
- Objet : `Deal'IA, épisode N : <titre>`
- Corps en texte brut : une phrase d'intro avec la durée et ce qu'on découvre, le lien direct
  `https://inukshukkanata-collab.github.io/coffre-fort-podcast/dealia/episodes/dealia-NNN.mp3`,
  la ligne « Partager cet épisode : https://inukshukkanata-collab.github.io/coffre-fort-podcast/dealia/e/NNN.html »,
  « Au programme » avec un tiret par élément (nom, éditeur, rôles visés, verdict), puis les sources principales.
- Pas de pièce jointe : envoyer le lien.
