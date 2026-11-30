"""Génère le MP3 d'un épisode de Coffre-Fort à partir de son script.

Usage : python3 outils/gen_audio.py <script.md> <sortie.mp3> [titre] [numéro]

Moteur principal : Supertonic 3 (open source, ONNX, CPU, français naturel).
Repli automatique : Piper (voix tom et siwis) si Supertonic est absent ou échoue.
Variables d'environnement :
  TTS_ENGINE   auto (défaut) | supertonic | piper
  VOICES_DIR   dossier des voix Piper (défaut /tmp/tts), utilisé seulement en repli
"""
import os, re, shutil, subprocess, sys, wave

import numpy as np

script, out = sys.argv[1], sys.argv[2]
title = sys.argv[3] if len(sys.argv) > 3 else 'Coffre-Fort'
track = sys.argv[4] if len(sys.argv) > 4 else '1'
ENGINE = os.environ.get('TTS_ENGINE', 'auto')
VD = os.environ.get('VOICES_DIR', '/tmp/tts')

# Voix fixes : ne pas changer d'un épisode à l'autre.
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
       ('Monte-Carlo', 'Monté-Carlo')]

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


def gap_after(text, next_text):
    """Silence entre deux répliques : court pour les réactions, plus long après un développement."""
    n = len(next_text.split()) if next_text else 99
    if n <= 4:            # relance ou réaction courte : enchaînement rapide
        return 0.12
    if len(text.split()) <= 4:
        return 0.2
    return 0.35


def synth_supertonic(segs):
    from supertonic import TTS
    tts = TTS(model='supertonic-3')
    styles = {k: tts.get_voice_style(v) for k, v in SUPERTONIC_VOICES.items()}
    chunks = []
    lines = [s for s in segs]
    for i, (who, t) in enumerate(lines):
        if who == 'PAUSE':
            chunks.append(np.zeros(int(t * SR), dtype=np.float32))
            continue
        wav, _ = tts.synthesize(t, voice_style=styles[who], lang='fr', total_steps=10,
                                speed=SUPERTONIC_SPEED[who], silence_duration=0.22)
        w = np.asarray(wav, dtype=np.float32).reshape(-1)
        if tts.sample_rate != SR:
            raise RuntimeError(f'fréquence inattendue {tts.sample_rate}')
        if not np.isfinite(w).all() or np.abs(w).max() < 1e-3:
            raise RuntimeError(f'audio vide ou invalide à la réplique {i}')
        chunks.append(w)
        nxt = next((x for x in lines[i + 1:]), None)
        nxt_t = nxt[1] if nxt and nxt[0] != 'PAUSE' else None
        chunks.append(np.zeros(int(gap_after(t, nxt_t) * SR), dtype=np.float32))
    audio = np.concatenate(chunks)
    pcm = (np.clip(audio, -1, 1) * 32767).astype('<i2')
    path = f'{tmp}/full.wav'
    with wave.open(path, 'wb') as f:
        f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes(pcm.tobytes())
    return path


def synth_piper(segs):
    files = []
    for i, (who, t) in enumerate(segs):
        f = f'{tmp}/{i:03d}.wav'
        if who == 'PAUSE':
            subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'lavfi', '-i', 'anullsrc=r=22050:cl=mono',
                            '-t', str(t), f], check=True)
        else:
            raw = f'{tmp}/{i:03d}_raw.wav'
            subprocess.run([sys.executable, '-m', 'piper', '-m', PIPER_VOICES[who], '--sentence-silence', '0.35',
                            '--length-scale', '1.05' if who == 'THOMAS' else '1.0', '-f', raw],
                           input=t.encode(), check=True, capture_output=True)
            subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', raw, '-af', 'apad=pad_dur=0.45',
                            '-ar', '22050', '-ac', '1', f], check=True)
        files.append(f)
    with open(f'{tmp}/list.txt', 'w') as l:
        for f in files:
            l.write(f"file '{f}'\n")
    path = f'{tmp}/full.wav'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'{tmp}/list.txt',
                    path], check=True)
    return path


segs = parse()
used = None
if ENGINE in ('auto', 'supertonic'):
    try:
        wav = synth_supertonic(segs)
        used = 'supertonic'
    except Exception as e:
        if ENGINE == 'supertonic':
            raise
        print(f'AVERTISSEMENT : Supertonic a échoué ({e!r}), repli sur Piper.', file=sys.stderr)
if used is None:
    wav = synth_piper(segs)
    used = 'piper'

subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', wav,
                '-af', 'highpass=f=60,loudnorm=I=-16:TP=-1.5:LRA=11', '-ar', '44100', '-ac', '1',
                '-codec:a', 'libmp3lame', '-b:a', '96k',
                '-metadata', 'title=' + title, '-metadata', 'artist=Coffre-Fort', '-metadata', 'track=' + track,
                out], check=True)
print(f'{len(segs)} segments, moteur : {used}')
