#!/usr/bin/env python3
"""Score + foley -> out/mix.wav for an Aloha Montage film.
    LIB=<lemo-opuscar> $LIB/.venv/bin/python <project>/audio/mix.py

Score: an original machine score in D major, 120 BPM (beat 0.5 s, bar 2 s), sampled CC0 instruments
(core/audio/sampler.py; VSCO 2 CE, VCSL). Foley procedural (core/audio/sfx.py). No voice.
Every time comes from events.json, exported from the page; the section layout comes from content.json.
Adapted from the kino-montage demo mix in Lemo-Opuscar (MIT).
"""
import sys, json, os, subprocess
from pathlib import Path
import numpy as np, soundfile as sf

HERE = Path(__file__).resolve().parent.parent
LIB = Path(os.environ.get("LIB", Path.home() / "lemo-opuscar")).resolve()
sys.path.insert(0, str(LIB))
from core.audio import sampler as S
from core.audio import sfx as X
from core.audio.sfx import SR, add

S.seed(2026)
EVJ = json.load(open(HERE / "events.json"))
DUR, EV = EVJ["dur"], EVJ["ev"]
C = json.load(open(HERE / "content.json"))
NT = len(C["tips"])
HOOK, TIP, SILD = 4.0, float(C.get("tipSeconds", 5)), 0.5
TIPS = [HOOK + i * TIP for i in range(NT)]
SILT = HOOK + NT * TIP
SIL = (SILT, SILT + SILD)
ENDT = SIL[1]
N = int((DUR + .5) * SR)
B = .5
m = S.midi
evt = lambda ty: [e for e in EV if e["type"] == ty]


def gate(buf, a, b, f=.008):
    i0, i1, n = int(a * SR), int(b * SR), int(f * SR)
    buf[max(0, i0 - n):i0] *= np.linspace(1, 0, min(n, i0))[:, None]; buf[i0:i1] = 0


# ============================================================ score
ev = []
def E(*a): ev.append(a)
CELL = ['D3', 'D3', 'F#3', 'D3', 'A2', 'D3', 'E3', 'F#3']           # the machine figure, eighths, D major
def ostinato(t0, t1, tr=0, vel=.58, bassoon=True, oct_=0):
    for i in range(int(round((t1 - t0) / .25))):
        p = m(CELL[i % 8]) + tr + 12 * oct_
        E(t0 + i * .25, 'cellos_spic', p, .22, vel + .1 * (i % 4 == 0), -.2)
        if bassoon and i % 2 == 0: E(t0 + i * .25, 'bassoon_stac', p + 12, .2, vel * .8, .25)
def beats(t0, t1, tr=0, vel=.62):
    for k in range(int(round((t1 - t0) / B))):
        E(t0 + k * B, 'tuba_stac' if k % 2 == 0 else 'trombone_stac', m('D2') + tr + (-5 if k % 4 == 2 else 0), .3, vel, .1)
def snare(t0, t1, vel=.28):
    for i in range(int(round((t1 - t0) / .125))):
        E(t0 + i * .125, 'snare2', 'taps' if i % 4 else 'on', None, vel + .18 * (i % 8 == 4), .25)
MOTIF = [('D5', .25), ('D5', .25), ('F#5', .5), ('E5', .25), ('D5', .25), ('A4', .5)]
def motif(t0, tr=0, inst='trumpet_stac', vel=.66):
    t = t0
    for p, d in MOTIF: E(t, inst, m(p) + tr, d * .8, vel, .3); t += d
def stab(t, ps, vel=.8, inst='horn_stac', d=.3):
    for p in ps: E(t, inst, p, d, vel, -.15)
def roll(t0, t1, note='A2'):
    n = int((t1 - t0) / .0625)
    for i in range(n): E(t0 + i * .0625, 'timpani', note, .1, .25 + .55 * i / n, 0)

