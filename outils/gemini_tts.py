"""Synthèse d'un dialogue à deux voix avec Gemini TTS (Google AI Studio, offre gratuite).

Partagé par Coffre-Fort et Productiv'IA. Aucune clé dans ce fichier ni dans le dépôt :
- soit la clé est enregistrée comme secret réseau de l'environnement cloud
  (hôte generativelanguage.googleapis.com, en-tête x-goog-api-key) et le proxy l'ajoute ;
- soit les variables d'environnement GEMINI_API_KEY (et éventuellement GEMINI_API_KEY_2, une seconde clé
  d'un autre projet Google pour doubler le quota gratuit) sont définies dans l'environnement cloud.
Ordre d'essai : modèle 3.8 avec chaque clé tour à tour, puis modèle 3.1 avec chaque clé.
GEMINI_TTS_MODELS=gemini-3.8-flash-tts limite au seul modèle 3.8 (aucun repli sur 3.1).

synthesize(chunks, voices) -> liste de tableaux numpy mono float32 à 44,1 kHz, un par bloc.
  chunks : liste de blocs, chaque bloc = liste de (locuteur, texte), locuteur tel que dans `voices`.
  voices : {locuteur: nom de voix Gemini}, deux locuteurs exactement.
Lève GeminiError en cas d'échec : l'appelant bascule alors sur son moteur de repli.
"""
import base64, json, os, subprocess, time, unicodedata, urllib.error, urllib.request

import numpy as np

API = 'https://generativelanguage.googleapis.com/v1beta/models/{}:generateContent'
# Offre gratuite : 10 requêtes par jour et par modèle (constaté le 30 novembre 2026), quota remis à zéro
# vers 3 h, heure de l'Est. Blocs de 1 500 mots : deux requêtes par épisode, quatre par jour pour les deux émissions.
MODELS = [m for m in os.environ.get('GEMINI_TTS_MODELS', 'gemini-3.8-flash-tts,gemini-3.1-flash-tts-preview').split(',') if m]
SR = 44100


class GeminiError(RuntimeError):
    pass


def _ascii(name):
    return unicodedata.normalize('NFKD', name).encode('ascii', 'ignore').decode().capitalize()


def _body(model, lines, voices):
    cfg = {'multiSpeakerVoiceConfig': {'speakerVoiceConfigs': [
        {'speaker': _ascii(s), 'voiceConfig': {'prebuiltVoiceConfig': {'voiceName': v}}} for s, v in voices.items()]}}
    # Température : 1.0 par défaut ; GEMINI_TTS_TEMPERATURE la baisse pour un timbre plus stable (Productiv'IA).
    gen = {'responseModalities': ['AUDIO'], 'temperature': float(os.environ.get('GEMINI_TTS_TEMPERATURE', '1.0')), 'speechConfig': cfg}
    if os.environ.get('GEMINI_TTS_LANG'):
        # Langue imposée (ex. fr-FR pour Productiv'IA : français de France uniquement). Sans la variable, rien ne change.
        cfg['languageCode'] = os.environ['GEMINI_TTS_LANG']
    if model.startswith('gemini-3.8'):
        # Format récent : une partie par réplique, avec le locuteur en métadonnée.
        parts = [{'text': t, 'speechMetadata': {'speaker': _ascii(s)}} for s, t in lines]
    else:
        # Format précédent : le dialogue complet dans un seul texte « Nom: réplique ».
        parts = [{'text': 'Lis cette conversation de podcast en français, avec deux animateurs complices, '
                          'naturels et chaleureux.\n\n' + '\n'.join(f'{_ascii(s)}: {t}' for s, t in lines)}]
    return {'contents': [{'role': 'user', 'parts': parts}], 'generationConfig': gen}


def _keys():
    """Toutes les clés disponibles, dans l'ordre : GEMINI_API_KEY, GEMINI_API_KEY_2, _3, _4…
    (les noms sans le G initial, EMINI_API_KEY_N, sont aussi acceptés). Sans aucune variable, une seule
    « clé » vide : le secret réseau de l'environnement ajoute alors l'en-tête."""
    import re
    found = {}
    for name, val in os.environ.items():
        m = re.fullmatch(r'G?EMINI_API_KEY(?:_(\d+))?', name)
        if m and val.strip():
            found.setdefault(int(m.group(1) or 1), val.strip())
    ks = []
    for _, v in sorted(found.items()):
        if v not in ks:
            ks.append(v)
    return ks or ['']


