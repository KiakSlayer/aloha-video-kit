#!/usr/bin/env python3
"""Score and effects -> out/mix.wav for the packing film.
    LIB=<lemo-opuscar> $LIB/.venv/bin/python <project>/audio/mix.py

Story: hands at a bench pack a radio like a present. Everything is wood, paper and tape.
Music: a work groove. Marimba and kalimba lock together over a 3-3-2 beat on box, block and log drum, C major, 120, straight.
A layer is packed in at every step: block, then shaker and bass, then the box drum once the gaps are filled, then accordion for the lid.
Effects: the real materials. The main one is the tape; bubble wrap and paper fill the gaps. Times come from events.json.
"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE.parent / "_style"))
from soundkit import Kit
K = Kit(HERE, 2793); E, cue = K.E, K.cue
TIPS, ENDT = [4., 10., 16., 22.], 28.5
#        eight eighths a bar: strong on 1, 4 and 7
MAR = {'C': ('C3', 'G3', 'E4', 'C3', 'G3', 'D4', 'G2', 'E4'), 'F': ('F2', 'C3', 'A3', 'F2', 'C3', 'G3', 'C3', 'A3'), 'Am': ('A2', 'E3', 'C4', 'A2', 'E3', 'B3', 'E3', 'C4'),
       'G': ('G2', 'D3', 'B3', 'G2', 'D3', 'A3', 'D3', 'B3'), 'Dm': ('D3', 'A3', 'F4', 'D3', 'A3', 'E4', 'A2', 'F4')}
ROOT = {'C': 'C2', 'F': 'F2', 'Am': 'A1', 'G': 'G1', 'Dm': 'D2'}
ACC = {'C': ('G3', 'C4', 'E4'), 'F': ('A3', 'C4', 'F4'), 'G': ('G3', 'B3', 'D4')}
def bench(t, c, v=.56, n=8):
    for i in range(n): E(t + .25 * i, 'marimba', MAR[c][i], .3, v + (.16 if i in (0, 3, 6) else 0), -.2)
def block(t, v=.3, n=8):
    for i in (0, 3, 6):
        if i < n: E(t + .25 * i, 'log_drum', 'lo' if i == 0 else 'hi', None, v + .08 * (i == 0), .25)
    for i in (2, 5):
        if i < n: E(t + .25 * i, 'woodblock', 'b', None, v * .7, .4)
def shaker(t, v=.2, n=16):
    for i in range(n): E(t + .125 * i, 'shaker', None, None, v + .1 * (i % 4 == 2), -.4)
def bass(t, c, v=.62, n=8):
    for i, d in ((0, .6), (3, .6), (6, .4)):
        if i < n: E(t + .25 * i, 'contrabass_pizz', ROOT[c], d, v, 0)
def box(t, v=.46, n=8):
    for i in (0, 3, 4, 6):
        if i < n: E(t + .25 * i, 'cajon', None, None, v + (.12 if i in (0, 4) else 0), 0)
def tune(t, ns, v=.66, inst='kalimba', pan=.2):                           # (eighth, pitch)
    for i, p in ns: E(t + .25 * i, inst, p, .6, v, pan)

# hook: knuckles on the box, then the bench starts up
E(0, 'gran_cassa', None, None, .7)
for p in ('C2', 'G2', 'E3', 'C4'): E(0, 'marimba', p, .8, .85, -.1)
for i, p in enumerate(('G3', 'C4', 'D4', 'E4')): E(.5 + .0625 * i, 'marimba', p, .4, .6 + .05 * i, 0)
bench(1., 'C', .5, 4); block(1., .26, 4); bench(2., 'F', .54); block(2., .3)
for i, p in enumerate(('C4', 'D4', 'E4', 'G4')): E(1.5 + .125 * i, 'kalimba', p, .5, .6, .3)

CHORDS = [('C', 'F', 'C'), ('Am', 'F', 'G'), ('Dm', 'Am', 'G'), ('F', 'G', 'C')]
TUNES = [[(4, 'E4'), (6, 'G4'), (7, 'A4'), (8, 'A4'), (11, 'G4'), (14, 'F4'), (16, 'E4'), (19, 'G4'), (22, 'C4')],
         [(3, 'C5'), (6, 'B4'), (7, 'A4'), (9, 'C5'), (11, 'A4'), (14, 'F4'), (16, 'G4'), (18, 'A4'), (19, 'B4'), (22, 'D4')],
         [(4, 'F4'), (6, 'A4'), (8, 'C5'), (11, 'A4'), (13, 'E4'), (14, 'G4'), (16, 'B4'), (19, 'A4'), (22, 'G4')],
         [(3, 'A4'), (6, 'C5'), (8, 'B4'), (10, 'D4'), (11, 'G4'), (14, 'B4'), (16, 'C5'), (18, 'G4'), (19, 'E4')]]
for i, t0 in enumerate(TIPS):
    E(t0, 'xylophone', ['G5', 'A5', 'B5', 'C6'][i], .3, .56, .3); E(t0, 'cajon', None, None, .7)      # the step number, a note higher each time
    for b, c in enumerate(CHORDS[i]):
        t, n = t0 + 2 * b, 8 if (i, b) != (3, 2) else 6
        bench(t, c, .52 + .03 * i, n)
        if not (i == 2 and b == 0): block(t, .28 + .02 * i, n)            # step 3 opens loose: the things in the box do the knocking
        if i >= 1: bass(t, c, .6, n)
        if i in (1, 3) or (i == 2 and b >= 1): shaker(t, .18 + .02 * i, 2 * n)
        if i == 3 or (i == 2 and b >= 1): box(t, .42 + .04 * (i == 3), n)
        if i == 3:
            for q in (0, 3, 6):
                if q < n:
                    for p in ACC[c]: E(t + .25 * q, 'accordion', p, .5 if q < 6 else .3, .34, .15)
    tune(t0, TUNES[i])
    if i == 3: tune(t0, [(k, p[:-1] + str(int(p[-1]) + 1)) for k, p in TUNES[i]], .34, 'xylophone', .35)
for k in range(12): E(27.5 + .48 * k / 12, 'log_drum', 'hi' if k % 2 else 'lo', None, .24 + .5 * k / 12, .3 - .05 * k)       # a roll into the silence

# end card: the parcel lands, a last run of wood
E(ENDT, 'gran_cassa', None, None, 1.); E(ENDT, 'gong2', 'big', None, .3); E(ENDT, 'cajon', None, None, .9)
for inst, ps, v, d in (('contrabass', ('C2',), .62, 2.2), ('tuba', ('C2',), .55, 1.8), ('accordion', ('G3', 'C4', 'E4', 'G4'), .44, 2.4), ('trombone', ('G2', 'C3'), .5, 1.6)):
    for p in ps: E(ENDT, inst, p, d, v, human=False)
for p in ('C2', 'G2', 'C3', 'E3'): E(ENDT, 'marimba', p, 1.2, .9, -.1, human=False)
for i, p in enumerate(('C4', 'E4', 'G4', 'A4', 'G4', 'E4')): E(29.25 + .125 * i, 'marimba', p, .3, .5, -.2)
for t, ps in ((30.5, ('D4', 'B3')), (30.875, ('E4', 'C4')), (31.25, ('C3', 'G3', 'C4'))):
    for p in ps: E(t, 'marimba', p, .9, .64, -.1)
E(31.25, 'kalimba', 'C5', 1., .6, .2); E(31.25, 'cajon', None, None, .5); E(31.25, 'contrabass_pizz', 'C2', 1., .66)

# ---- effects
f = K.fx
f('slam', 'hit/wood', 911); f('nail', 'hammer/nail', 912, cut=.3); f('knock', 'tap/knuckle', 913); f('wood', 'drawer/wood', 914, cut=.4)
f('sweep', 'swipe/paper', 915); f('bow', 'cloth/tear', 916, cut=.4); f('shutter', 'shutter/film', 917); f('print', 'cork/pop', 918)
f('down', 'whoosh/sweep', 919); f('put', 'land/wood', 920)
f('wrap0', 'paper/crumple', 921, cut=.95); f('wrap1', 'paper/crumple', 922, cut=.65); f('wrap2', 'paper/crumple', 923, cut=.65)
f('fold', 'tap/table', 924); f('loose', 'dice/roll', 925); f('loose2', 'dice/roll', 926); f('ball', 'paper/ball', 927)
for j in range(4): f(f'bub{j}', 'bubblewrap/pop', 930 + j)
for j in range(3): f(f'tape{j}', 'tape/peel', 934 + j, cut=.42)
f('lidair', 'whoosh/deep', 928); f('lid', 'door/close', 929, cut=.7); f('mark', 'marker/whiteboard', 937, cut=.45)
f('final', 'heavy_drop/floor', 938); f('sheet', 'flick/thin', 939)
seen = set()
for e in K.ev:
    t, ty, g, k = e["t"], e["type"], e.get("g", 1.), e.get("k", 0)
    if ty == 'slam': cue('slam', t, 1 if t < 1 else -5)
    elif ty == 'stamp': cue('nail', t, -1)
    elif ty == 'type': cue('knock', t, -4 if g > .6 else -7, .1)
    elif ty == 'girder': cue('wood', t, -8, .25)
    elif ty == 'ribbon': cue('bow', t, -5, -.2, 'start')
    elif ty == 'wipe': cue('sweep', t + .12, -4)
    elif ty == 'shutter': cue('shutter', t, 0, -.2 + .4 * k)
    elif ty == 'pop': cue('print', t, -2, .3)
    elif ty == 'lower': cue('down', t + .25, -9, (-.3, .15, .3)[k])
    elif ty == 'land' and t < 28: cue('put', t, -3, (-.3, .15, .3)[k])
    elif ty == 'rustle' and k not in seen: seen.add(k); cue(f'wrap{k}', t - .05, -1, (-.25, .2, .25)[k], 'start')     # one sheet per item
    elif ty == 'tie': cue('fold', t, -2, (-.25, .2, .25)[k])
    elif ty == 'rattle': cue('loose', t, -1, -.3, 'start'); cue('loose2', t + .7, -5, .3, 'start')
    elif ty == 'crumple' and k == 0: cue('ball', t, -2, 0, 'start')
    elif ty == 'crumple' and k % 3 == 2: cue(f'bub{(k // 3) % 4}', t, -3, (-.35, .1, .35, -.1)[k % 4])
    elif ty == 'lidfly': cue('lidair', t + .55, -5, .2)
    elif ty == 'lid': cue('lid', t, 3)
    elif ty == 'tape': cue(f'tape{k}', t - .28, 0, (0, -.35, .35)[k], 'start'); cue('fold', t + .12, -1, (0, -.35, .35)[k])
    elif ty == 'marker': cue('mark', t, -8, .2, 'start')
    elif ty == 'paper': cue('sheet', t + .06, -7)
    elif ty == 'final': cue('final', t, 4)
K.finish(size=.2, wet=.09)
