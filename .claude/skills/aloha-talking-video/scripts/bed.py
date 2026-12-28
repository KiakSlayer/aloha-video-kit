"""Plays <edit folder>/plans/<video>_music.py with the sampler and writes build/<video>/music.wav. Run through: bash kit.sh talk <edit folder> music <video>

This file holds no notes on purpose, so using it again never copies a tune. The piece itself is written new for each video:

    SEED = 104                                   # a new number per video
    def music(N, S):                             # N(second, instrument, pitch, length, force 0..1, pan, gain); S = the sampler
        N(0, 'contrabass_pizz', 'G1', .5, .6)
        return 62.2, .32, .13                    # length in seconds, room size, room amount

Seconds are seconds of the FINISHED video (see the output of prep). Instruments: core/audio/INSTRUMENTS.md in the film library (~/lemo-opuscar).
"""
import importlib
import os
import random
import sys
from pathlib import Path

sys.path.insert(0, os.environ['LEMO_LIB'])
import numpy as np
import soundfile as sf
from core.audio import sampler as S
from core.audio.sfx import SR

edit, v = Path(sys.argv[1]), sys.argv[2]
sys.path.insert(0, str(edit / 'plans'))
P = importlib.import_module(f'{v}_music')
S.seed(P.SEED)
random.seed(P.SEED)
ev = []


def N(t, inst, p, d, vel, pan=0., g=1.):                 # a little uneven in time and force, so it does not sound like a machine
    ev.append((max(0, t + random.uniform(-.008, .008)), inst, p, d, min(1, max(.05, vel * random.uniform(.9, 1.08))), pan, g))


dur, size, mix = P.music(N, S)
x = S.room(S.render(ev, dur=dur), size=size, mix=mix)
n = int(.25 * SR)
x[-n:] *= np.linspace(1, 0, n)[:, None]
out = edit / 'build' / v / 'music.wav'
sf.write(out, x * (.7 / np.abs(x).max()), SR)
names = sorted({e[1] for e in ev})
print(f'{v}: {dur} s, {len(ev)} notes, {", ".join(names)}')
print('credits needed:', [l for l in S.credits(names) if 'CC BY' in l or 'CC-BY' in l] or 'none (CC0)')
print('now run prep again, so the mix uses it')
