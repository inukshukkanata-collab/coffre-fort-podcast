"""Génère le MP3 d'un épisode de Coffre-Fort à partir de son script.

Usage : python3 outils/gen_audio.py <script.md> <sortie.mp3> [titre] [numéro]

Moteur principal : Gemini TTS (Google AI Studio, offre gratuite, dialogue à deux voix expressif),
via outils/gemini_tts.py. Clé : secret réseau de l'environnement cloud, jamais dans le dépôt.
Repli automatique : Supertonic 3 (open source, CPU), puis Piper.
Variables d'environnement :
  TTS_ENGINE   auto (défaut) | gemini | supertonic | piper
  VOICES_DIR   dossier des voix Piper (défaut /tmp/tts), utilisé seulement en repli
  NO_MUSIC=1   désactive le générique (tests)

Montage : générique d'ouverture et de fin, virgule musicale entre les sections
(outils/musique.py, synthétisée, sans droits), réactions courtes qui chevauchent
légèrement la réplique précédente, silences variés, voix légèrement spatialisées.
"""
import os, re, shutil, subprocess, sys, wave, zlib

import numpy as np

script, out = sys.argv[1], sys.argv[2]
title = sys.argv[3] if len(sys.argv) > 3 else 'Coffre-Fort'
track = sys.argv[4] if len(sys.argv) > 4 else '1'
ENGINE = os.environ.get('TTS_ENGINE', 'auto')
VD = os.environ.get('VOICES_DIR', '/tmp/tts')

# Voix fixes : ne pas changer d'un épisode à l'autre.
GEMINI_VOICES = {'THOMAS': 'Charon', 'ÉLISE': 'Aoede'}
SUPERTONIC_VOICES = {'THOMAS': 'M1', 'ÉLISE': 'F1'}
SUPERTONIC_SPEED = {'THOMAS': 1.06, 'ÉLISE': 1.09}
PIPER_VOICES = {'THOMAS': VD + '/vits-piper-fr_FR-tom-medium/fr_FR-tom-medium.onnx',
                'ÉLISE': VD + '/vits-piper-fr_FR-siwis-medium/fr_FR-siwis-medium.onnx'}

# Prononciation des noms anglais (orthographe « à la française »).
SUB = [('Finary', 'Finari'), ('Kubera', 'Koubéra'), ('getquin', 'guette-kouine'),
       ('Sharesight', 'Chère-saïte'), ('Portfolio Performance', 'Portfolio Perforemance'),
       ('Ghostfolio', 'Gostfolio'), ('Banktivity', 'Banque-tivité'), ('Wealthica', 'Ouelthica'),
       ('ProjectionLab', 'Projection Labe'), ('Wealthfolio', 'Ouelthfolio'),
       ('Maybe Finance', 'Méï-bi Faïnance'), ('Sure ', 'Chour '), ('Sure,', 'Chour,'),
       ('macOS', 'mac O S'), ('Touch ID', 'Toutch aï di'), ('Apple Silicon', 'Apeul Silicone'),
       ('Apple', 'Apeul'), ('CELIAPP', 'céli-app'), ('CELI', 'céli'), ('REER', 'R E E R'),
       ('Monte-Carlo', 'Monté-Carlo'), ('X-ray', 'Ixe-rèï'),
       ('Little Snitch', 'Lit-teul Snitch'), ('LuLu', 'Loulou')]

SR = 44100
tmp = '/tmp/tts-seg'
shutil.rmtree(tmp, ignore_errors=True)
os.makedirs(tmp)


def parse():
    segs = []
    for line in open(script, encoding='utf-8'):
        line = line.strip()
        if line.startswith('## ') and segs:
            segs.append(('PAUSE', 1.3))
            continue
        m = re.match(r'^(THOMAS|ÉLISE):\s*(.+)$', line)
        if not m:
            continue
        t = m.group(2).replace('«', '').replace('»', '').replace('*', '')
        for a, b in SUB:
            t = t.replace(a, b)
        segs.append((m.group(1), t.strip()))
    return segs