def _call(model, lines, voices, key=''):
    headers = {'Content-Type': 'application/json'}
    if key:
        headers['x-goog-api-key'] = key
    req = urllib.request.Request(API.format(model), data=json.dumps(_body(model, lines, voices)).encode(),
                                 headers=headers)
    try:
        d = json.load(urllib.request.urlopen(req, timeout=300))
    except urllib.error.HTTPError as e:
        raise GeminiError(f'{model}: HTTP {e.code} {e.read()[:1500].decode(errors="replace")}') from None
    except Exception as e:
        raise GeminiError(f'{model}: {e!r}') from None
    try:
        parts = d['candidates'][0]['content']['parts']
        data = b''.join(base64.b64decode(p['inlineData']['data']) for p in parts if 'inlineData' in p)
        mime = next(p['inlineData']['mimeType'] for p in parts if 'inlineData' in p)
    except (KeyError, IndexError, StopIteration):
        raise GeminiError(f'{model}: réponse sans audio ({str(d)[:300]})') from None
    fmt = ['-f', 's16le', '-ar', '24000', '-ac', '1'] if 'l16' in mime or 'pcm' in mime else []
    pcm = subprocess.run(['ffmpeg', '-loglevel', 'error', *fmt, '-i', '-', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-'],
                         input=data, check=True, capture_output=True).stdout
    w = np.frombuffer(pcm, dtype=np.float32).copy()
    words = sum(len(t.split()) for _, t in lines)
    dur = len(w) / SR
    # Garde-fou contre un audio tronqué ou qui déraille : débit plausible entre 1,8 et 4,5 mots/s.
    if dur == 0 or not 1.8 <= words / dur <= 4.5:
        raise GeminiError(f'{model}: durée suspecte ({dur:.0f} s pour {words} mots)')
    return w


def synthesize(chunks, voices, log=print):
    if len(voices) != 2:
        raise GeminiError('il faut exactement deux locuteurs')
    errors = []
    keys = _keys()
    combos = [(m, k, n + 1) for m in MODELS for n, k in enumerate(keys)]
    done = {}                                    # blocs déjà réussis par modèle (une autre clé, même rendu)
    for model, key, kn in combos:
        out = done.setdefault(model, [])
        try:
            for i, lines in enumerate(chunks):
                if i < len(out):
                    continue
                for attempt in range(2):
                    try:
                        t0 = time.time()
                        out.append(_call(model, lines, voices, key))
                        log(f'Gemini {model} (clé {kn}) : bloc {i + 1}/{len(chunks)} en {time.time() - t0:.0f} s')
                        break
                    except GeminiError as e:
                        if 'HTTP 429' in str(e) and 'PerDay' not in str(e) and attempt == 0:   # limite par minute : on patiente une fois
                            log('Gemini : quota par minute atteint, nouvel essai dans 65 s')
                            time.sleep(65)
                            continue
                        if 'HTTP 5' in str(e) and attempt == 0:
                            time.sleep(10)
                            continue
                        raise
            return out
        except GeminiError as e:
            errors.append(f'clé {kn} : {e}')
            log(f'AVERTISSEMENT (clé {kn}) : {str(e)[:300]}')
            # Clé refusée ou quota du jour épuisé : on passe à la clé suivante, puis au modèle suivant.
    raise GeminiError(' | '.join(errors))


def split(sections, max_words=1500):
    """Regroupe des sections consécutives en blocs d'au plus max_words mots (une section n'est jamais coupée,
    sauf si elle dépasse seule la limite)."""
    chunks, cur, n = [], [], 0
    for sec in sections:
        w = sum(len(t.split()) for _, t in sec)
        if cur and n + w > max_words:
            chunks.append(cur); cur, n = [], 0
        if w > max_words:
            half = len(sec) // 2
            chunks.extend([sec[:half], sec[half:]])
            continue
        cur += sec; n += w
    if cur:
        chunks.append(cur)
    return chunks
