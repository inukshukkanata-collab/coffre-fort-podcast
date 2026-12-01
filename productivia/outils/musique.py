"""Habillage musical de Productiv'IA, synthétisé (aucun échantillon externe, aucun droit d'auteur).

Fonctions : intro(), virgule(), outro() -> tableaux numpy stéréo float32 (n, 2) à 44,1 kHz.
Toujours identique d'un épisode à l'autre (déterministe).
"""
import numpy as np

SR = 44100


def _hz(midi):
    return 440.0 * 2 ** ((midi - 69) / 12)


def _env(n, a, r):
    """Enveloppe attaque / relâchement en secondes."""
    e = np.ones(n, dtype=np.float32)
    na, nr = min(int(a * SR), n), min(int(r * SR), n)
    if na:
        e[:na] = np.linspace(0, 1, na) ** 2
    if nr:
        e[-nr:] *= np.linspace(1, 0, nr) ** 2
    return e


def _pad(notes, dur, gain=0.08):
    n = int(dur * SR)
    t = np.arange(n) / SR
    s = np.zeros(n, dtype=np.float32)
    for m in notes:
        f = _hz(m)
        for det in (-0.12, 0.0, 0.12):                       # léger désaccord : son chaleureux
            s += np.sin(2 * np.pi * f * (1 + det / 100) * t) * 0.6
            s += np.sin(2 * np.pi * 2 * f * (1 + det / 100) * t) * 0.12
    return s * _env(n, min(0.8, dur / 3), min(1.0, dur / 2)) * gain / len(notes)


def _pluck(m, dur=1.2, gain=0.22):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = _hz(m)
    s = (np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t * 6)
         + 0.12 * np.sin(2 * np.pi * 3 * f * t) * np.exp(-t * 9))
    return (s * np.exp(-t * 3.2) * _env(n, 0.004, 0.05) * gain).astype(np.float32)


def _bass(m, dur, gain=0.16):
    n = int(dur * SR)
    t = np.arange(n) / SR
    return (np.sin(2 * np.pi * _hz(m) * t) * _env(n, 0.03, 0.4) * gain).astype(np.float32)


def _place(buf, sig, start, pan=0.0):
    i = int(start * SR)
    j = min(len(buf), i + len(sig))
    if j <= i:
        return
    l, r = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)
    buf[i:j, 0] += sig[:j - i] * l * 1.41
    buf[i:j, 1] += sig[:j - i] * r * 1.41


# Progression en fa majeur, plus vive que Coffre-Fort : Fa add9, Ré m7, Si bémol maj7, Do sus4 (notes MIDI)
CHORDS = [([65, 67, 69, 72], 41), ([62, 65, 69, 72], 38), ([58, 62, 65, 69], 34), ([60, 65, 67, 72], 36)]
ARP = [0, 1, 2, 3, 1, 2, 3, 2]


def _phrase(n_chords, step=1.25, tail=2.5):
    total = n_chords * step + tail
    buf = np.zeros((int(total * SR), 2), dtype=np.float32)
    for k in range(n_chords):
        notes, bass = CHORDS[k % len(CHORDS)]
        t0 = k * step
        _place(buf, _pad(notes, step + 1.2), t0)
        _place(buf, _bass(bass, step + 0.3), t0)
        for j, idx in enumerate(ARP):
            _place(buf, _pluck(notes[idx] + 12), t0 + j * step / 8, pan=-0.35 if j % 2 else 0.35)
    return buf


def intro():
    return _phrase(4, tail=2.5)


def outro():
    b = _phrase(4, tail=3.5)
    n = len(b)
    b[-int(3.5 * SR):] *= np.linspace(1, 0, int(3.5 * SR))[:, None]
    return b


def virgule():
    """Courte transition entre deux sections (environ 2,5 s)."""
    buf = np.zeros((int(2.6 * SR), 2), dtype=np.float32)
    notes, bass = CHORDS[0]
    _place(buf, _pad(notes, 2.4, gain=0.07), 0)
    for j, idx in enumerate([0, 1, 3]):
        _place(buf, _pluck(notes[idx] + 12, gain=0.18), j * 0.16, pan=-0.3 + 0.3 * j)
    return buf