def parse_sections():
    """Texte brut (sans la table de prononciation, inutile pour Gemini), groupé par section."""
    secs = [[]]
    for line in open(script, encoding='utf-8'):
        line = line.strip()
        if line.startswith('## ') and secs[-1]:
            secs.append([])
            continue
        m = re.match(r'^(THOMAS|ÉLISE):\s*(.+)$', line)
        if m:
            secs[-1].append((m.group(1), m.group(2).replace('*', '').strip()))
    return [s for s in secs if s]


def mix_blocks(blocks, music=True):
    """Montage pour Gemini : le dialogue arrive déjà joué ; on ajoute générique, virgules entre blocs et fin."""
    events = []
    if music:
        import musique
        intro, virgule, outro = musique.intro(), musique.virgule(), musique.outro()
        g = np.full(len(intro), 0.7, dtype=np.float32)
        a, b = int(3.3 * SR), int(4.0 * SR)
        g[a:b] = np.linspace(0.7, 0.15, b - a); g[b:] = 0.15
        g[-int(2 * SR):] *= np.linspace(1, 0, int(2 * SR))
        events.append((0.0, intro * g[:, None]))
        cur = 3.6
    else:
        cur = 0.3
    for k, w in enumerate(blocks):
        w = trim(w)
        if k:
            cur += 0.35
            if music:
                events.append((cur, virgule)); cur += 1.7
            else:
                cur += 1.0
        events.append((cur, np.stack([w, w], axis=1)))
        cur += len(w) / SR
    if music:
        g = np.ones(len(outro), dtype=np.float32)
        a, b = int(2.5 * SR), int(3.3 * SR)
        g[:a] = 0.12; g[a:b] = np.linspace(0.12, 0.5, b - a); g[b:] = 0.5
        events.append((max(0.0, cur - 2.5), outro * g[:, None]))
    return render(events)


def render(events):
    total = max(s + len(x) / SR for s, x in events) + 0.5
    buf = np.zeros((int(total * SR), 2), dtype=np.float32)
    for s, x in events:
        i = int(s * SR)
        buf[i:i + len(x)] += x
    peak = np.abs(buf).max()
    if peak > 0.98:
        buf *= 0.98 / peak
    path = f'{tmp}/full.wav'
    with wave.open(path, 'wb') as f:
        f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR)
        f.writeframes((buf * 32767).astype('<i2').tobytes())
    return path


def synth_supertonic(segs):
    """Renvoie une liste alignée sur segs : tableau mono float32 à 44,1 kHz, ou None pour une pause."""
    from supertonic import TTS
    tts = TTS(model='supertonic-3')
    if tts.sample_rate != SR:
        raise RuntimeError(f'fréquence inattendue {tts.sample_rate}')
    styles = {k: tts.get_voice_style(v) for k, v in SUPERTONIC_VOICES.items()}
    clips = []
    for i, (who, t) in enumerate(segs):
        if who == 'PAUSE':
            clips.append(None)
            continue
        wav, _ = tts.synthesize(t, voice_style=styles[who], lang='fr', total_steps=10,
                                speed=SUPERTONIC_SPEED[who], silence_duration=0.22)
        w = np.asarray(wav, dtype=np.float32).reshape(-1)
        if not np.isfinite(w).all() or np.abs(w).max() < 1e-3:
            raise RuntimeError(f'audio vide ou invalide à la réplique {i}')
        clips.append(w)
    return clips


def synth_piper(segs):
    clips = []
    for i, (who, t) in enumerate(segs):
        if who == 'PAUSE':
            clips.append(None)
            continue
        raw = f'{tmp}/{i:03d}_raw.wav'
        subprocess.run([sys.executable, '-m', 'piper', '-m', PIPER_VOICES[who], '--sentence-silence', '0.3',
                        '--length-scale', '1.05' if who == 'THOMAS' else '1.0', '-f', raw],
                       input=t.encode(), check=True, capture_output=True)
        pcm = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', raw, '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-'],
                             check=True, capture_output=True).stdout
        clips.append(np.frombuffer(pcm, dtype=np.float32).copy())
    return clips


def trim(w, thr=0.008, keep=0.04):
    idx = np.nonzero(np.abs(w) > thr)[0]
    if len(idx) == 0:
        return w
    k = int(keep * SR)
    return w[max(0, idx[0] - k): idx[-1] + k]


def words(t):
    return len(t.split())