# hook: the strike, the stamp, the machine starts
E(0, 'gran_cassa', None, None, .95, 0); E(0, 'timpani', 'D2', 1.4, .9, 0); E(0, 'tuba', 'D1', 1.2, .8, 0); E(0, 'trombone', 'D2', .9, .8, .1)
E(.25, 'trombone_stac', 'A2', .14, .75, .15)
stab(.5, [m('D4'), m('F#4'), m('A4')], .9); E(.5, 'timpani', 'A2', .5, .8, 0)
ostinato(1.0, HOOK - .25); beats(2.0, HOOK - .25)
for k, f in enumerate(evt('cell')): E(f['t'], 'xylophone', ['A5', 'B5', 'C#6', 'D6'][k % 4], .2, .55, .4)
roll(HOOK - .75, HOOK - .25)
# tips: one key per tip, the machine climbs; a rising xylophone note on every step number
KEYS = [0, 5, 7, 0, 2, 9, 12, 0][:NT]
STEP = ['D5', 'E5', 'F#5', 'A5', 'B5', 'C#6', 'D6', 'E6']
for i, t0 in enumerate(TIPS):
    tr, t1 = KEYS[i], t0 + TIP
    E(t0, 'gran_cassa', None, None, .7, 0); E(t0, 'timpani', 'D2', .5, .75, 0)
    stab(t0, [m('D4') + tr, m('F#4') + tr, m('A4') + tr], .82)
    E(t0, 'xylophone', STEP[i], .3, .7, .4)
    ostinato(t0 + .5, t1 - (.5 if i == NT - 1 else 0), tr=tr, vel=.55 + .03 * i, oct_=1 if i == 2 else 0)
    beats(t0 + .5, t1 - (.5 if i == NT - 1 else 0), tr=tr, vel=.58)
    if i >= 1: snare(t0 + 1.0, t1 - (.5 if i == NT - 1 else 0), .24 + .03 * i)
    if i % 2 == 1: motif(t0 + 2.0, tr); motif(t0 + 3.0, tr, 'horn_stac', .7)
    else: motif(t0 + 2.5, tr, 'horn_stac', .62)
roll(TIPS[1] + TIP - .75, TIPS[1] + TIP - .25)
roll(SILT - 1.0, SILT, 'A2')
# end card: the heaviest hit, D major, a long decay, one bell
E(ENDT, 'gran_cassa', None, None, 1.0, 0); E(ENDT, 'gong', None, None, .7, 0); E(ENDT, 'timpani', 'D2', 3.0, 1.0, 0)
for inst, ps, v in (('horn', ('D3', 'A3', 'D4', 'F#4'), .72), ('trombone', ('D2', 'A2', 'D3'), .7), ('tuba', ('D1',), .7), ('trumpet', ('A4', 'D5', 'F#5'), .66)):
    for p in ps: E(ENDT, inst, p, 2.6, v, 0)
for inst, ps in (('violins', ('A4', 'D5')), ('violas', ('F#4',)), ('cellos', ('D3',)), ('contrabass', ('D2',))):
    for p in ps: E(ENDT + .5, inst, p, 3.2, .38, 0)
E(ENDT + .5, 'trumpet_stac', 'D5', .3, .7, .2); E(ENDT + 2.5, 'tubular_bells', 'D5', 1.5, .4, .2)

music = S.render(ev, dur=DUR + .5)
music = S.room(music, size=.3, mix=.12)
gate(music, *SIL)

# ============================================================ foley
fx = np.zeros((N, 2), np.float32)
def metal(v=1.0, f=1.0, d=.5):
    tt = X.t_(d)
    x = sum(a * np.sin(2 * np.pi * fr * f * tt) * X.env_exp(d, tau) for fr, a, tau in [(523, .7, .18), (1187, .5, .1), (2210, .35, .06), (3330, .2, .04)])
    return X.norm(x + X.hp(X.noise(d), 2000) * X.env_exp(d, .004)) * v
