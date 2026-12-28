# The plan: one Python file per video

`<edit>/plans/<NN>_<slug>.py`. All times are **seconds in the recording**, also after cutting. The tool finds where they land.

## Skeleton
```python
"""Video 4: what it is about. Fact F4. World: where its sounds come from."""
from talk import BLUE, INK, WHITE, big, bubble, button, count, label, logo, title     # only what you use

SRC = '04_slug_take1.MOV'
FACE = (548, 660, 1365)            # face centre x, top of hair y, chin y: read them from the step frame
CTA = 'ลงขายสักชิ้นที่ ALOHA'          # end card button, the same request as in the voice
PICY, CAPY = 600, 1500             # top of hair when a picture is behind (560 to 620), centre of the captions (1470 to 1510)

KEEP = [(1.49, 4.99), (8.09, 9.49), (54.79, 55.72, .07, 0)]      # spoken pieces; optional air before and after
LEAKS = [71.95]                    # the light sweep, on the turning point only
CHIPS = [(60.85, 65.14, 'เรื่องที่เล่าต่อกันมา', 330)]                 # a small label from, to, text, y; stays across shots

SHOTS = [
    (1.49, 'pic', {'photo': '04_a.jpg', 'dim': .55, 'over': [title([[('ของชิ้นแรกบน', 0), ('04_logo.png', 0)], [('คือของพัง', 1)]], 390, 118)]}),
    (4.10, 'in'),
    (8.09, 'pic', {'photo': '04_b.jpg', 'focus': (.47, .3), 'height': 860, 'over': [label('ชื่อคน', 810, 560)]}),
    (12.79, 'talk'),
    (71.95, 'cut', {'photo': '04_c.jpg', 'focus': (.6, .5)}),
]
CAPS = [
    (1.49, 'ของชิ้นแรก|ที่ขายออก/|บน |*eBay*'),
    (9.89, 'เขา|ทำเว็บไซต์|ขึ้นมา', 'ในช่วง/|*วันหยุดยาว*'),
]

MUSIC_LUFS = -30
AIR = {'big': ['whoosh_1', 'whoosh_2'], 'small': ['swish_1', 'swish_2']}      # they take turns
SOUNDS = {'whoosh_1': ('<earshot id>', 501), 'rise': ('<earshot id>', 507), 'impact': ('<earshot id>', 508, 1.6)}     # id, seed, optional: keep only this many seconds
CUES = [('boom', ('cap', 1, 2), 0, 0), ('rise', 71.95, 0, -6), ('impact', 71.95, .03, 1), ('shut', 'end', .10, 3)]
```

## SHOTS: `(second, camera, options)`
| Camera | What you see | Use for |
|---|---|---|
| `talk` | The speaker, medium | The resting state |
| `in` | Closer | A strong line, a doubt, a question |
| `pic` | The speaker lower, room above the head | A photo, logo, number or chat |
| `cut` | A photo on the whole screen | One or two seconds, up to three times, also the turning point |
| `film` | The recording as it was filmed: no tint, no cut-out | Hands, a product, several people |

Alternate them: `pic`, `talk`, `in`, `pic` ... Two `pic` in a row are fine, the new photo slides over the old one. Shots need at least 0.4 s; aim for 1.2 to 3.3 s. Put a shot on the first word of a thought.

| Option | Meaning |
|---|---|
| `photo` | File in `assets/` |
| `focus` | The point (0 to 1, 0 to 1) of the photo that must stay in view |
| `zoom` | 1 fills the area; more goes closer |
| `height` | How far down the photo reaches (default 1180). Use 800 to 900 for a portrait, so its face is not behind the speaker |
| `from` | `top` (default), `left`, `right`: where it slides in from. Vary it |
| `dim` | 0 to .8, darkens the photo so text on it can be read. .5 to .6 under a title, .8 under a button |
| `pair`, `second` | Two photos side by side: `'pair': [('a.jpg', (.3, .5)), ('b.jpg', (.4, .5))], 'second': 16.15` (when the right one arrives) |
| `over` | Drawings in front of everything |
| `draw` | Drawings behind the speaker |
| `quiet` | `True`: this move makes no sound |
| `air` | dB louder or softer for this move's whoosh, such as `-5` when words matter there |
| `face` | Another FACE for this shot, when the framing is different |

## Drawings (x 0 to 1080, y 0 to 1920; the head starts at about PICY)
| | |
|---|---|
| `title(lines, y, size)` | The hook. First shot only. A line is a list of `(text or 'logo.png', 1 = yellow)` |
| `logo('file.png', cx, cy, width, at)` | A real logo on a white card |
| `label(text, cx, cy, at, size, bg, fg)` | A name, a year, a fact |
| `big(text, cx, y, size, at)` | A huge word, in `draw` |
| `count(from, to, start, end, lambda v: f'{v:.0f} ปี', cx, y, size)` | A number that runs up, in `draw`. Land it on the spoken number |
| `bubble('words|split', x, y, at, till, me=True)` | A chat bubble; with `till` it is typed. Give every word a key sound |
| `button(before, after, cx, cy, at, press)` | A finger presses it. For the call to action |

`at` is a recording second; without it the drawing comes in with the shot. Keep text at 60 to 1020 across, above the hair or on the chest, never on the face. Put it on screen for at least 1.4 s.

## CAPS: `(second the line starts, caption, caption, ...)`
- One entry per spoken line, starting where the voice starts. Several captions in one entry share that line.
- `|` between words that appear one after another, `/` for a new line, `*key word*` big and yellow. At most one key word per caption.
- **Write what is said**, or the word times go wrong. Leave out only a filler. English words need their spaces: `'ผู้ก่อตั้ง| |*eBay*'`.
- Two to four words per caption, 6 to 14 Thai characters per line. A caption under 0.4 s must be joined with its neighbour.
- `prep` prints lines that are hard to hear: usually the text differs from the voice there.

## CUES: `(sound, when, shift in seconds, dB)`
`when` is a recording second, `'end'` (the end card), or `('cap', caption number, word number)` for the exact moment a word is spoken (numbers from the list that `prep` prints, words from 0). The mixer lines up the sound's **hit** with that moment, not its start. 0 dB is a normal effect, +3 is a main one.

Names matter to the mixer: call them `rise`, `impact`, `whoosh_1`, `key`, `pop`, `bell`, `shutter`, so it can warn about a riser without a hit.

## The music file: `<NN>_<slug>_music.py`
```python
SEED = 504
def music(N, S):              # N(second, instrument, pitch, length, force, pan, gain). Seconds of the FINISHED video
    ...
    return 53.7, .42, .2      # length, room size, room amount
```
Read the second of the turning point from `prep`. Give the piece a shape: thin under the hook, one thing added per part, silence for about a second before the turning point, a change after it, two or three notes on the end card. Instruments: `~/lemo-opuscar/core/audio/INSTRUMENTS.md`; avoid `piano` and `drum_kit` (they need a credit). Do not open an older `_music.py` to start from: that is how tunes get repeated.