def mix(segs, clips, seed, music=True):
    """Assemble la conversation sur une ligne de temps stéréo."""
    rng = np.random.default_rng(seed)
    PAN = {'THOMAS': -0.18, 'ÉLISE': 0.18}
    events = []                      # (début en s, tableau stéréo)
    if music:
        import musique
        intro, virgule, outro = musique.intro(), musique.virgule(), musique.outro()
        # Le générique joue seul ~3,5 s puis passe sous la voix et s'éteint.
        g = np.full(len(intro), 0.7, dtype=np.float32)
        a, b = int(3.3 * SR), int(4.0 * SR)
        g[a:b] = np.linspace(0.7, 0.15, b - a); g[b:] = 0.15
        g[-int(2 * SR):] *= np.linspace(1, 0, int(2 * SR))
        events.append((0.0, intro * g[:, None]))
        cur = 3.6
    else:
        cur = 0.3
    prev_t = ''
    for i, ((who, t), w) in enumerate(zip(segs, clips)):
        if who == 'PAUSE':
            cur += 0.35
            if music:
                events.append((cur, virgule))
                cur += 1.7
            else:
                cur += 1.0
            prev_t = ''
            continue
        w = trim(w)
        if prev_t:
            if words(t) <= 4:                                    # réaction : chevauche un peu
                gap = -rng.uniform(0.04, 0.16)
            elif words(prev_t) <= 4:                             # après une réaction : enchaîne vite
                gap = rng.uniform(0.08, 0.22)
            elif prev_t.rstrip().endswith('?'):                  # réponse à une question
                gap = rng.uniform(0.15, 0.32)
            elif re.match(r'^(Hmm|Euh|Bon|Alors|Attends)', t) and rng.random() < 0.5:
                gap = rng.uniform(0.5, 0.75)                     # temps de réflexion
            else:
                gap = rng.uniform(0.22, 0.48)
            cur = max(0.0, cur + gap)
        l, r = np.cos((PAN[who] + 1) * np.pi / 4), np.sin((PAN[who] + 1) * np.pi / 4)
        events.append((cur, np.stack([w * l * 1.41, w * r * 1.41], axis=1)))
        cur += len(w) / SR
        prev_t = t
    end_voice = cur
    if music:
        g = np.ones(len(outro), dtype=np.float32)
        a, b = int(2.5 * SR), int(3.3 * SR)              # sous la dernière réplique, puis remonte
        g[:a] = 0.12; g[a:b] = np.linspace(0.12, 0.5, b - a); g[b:] = 0.5
        events.append((max(0.0, end_voice - 2.5), outro * g[:, None]))
    return render(events)


sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
music = not os.environ.get('NO_MUSIC')
segs = parse()
wav, used = None, None
if ENGINE in ('auto', 'gemini'):
    try:
        import gemini_tts
        blocks = gemini_tts.synthesize(gemini_tts.split(parse_sections()), GEMINI_VOICES,
                                       log=lambda m: print(m, file=sys.stderr))
        wav = mix_blocks(blocks, music)
        used = 'gemini'
    except Exception as e:
        if ENGINE == 'gemini':
            raise
        print(f'AVERTISSEMENT : Gemini a échoué ({e}), repli sur Supertonic.', file=sys.stderr)
if wav is None:
    clips = None
    if ENGINE in ('auto', 'gemini', 'supertonic'):
        try:
            clips = synth_supertonic(segs)
            used = 'supertonic'
        except Exception as e:
            if ENGINE == 'supertonic':
                raise
            print(f'AVERTISSEMENT : Supertonic a échoué ({e!r}), repli sur Piper.', file=sys.stderr)
    if clips is None:
        clips = synth_piper(segs)
        used = 'piper'
    wav = mix(segs, clips, seed=zlib.crc32(os.path.basename(script).encode()), music=music)

subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', wav,
                '-af', 'highpass=f=50,loudnorm=I=-16:TP=-1.5:LRA=11', '-ar', '44100', '-ac', '2',
                '-codec:a', 'libmp3lame', '-b:a', '128k',
                '-metadata', 'title=' + title, '-metadata', 'artist=Coffre-Fort', '-metadata', 'track=' + track,
                out], check=True)
print(f'{len(segs)} segments, moteur : {used}')