def paper(v=1.0):
    d = .28; return X.norm(X.bp(X.noise(d), 900, 5000) * X.env_exp(d, .05) * (1 + .5 * np.sin(np.linspace(0, 9, int(d * SR))))) * v
def marker(d, v=1.0):
    n = X.noise(d); env = np.minimum(1, np.linspace(0, 6, len(n))) * np.minimum(1, np.linspace(6, 0, len(n)))
    return X.norm(X.bp(n, 1800, 6500) * env * (.6 + .4 * np.sin(np.linspace(0, 40 * d, len(n))))) * v
for e in EV:
    t, ty, g = e["t"], e["type"], e.get("g", 1.0)
    if SIL[0] <= t < SIL[1]: continue
    if ty == "slam": add(fx, X.thump(1, 52), t, .8 * g); add(fx, metal(1, .8), t, .28 * g, -.2)
    elif ty == "stamp": add(fx, X.thump(.8, 85), t, .6 * g); add(fx, X.clack(.8), t, .35 * g, .1)
    elif ty == "window": add(fx, X.whoosh(.18), t - .1, .28); add(fx, X.clack(.7), t + .06, .35)
    elif ty == "type": add(fx, X.thump(.6, 90), t, .38 * g); add(fx, X.clack(.9), t, .28 * g, .1)
    elif ty == "girder": add(fx, metal(.8, .7, .6), t, .35, .2); add(fx, X.thump(.8, 48), t, .45)
    elif ty == "wipe": add(fx, X.whoosh(.25), t, .5)
    elif ty == "paper": add(fx, paper(), t, .4, -.1)
    elif ty == "marker": add(fx, marker(e.get("d", .4)), t, .33, .2)
    elif ty == "cell": add(fx, metal(.6, 1 + .06 * e["k"], .35), t, .45, (-.5, 0, .5)[e["k"] % 3])
    elif ty == "land": add(fx, X.thump(.7, 70), t, .45)
    elif ty == "scrub": add(fx, marker(e.get("d", 1.4), .8), t, .4, -.1); add(fx, paper(.7), t + e.get("d", 1.4) * .5, .25)
    elif ty == "shutter": add(fx, X.clack(1.0), t, .45, (-.3, .1, .4)[e.get("k", 0) % 3]); add(fx, X.whoosh(.08), t - .04, .18)
    elif ty == "pop": add(fx, X.thump(.6, 120), t, .5); add(fx, X.clack(.8), t, .3, .15); add(fx, metal(.5, 1.2 + .05 * e.get("k", 0), .25), t, .22)
    elif ty == "coin": add(fx, metal(.7, 1.7, .5), t, .32, .2)
    elif ty == "lock": add(fx, X.clack(1.0), t, .45); add(fx, X.thump(.7, 95), t, .4)
    elif ty == "final": add(fx, X.thump(1, 42), t, 1.0); add(fx, metal(1, .65, 1.2), t, .5)
gate(fx, *SIL)

# ============================================================ mix and master
mix = music[:N] * .7 + fx * .85
mix[:int(.025 * SR)] *= np.linspace(0, 1, int(.025 * SR))[:, None] ** 2
out = HERE / "out"; out.mkdir(exist_ok=True)
def lufs(x):
    sf.write(out / "_m.wav", x, SR)
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(out / "_m.wav"), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    (out / "_m.wav").unlink(); return float(r.rsplit("I:", 1)[1].split("LUFS")[0])
for _ in range(3):
    mix *= 10 ** ((-14.0 - lufs(mix)) / 20)
    for c in range(2): mix[:, c] = X.limit(mix[:, c], 10 ** (-1.8 / 20), look=.004)
print("mix loudness", round(lufs(mix), 2), "LUFS")
sf.write(out / "mix.wav", mix, SR)
print("\n".join(S.credits(sorted({e[1] for e in ev}))))
