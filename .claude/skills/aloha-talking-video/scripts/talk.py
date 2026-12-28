"""Edits a recording of someone talking, in the style Kiak chose on 29 Dec 2026. Run it through: bash kit.sh talk <edit folder> <step> <video>

    prep <video>                      tighten the voice, time every word, write voice.wav and cues.json, print the timeline
    stills <video> out.jpg [seconds]  drawn frames on one sheet (default: one per caption)
    sounds <video>                    make the plan's effects with earshot
    picture <video>                   the whole picture without sound, two halves at once
    finish <video> [vN]               mix, join, save as <video>_vN.mp4 (default: the next free number)
    check <video> [vN]                measure the finished file against the recording
    frame <recording> <second> out.jpg   one frame with a grid, to read FACE from

A plan is <edit folder>/plans/<video>.py; its format is in references/plan.md. Times in a plan are RECORDING seconds.
"""
import importlib
import json
import math
import os
import re
import subprocess
import sys
import time
import wave
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
from pathlib import Path

import numpy as np
import skia
import uharfbuzz as hb

HERE = Path(__file__).resolve().parent
BRAND = HERE.parents[3] / 'brand' / 'assets'
MIXER = HERE.parents[1] / 'aloha-sound' / 'scripts' / 'mix.py'
W, H, FPS, SR = 1080, 1920, 30, 48000
BLUE, SUN, INK, WHITE = 0xFF055C85, 0xFFFCCF18, 0xFF10292D, 0xFFFFFFFF
NIGHT = 0xFF06222F               # the brand's deep sea blue, darkened, for the room behind the speaker
URL = 'alohamarketplace.app'
LOGO = BRAND / 'logo' / 'aloha-logo-stacked.png'
END = 2.6                        # end card, seconds
SNAP = 11                        # frames of a camera snap
LEAD = 4                         # a snap starts this many frames before the word, so its fastest frame is on the word
CAPY = 1470                      # centre of the captions: on the chest, inside Instagram's 4:5 crop
KEYSIZE, SIZE = 104, 74          # caption sizes: a line with a key word, a plain line
SAMP = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
SMOOTH = skia.SamplingOptions(skia.CubicResampler.Mitchell())
FIT = f'fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}'      # 4K and landscape recordings become 1080x1920

clamp = lambda t, a=0., b=1.: min(b, max(a, t))
out3 = lambda t: 1 - (1 - clamp(t)) ** 3
inout = lambda t: (lambda t: 4 * t ** 3 if t < .5 else 1 - (2 - 2 * t) ** 3 / 2)(clamp(t))


def back(t):
    t = clamp(t)
    return 1 + 2.4 * (t - 1) ** 3 + 1.4 * (t - 1) ** 2


# ---------- text: HarfBuzz places the Thai marks, Skia draws them ----------
FONTFILE = str(BRAND / 'fonts' / 'Kanit-SemiBold.ttf')
FACE = skia.Typeface.MakeFromFile(FONTFILE)
HBFONT = hb.Font(hb.Face(hb.Blob.from_file_path(FONTFILE)))
UPEM = HBFONT.face.upem


@lru_cache(None)
def shape(s, size):
    b = hb.Buffer()
    b.add_str(s)
    b.guess_segment_properties()
    hb.shape(HBFONT, b)
    k, x, gl, pos = size / UPEM, 0, [], []
    for i, p in zip(b.glyph_infos, b.glyph_positions):
        if i.codepoint == 0:
            raise SystemExit(f'Kanit has no glyph for something in {s!r}')
        gl.append(i.codepoint)
        pos.append(skia.Point(x + p.x_offset * k, -p.y_offset * k))
        x += p.x_advance * k
    f = skia.Font(FACE, size)
    f.setSubpixel(True)
    f.setEdging(skia.Font.Edging.kAntiAlias)
    tb = skia.TextBlobBuilder()
    tb.allocRunPos(f, gl, pos)
    return tb.make(), x


def paint(color, a=1.):
    return skia.Paint(Color=color, AntiAlias=True, Alphaf=a)


def blurred(color, a, r):
    p = paint(color, a)
    p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, r))
    return p


def text(c, s, x, y, size, color=WHITE, a=1., blur=0., shadow=.8, align='c'):
    """One line of text without a box. x is the centre, left or right edge; y is the baseline."""
    blob, w = shape(s, size)
    x -= {'c': w / 2, 'l': 0, 'r': w}[align]
    if shadow:
        for r, k, dy in ((26, .55, 4), (7, .7, 3)):
            c.drawTextBlob(blob, x, y + dy, blurred(0xFF021018, a * k * shadow, r * size / 90 + blur))
    c.drawTextBlob(blob, x, y, blurred(color, a, blur) if blur > .3 else paint(color, a))
    return w


def panel(c, x, y, w, h, r=30, color=WHITE, a=1., shadow=.45):
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)
    if shadow:
        c.drawRRect(rr.makeOffset(0, 12), blurred(0xFF000000, shadow * a, 22))
    c.drawRRect(rr, paint(color, a))


def pill(c, s, cx, cy, size=44, bg=BLUE, fg=WHITE, a=1., scale=1.):
    w, h = shape(s, size)[1] + size * 1.3, size * 1.62
    c.save()
    c.translate(cx, cy)
    c.scale(scale, scale)
    panel(c, -w / 2, -h / 2, w, h, h / 2.6, bg, a, .35)
    text(c, s, 0, size * .36, size, fg, a, shadow=0)
    c.restore()


# ---------- pictures ----------
@lru_cache(None)
def img(path):
    im = skia.Image.open(str(path))
    assert im, f'cannot open {path}'
    return im.withDefaultMipmaps()


def fill(c, im, r, focus=(.5, .5), zoom=1., fade=0.):
    """Fill r with a picture; the last `fade` pixels melt into what is below."""
    s = max(r.width() / im.width(), r.height() / im.height()) * zoom
    w, h = im.width() * s, im.height() * s
    x = min(r.left(), max(r.right() - w, r.centerX() - focus[0] * w))
    y = min(r.top(), max(r.bottom() - h, r.centerY() - focus[1] * h))
    c.saveLayer(r, paint(0xFF000000))
    c.clipRect(r, True)
    c.drawImageRect(im, skia.Rect.MakeXYWH(x, y, w, h), SAMP)
    if fade:
        p = skia.Paint(BlendMode=skia.BlendMode.kDstIn)
        p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, r.bottom() - fade), skia.Point(0, r.bottom())], [0xFF000000, 0x00000000]))
        c.drawRect(r, p)
    c.restore()


def card(c, im, cx, cy, w, a=1., pad=(44, 36), tilt=0.):
    """A logo on a white card, popping in."""
    h, s = w * im.height() / im.width(), back(a)
    if s <= 0:
        return
    c.save()
    c.translate(cx, cy)
    c.rotate(tilt)
    c.scale(s, s)
    panel(c, -w / 2 - pad[0], -h / 2 - pad[1], w + 2 * pad[0], h + 2 * pad[1], 34)
    c.drawImageRect(im, skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), SAMP)
    c.restore()


def rgba(b):
    return skia.Image.fromarray(np.frombuffer(b, np.uint8).reshape(H, W, 4), colorType=skia.kRGBA_8888_ColorType, copy=True)


def alpha(a):
    return skia.Image.fromarray(np.ascontiguousarray(a), colorType=skia.kAlpha_8_ColorType)


def run(*a, **k):
    return subprocess.run([str(x) for x in a], capture_output=True, check=True, **k)


def samples(path, rate=SR):
    return np.frombuffer(run('ffmpeg', '-v', 'error', '-i', path, '-vn', '-ac', '1', '-ar', rate, '-af', 'aresample=async=1:first_pts=0', '-f', 'f32le', '-').stdout, np.float32)


def grab(src, sec):
    return rgba(run('ffmpeg', '-v', 'error', '-ss', f'{max(0, sec):.3f}', '-i', src, '-frames:v', '1', '-vf', FIT.split(',', 1)[1], '-f', 'rawvideo', '-pix_fmt', 'rgba', '-').stdout)


def listen(edit, step, *a):
    subprocess.run([os.environ['TALK_LISTEN'], str(HERE / 'listen.py'), str(edit), step, *map(str, a)], check=True)


class Film:
    def __init__(self, edit, name):
        self.edit, self.name = Path(edit), name
        sys.path.insert(0, str(self.edit / 'plans'))
        self.P = P = importlib.import_module(name)
        self.dir = self.edit / 'build' / name
        (self.dir / 'sound').mkdir(parents=True, exist_ok=True)
        self.src = self.edit.parent / 'raw' / P.SRC
        assert self.src.exists(), f'no recording at {self.src}'
        self.cuts, n = [], 0
        for a, b in self.keep():
            self.cuts.append((a, b, n))
            n += b - a
        self.body, self.total = n, n + round(END * FPS)
        self.shots = [(0 if i == 0 else max(0, self.out(s[0]) - (0 if s[1] in ('cut', 'film') else LEAD)), s[1], s[2] if len(s) > 2 else {}) for i, s in enumerate(P.SHOTS)]
        for (a, *_), (b, *_), s in zip(self.shots, self.shots[1:], P.SHOTS[1:]):
            assert b - a > SNAP, f'the shot at {s[0]} s starts {(b - a) / FPS:.2f} s after the one before it: leave at least {(SNAP + 1) / FPS:.1f} s'
        self.caps = self.captions()

    @property
    def matte(self):
        if not hasattr(self, '_matte'):
            f = self.dir / 'cutout.npy'
            assert f.exists(), f'no speaker cut-out yet: run the step cutout for {self.name}'
            self._matte = np.load(f, mmap_mode='r')
            self.mrow = {int(f): i for i, f in enumerate(np.load(self.dir / 'cutout.idx.npy'))}
            k = np.clip((np.arange(256) / 255. - .30) / .62, 0, 1)
            self.lut = (k * k * (3 - 2 * k) * 255).astype(np.uint8)      # pull the edge in, so no light wall shows around the hair
        return self._matte

    # ---------- time ----------
    def keep(self):
        """The plan's pieces, with every silence inside them longer than TIGHT seconds shortened to HOLD."""
        tight, hold = getattr(self.P, 'TIGHT', .26), getattr(self.P, 'HOLD', .13)
        f, key = self.dir / 'keep.json', json.dumps([self.P.SRC, self.P.KEEP, tight, hold])
        if f.exists():
            d = json.loads(f.read_text())
            if d['key'] == key:
                return [tuple(x) for x in d['keep']]
        x, h = samples(self.src), SR // 100
        lv = 20 * np.log10(np.sqrt((x[:len(x) // h * h].reshape(-1, h) ** 2).mean(1)) + 1e-6)
        out = []
        for s in self.P.KEEP:
            a, b, pre, post = s if len(s) == 4 else (*s, .05, .10)
            a, b = max(0, a - pre), b + post
            v = lv[int(a * 100):int(b * 100)]
            quiet = v < max(-52, np.percentile(v, 90) - 34)
            i, cuts = 0, []
            while i < len(v):
                j = i
                while j < len(v) and quiet[j]:
                    j += 1
                if j - i > 100 * tight and i > 4 and j < len(v) - 4:
                    cuts.append((a + (i + hold * 60) / 100, a + (j - hold * 40) / 100))
                i = max(j, i + 1)
            for p, q in cuts:
                out.append((round(a * FPS), round(p * FPS)))
                a = q
            out.append((round(a * FPS), round(b * FPS)))
        out = [(max(a, out[i - 1][1]) if i else a, b) for i, (a, b) in enumerate(out)]
        assert all(b > a for a, b in out), 'two pieces of KEEP overlap'
        f.write_text(json.dumps({'key': key, 'keep': out}))
        return out

    def out(self, t):
        """Recording second -> frame of the finished video."""
        f = round(t * FPS)
        for a, b, n in self.cuts:
            if f < b:
                return n + (0 if f - a <= 2 else f - a)
        raise SystemExit(f'{self.name}: {t} s is after the last kept piece')

    def source(self, n):
        for a, b, o in self.cuts:
            if n < o + b - a:
                return a + n - o

    def when(self, t):
        """Finished second of: a recording second, 'end', 'end+0.3', or ('cap', caption number, word number)."""
        if isinstance(t, str):
            return self.body / FPS + float(t[3:] or 0)
        if isinstance(t, tuple):
            return [w for l in self.caps[t[1]][2] for w in l][t[2]][2] / FPS
        return self.out(t) / FPS

    # ---------- captions ----------
    def captions(self):
        """[(first frame, last frame, [[(word, key, frame), ...], ...lines])]"""
        said = lambda caps: ' '.join(re.sub(r'[*|]', '', x).replace('/', ' ') for x in caps)
        lines = [[t, re.sub(r'\s+', ' ', said(caps)).strip()] for t, *caps in self.P.CAPS]
        json.dump({'src': str(self.src), 'keep': [s[:2] for s in self.P.KEEP], 'lines': lines,
                   'spans': [[round((s[0] - (s[2] if len(s) == 4 else .05) - .04) * FPS), round((s[1] + (s[3] if len(s) == 4 else .10) + .04) * FPS)] for s in self.P.KEEP]},
                  open(self.dir / 'job.json', 'w'), ensure_ascii=False)
        f = self.dir / 'words.json'
        if not f.exists() or [[w['t'], w['text']] for w in json.loads(f.read_text())] != lines:
            listen(self.edit, 'words', self.name)
        res = []
        for (t0, *caps), rec in zip(self.P.CAPS, json.loads(f.read_text())):
            full, pos = ''.join(w for w, *_ in rec['al']), 0
            at = [s for w, s, *_ in rec['al'] for _ in w]
            for t in caps:
                rows = []
                for line in t.split('/'):
                    row, key = [], False
                    for part in line.split('|'):
                        k = key or part.startswith('*')
                        key = k and not part.endswith('*')
                        word = part.strip('*')
                        if not word:
                            continue
                        j = full.find(word.strip(), pos)
                        if j < 0:
                            raise SystemExit(f'{self.name}: caption word {word!r} is not in the timed line {full!r}')
                        pos = j + len(word.strip())
                        row.append((word, k, self.out(max(t0, at[min(j, len(at) - 1)]))))
                    rows.append(row)
                res.append([rows[0][0][2], None, rows])
        for i, r in enumerate(res):
            nxt = res[i + 1][0] if i + 1 < len(res) else self.body
            if nxt <= r[0]:
                raise SystemExit(f'{self.name}: caption {i} starts at {r[0] / FPS:.2f} s, the next at {nxt / FPS:.2f} s: join them')
            r[1] = min(nxt, max(w[2] for l in r[2] for w in l) + 34)
        return res

    def caption(self, c, n, y):
        for a, b, lines in self.caps:
            if not a <= n < b:
                continue
            sizes = [KEYSIZE if any(k for _, k, _ in l) else SIZE for l in lines]
            for i, l in enumerate(lines):
                w = sum(shape(t, sizes[i] if k else min(sizes[i], SIZE))[1] for t, k, _ in l)
                sizes[i] = (sizes[i], min(1, 900 / w))
            hs = [s * q * 1.32 for s, q in sizes]
            base, fade = y - sum(hs) / 2, clamp((b - n) / 3)
            for l, (s, q), h in zip(lines, sizes, hs):
                ws = [shape(t, (s if k else min(s, SIZE)) * q)[1] for t, k, _ in l]
                x = W / 2 - sum(ws) / 2
                for (t, k, f), w in zip(l, ws):
                    u = 1. if a == 0 else (n - f + 2) / 5       # the first caption is whole on frame 0: that frame is the cover
                    if u > 0:
                        e = out3(u)
                        text(c, t, x, base + h * .80 + 22 * (1 - e), (s if k else min(s, SIZE)) * q, SUN if k else WHITE, e * fade, 9 * (1 - e), align='l')
                    x += w
                base += h

    # ---------- camera ----------
    def pose(self, j, m):
        """scale, x, y of the speaker's frame in shot j at frame m, with the slow drift through the shot."""
        t0, mode, o = self.shots[j]
        end = self.shots[j + 1][0] if j + 1 < len(self.shots) else self.body
        k = clamp((m - t0) / max(1, end - t0))
        fx, hair, chin = o.get('face', self.P.FACE)
        s, target = {'in': (1.36 - .05 * k, None), 'pic': (1.045 + .02 * k, getattr(self.P, 'PICY', 600))}.get(mode, (1.12 + .05 * k, None))
        x = min(0, max(W - W * s, W / 2 - fx * s))
        y = (target - hair * s) if target is not None else 800 - (hair + chin) / 2 * s
        return s, x, max(H - H * s, y) if target is None or target - hair * s < 0 else y

    def camera(self, n):
        i = max(j for j, s in enumerate(self.shots) if s[0] <= n)
        now, hard = self.pose(i, n), ('cut', 'film')
        if i and self.shots[i - 1][1] not in hard and self.shots[i][1] not in hard and 'face' not in self.shots[i][2]:
            u = inout((n - self.shots[i][0]) / SNAP)
            if u < 1:
                now = tuple(p + (q - p) * u for p, q in zip(self.pose(i - 1, self.shots[i][0]), now))
        if i == 0:                                       # the first frame is already moving: a quick settle, as in the reels
            u = 1 - out3(n / 9)
            s = 1 + .10 * u
            now = (now[0] * s, (now[1] - W / 2) * s + W / 2, (now[2] - 900) * s + 900)
        return i, now

    # ---------- the picture ----------
    def scene(self, c, n, fr, i, cam):
        s, x, y = cam
        r, full = skia.Rect.MakeXYWH(x, y, W * s, H * s), skia.Rect.MakeWH(W, H)
        c.drawRect(full, paint(0xFF31474E))
        c.drawImageRect(fr, r, SAMP)
        c.drawRect(full, paint(NIGHT, .60))
        p = skia.Paint()
        p.setShader(skia.GradientShader.MakeRadial(skia.Point(W / 2, y + self.shots[i][2].get('face', self.P.FACE)[1] * s + 260), 900, [0x66107FB4, 0x00055C85]))
        c.drawRect(full, p)
        self.behind(c, n, i)
        c.saveLayer(None, None)
        c.drawImageRect(fr, r, SAMP)
        c.drawImageRect(self.edge, r, SMOOTH, paint(0xFF0A0F12))
        c.drawImageRect(self.mask, r, SMOOTH, skia.Paint(BlendMode=skia.BlendMode.kDstIn))
        c.restore()

    def behind(self, c, n, i):
        """Pictures behind the speaker: the current shot's, and the last one while it leaves."""
        for j in (i - 1, i):
            if j < 0 or self.shots[j][1] != 'pic':
                continue
            t0, _, o = self.shots[j]
            gone = 0.
            if j < i:
                m = n - self.shots[i][0]
                if m >= SNAP:
                    continue
                gone = 0. if 'photo' in self.shots[i][2] or 'pair' in self.shots[i][2] else inout(m / SNAP)     # a new photo covers the old one
            d, k, hgt = 1 - (1. if t0 == 0 else out3((n - t0) / (SNAP + 1))), (n - t0) / 90, o.get('height', 1180)
            side = o.get('from', 'top')
            c.save()
            c.translate({'left': -W * d, 'right': W * d}.get(side, 0), (-1150 * d if side == 'top' else 0) - 1150 * gone)
            if 'photo' in o:
                fill(c, self.asset(o['photo']), skia.Rect.MakeLTRB(-4, -4, W + 4, hgt), o.get('focus', (.5, .5)), (1.03 + .05 * k) * o.get('zoom', 1), min(380, hgt * .32))
            for q, (ph, fo) in enumerate(o.get('pair', [])):
                v = 1 if q == 0 else out3((n - self.out(o['second']) + 3) / 9)
                if v > 0:
                    fill(c, self.asset(ph), skia.Rect.MakeXYWH(q * W / 2 + (4 if q else -4), -4 - 900 * (1 - v), W / 2, hgt), fo, 1.03 + .05 * k, 380)
            if o.get('dim'):
                g, q = skia.Paint(), int(255 * o['dim'])
                g.setShader(skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, hgt)], [skia.ColorSetA(NIGHT, q), skia.ColorSetA(NIGHT, q * 3 // 4), skia.ColorSetA(NIGHT, 0)], [0, .5, 1]))
                c.drawRect(skia.Rect.MakeWH(W, hgt), g)
            for f in o.get('draw', []):
                f(self, c, n, t0)
            c.restore()

    def front(self, c, n, i):
        t0, _, o = self.shots[i]
        g = skia.Paint()
        g.setShader(skia.GradientShader.MakeLinear([skia.Point(0, 1180), skia.Point(0, H)], [0x0006222F, 0x9006222F, 0xD006222F], [0, .43, 1]))
        c.drawRect(skia.Rect.MakeLTRB(0, 1180, W, H), g)
        for f in o.get('over', []):
            f(self, c, n, t0)
        for t in getattr(self.P, 'LEAKS', []):
            m = n - self.out(t) + 4
            if 0 <= m < 13:
                u = m / 12
                k, p = math.sin(math.pi * u), skia.Paint(BlendMode=skia.BlendMode.kScreen)
                p.setShader(skia.GradientShader.MakeRadial(skia.Point(W * (1.25 - 1.5 * u), 700), 1250, [skia.ColorSetA(0xFFFFF3C4, int(250 * k)), skia.ColorSetA(SUN, int(190 * k)), 0x00FCCF18], [0, .45, 1]))
                c.drawRect(skia.Rect.MakeWH(W, H), p)
        for t1, t2, s, y in getattr(self.P, 'CHIPS', []):
            p, q = self.out(t1), self.out(t2)
            if p <= n < q:
                u = clamp(min((n - p) / 7, (q - n) / 4))
                pill(c, s, W / 2, y, 38, WHITE, INK, u, .8 + .2 * u)
        self.caption(c, n, getattr(self.P, 'CAPY', CAPY))

    def asset(self, name):
        return img(self.edit / 'assets' / name)

    def draw(self, c, n, fr):
        if n >= self.body:
            return self.endcard(c, n - self.body)
        i, cam = self.camera(n)
        t0, mode, o = self.shots[i]
        if mode in ('cut', 'film'):                      # the whole screen: a photo, or the recording as it was filmed
            z = (1.16 - .13 * out3((n - t0) / 9)) + .05 * (n - t0) / 90
            fill(c, self.asset(o['photo']) if mode == 'cut' else fr, skia.Rect.MakeWH(W, H), o.get('focus', (.5, .5)), z)
            return self.front(c, n, i)
        M = self.matte
        m = np.array(M[self.mrow[self.source(n)]])
        self.mask, e = alpha(self.lut[m]), m
        for d in (2, -2):                                # the outer edge a little darker: no light from the real wall on the hair
            e = np.minimum(np.minimum(e, np.roll(m, d, 0)), np.roll(m, d, 1))
        self.edge = alpha(((255 - self.lut[e]).astype(np.uint16) * 45 // 100).astype(np.uint8))
        j, nxt = self.camera(min(self.body - 1, n + 1))
        fast = abs(nxt[0] - cam[0]) * 900 + abs(nxt[2] - cam[2]) if n < self.body - 1 else 0
        steps = int(clamp(fast / 14, 1, 5)) if j == i else 1
        self.scene(c, n, fr, i, cam)
        for q in range(1, steps):                        # motion blur: the frame is the average of where the camera goes
            c.saveLayer(None, paint(0xFF000000, 1 / (q + 1)))
            self.scene(c, n, fr, i, tuple(a + (b - a) * q / steps for a, b in zip(cam, nxt)))
            c.restore()
        self.front(c, n, i)

    def endcard(self, c, n):
        """The logo as it is, one call to action, the address. Never recolour, tilt or decorate the logo."""
        t, w = n / FPS, 560
        c.drawRect(skia.Rect.MakeWH(W, H), paint(WHITE))
        h, s = w * img(LOGO).height() / img(LOGO).width(), 1.22 - .22 * out3(t / .3)
        c.save()
        c.translate(W / 2, 470 + h / 2)
        c.scale(s, s)
        c.drawImageRect(img(LOGO), skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), SAMP)
        c.restore()
        if t > .30:
            q = 66
            while shape(self.P.CTA, q)[1] > 820:
                q -= 2
            tw, th, z = shape(self.P.CTA, q)[1] + 120, q * 1.34 + 52, .8 + .2 * back((t - .30) / .28)
            c.save()
            c.translate(W / 2, 470 + h + 150)
            c.scale(z, z)
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-tw / 2, -th / 2, tw, th), 80, 80), paint(SUN))
            c.drawTextBlob(shape(self.P.CTA, q)[0], -(tw - 120) / 2, -th / 2 + 26 + q, paint(INK))
            c.restore()
        if t > .60:
            c.drawTextBlob(shape(URL, 58)[0], W / 2 - shape(URL, 58)[1] / 2, 470 + h + 320 - 58 * .67 + 58, paint(BLUE))

    # ---------- steps ----------
    def prep(self):
        x, y = samples(self.src), np.zeros(self.total * SR // FPS, np.float32)
        f = int(.010 * SR)
        r = np.linspace(0, 1, f, dtype=np.float32)
        for a, b, o in self.cuts:
            p = x[a * SR // FPS:b * SR // FPS].copy()
            p[:f] *= r
            p[-f:] *= r[::-1]
            y[o * SR // FPS:o * SR // FPS + len(p)] = p
        with wave.open(str(self.dir / 'voice.wav'), 'wb') as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(SR)
            w.writeframes((np.clip(y, -1, 1) * 32767).astype('<i2').tobytes())
        cues, k = [], 0
        for j, (t0, mode, o) in enumerate(self.shots):   # every camera move has its own air: big for a picture, small for a zoom
            if j == 0 or o.get('quiet'):
                continue
            big_ = mode in ('pic', 'cut', 'film')
            names = self.P.AIR['big' if big_ else 'small']
            cues.append([names[k % len(names)], round((t0 + (1 if mode in ('cut', 'film') else SNAP * .45)) / FPS, 3), o.get('air', 0) + (-1 if big_ else -5)])
            k += 1
        cues += [[nm, round(self.when(t) + d, 3), g] for nm, t, d, g in self.P.CUES]
        cues.sort(key=lambda q: q[1])
        lost = {c[0] for c in cues} - set(self.P.SOUNDS)
        assert not lost, f'CUES or AIR use sounds that SOUNDS does not have: {sorted(lost)}'
        d = {'seconds': round(self.total / FPS, 3), 'voice': 'voice.wav', 'sounds': 'sound', 'fx': [-23, -7], 'effect_at_start': True, 'cues': cues}
        if (self.dir / 'music.wav').exists():
            d.update(music='music.wav', music_lufs=getattr(self.P, 'MUSIC_LUFS', -30))
        json.dump(d, open(self.dir / 'cues.json', 'w'), indent=1)
        g = [b[0] - a[0] for a, b in zip(self.shots, self.shots[1:])] + [self.body - self.shots[-1][0]]
        print(f'{self.name}: {len(x) / SR:.1f} s -> {self.total / FPS:.1f} s ({self.body / FPS:.1f} + end card), {len(self.cuts)} pieces, {len(self.shots)} shots, longest {max(g) / FPS:.1f} s, {len(cues)} sounds, music: {"yes" if "music" in d else "not made yet"}')
        print('shots', ' '.join(f'{s[0] / FPS:.1f}{s[1]}' for s in self.shots))
        print('cues', ' '.join(f'{a}@{b:.2f}' for a, b, _ in cues))
        print('captions'), [print(f'  {i:2} {a / FPS:6.2f}  ' + ' / '.join(''.join(w for w, *_ in l) for l in ls)) for i, (a, b, ls) in enumerate(self.caps)]

    def stills(self, path, *secs):
        if secs:
            ns = [min(self.total - 1, round(float(s) * FPS)) for s in secs]
        else:
            ns = sorted({0} | {min(b - 4, max(w[2] for l in ls for w in l) + 7) for a, b, ls in self.caps}) + [self.total - 5]
        with ThreadPoolExecutor(3) as ex:
            fr = list(ex.map(lambda n: grab(self.src, (self.source(n) - .5) / FPS) if n < self.body else None, ns))
        cols = min(8, len(ns))
        tw, th = (270, 480) if len(ns) > 8 else (480, 853)
        sheet = skia.Surface(cols * tw, th * -(-len(ns) // cols))
        sc = sheet.getCanvas()
        sc.clear(0xFF333333)
        for j, (n, f) in enumerate(zip(ns, fr)):
            s = skia.Surface(W, H)
            self.draw(s.getCanvas(), n, f)
            r = skia.Rect.MakeXYWH(j % cols * tw, j // cols * th, tw - 6, th - 6)
            sc.drawImageRect(s.makeImageSnapshot().withDefaultMipmaps(), r, SAMP)
            sc.drawString(f'{n / FPS:.1f}', r.left() + 6, r.bottom() - 8, skia.Font(FACE, 22), paint(0xFFFF3333))
        sheet.makeImageSnapshot().save(path, skia.kJPEG)
        print(path, len(ns), 'frames')

    def render(self, path, part, parts):
        a0, b0 = (round(self.total * (int(part) + q) / int(parts)) for q in (0, 1))
        spans = []
        for f in (self.source(n) for n in range(a0, min(b0, self.body))):
            if spans and f == spans[-1][1] + 1:
                spans[-1][1] = f
            else:
                spans.append([f, f])
        dec = None
        if spans:
            sel = '+'.join(f'between(t\\,{(a - .5) / FPS:.5f}\\,{(b + .5) / FPS:.5f})' for a, b in spans)
            head, tail = FIT.split(',', 1)
            dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-threads', '2', '-i', str(self.src), '-an', '-vf', f"{head},select='{sel}',{tail}", '-fps_mode', 'passthrough', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-'], stdout=subprocess.PIPE, bufsize=W * H * 4)
        enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-threads', '2',
                                '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-movflags', '+faststart', path], stdin=subprocess.PIPE)
        buf = np.zeros((H, W, 4), np.uint8)
        c = skia.Surface(buf, colorType=skia.kRGBA_8888_ColorType)
        cv = c.getCanvas()
        for n in range(a0, b0):
            fr = None
            if n < self.body:
                b = dec.stdout.read(W * H * 4)
                if len(b) != W * H * 4:
                    raise SystemExit(f'{self.name}: the recording ran out at frame {n} of {self.body}')
                fr = rgba(b)
            cv.clear(0xFF000000)
            self.draw(cv, n, fr)
            enc.stdin.write(buf.tobytes())
        left = len(dec.stdout.read()) if dec else 0
        enc.stdin.close()
        if enc.wait() or left:
            raise SystemExit(f'{path}: something went wrong, {left} bytes of the recording left over')

    def picture(self):
        t, d = time.time(), self.dir
        self.matte
        ps = [subprocess.Popen([sys.executable, str(HERE / 'talk.py'), str(self.edit), 'render', self.name, str(d / f'p{i}.mp4'), str(i), '2']) for i in (0, 1)]
        if any([p.wait() for p in ps]):
            raise SystemExit('a half did not render')
        (d / 'parts.txt').write_text("file 'p0.mp4'\nfile 'p1.mp4'\n")
        run('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', d / 'parts.txt', '-c', 'copy', '-movflags', '+faststart', d / 'picture.mp4')
        for f in ('p0.mp4', 'p1.mp4', 'parts.txt'):
            (d / f).unlink()
        n = int(run('ffprobe', '-v', 'error', '-select_streams', 'v', '-count_packets', '-show_entries', 'stream=nb_read_packets', '-of', 'csv=p=0', d / 'picture.mp4').stdout.split()[0].strip(b','))
        assert n == self.total, f'the picture has {n} frames, the plan {self.total}'
        print(f'{self.name}: {n} frames drawn in {time.time() - t:.0f} s')

    def sounds(self):
        """Make what changed in SOUNDS: name -> (earshot id, seed[, keep only this many seconds])."""
        out, log = self.dir / 'sound', self.dir / 'sound' / 'made.json'
        made = json.loads(log.read_text()) if log.exists() else {}

        def one(it):
            n, spec = it
            f = out / f'{n}.wav'
            if made.get(n, {}).get('spec') == list(spec) and f.exists():
                return n, made[n]
            r = subprocess.run(['earshot', 'make', '--sound', spec[0], '--seed', str(spec[1]), '-o', str(f)], capture_output=True, text=True)
            if r.returncode == 0 and len(spec) > 2:
                t = out / f'{n}-cut.wav'
                run('ffmpeg', '-v', 'error', '-y', '-i', f, '-af', f'atrim=0:{spec[2]},afade=t=out:st={spec[2] * .6}:d={spec[2] * .4:.2f}', t)
                t.replace(f)
            line = (r.stdout.strip().splitlines() or [r.stderr[-200:]])[0]
            return n, {'spec': list(spec), 'ok': r.returncode == 0 and 'clean' in line, 'said': line[:140]}

        with ThreadPoolExecutor(2) as ex:
            made = dict(ex.map(one, self.P.SOUNDS.items()))
        json.dump(made, open(log, 'w'), indent=1)
        for n, m in made.items():
            print('OK ' if m['ok'] else 'BAD', n, m['said'])
        for f in out.glob('*.wav'):
            if f.stem not in made:
                f.unlink()                               # made by this step for an earlier plan
        if not all(m['ok'] for m in made.values()):
            raise SystemExit('do not use the BAD ones: choose another id (earshot sounds --search "...")')

    def version(self, v=None):
        have = [int(m[1]) for f in self.edit.glob(f'{self.name}_v*.mp4') if (m := re.fullmatch(re.escape(self.name) + r'_v(\d+)', f.stem))]
        return int(v.strip('v')) if v else max(have, default=0)

    def finish(self, v=None):
        d = self.dir
        plan = self.edit / 'plans' / f'{self.name}.py'
        if (d / 'picture.mp4').stat().st_mtime < plan.stat().st_mtime:
            print('LOOK the plan is newer than the picture: if SHOTS, CAPS, CHIPS, LEAKS, FACE or KEEP changed, run picture again')
        print(run(sys.executable, MIXER, d / 'cues.json', d / 'mix', text=True).stdout.strip())
        f = self.edit / f'{self.name}_v{self.version(v) if v else self.version() + 1}.mp4'
        run('ffmpeg', '-v', 'error', '-y', '-i', d / 'picture.mp4', '-i', d / 'mix' / 'mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', f)      # no -shortest: it cuts the last frames off
        print('saved', f)

    def check(self, v=None):
        f, look = self.edit / f'{self.name}_v{self.version(v)}.mp4', []
        s = json.loads(run('ffprobe', '-v', 'error', '-count_packets', '-show_entries', 'stream=codec_name,width,height,r_frame_rate,nb_read_packets,pix_fmt', '-of', 'json', f).stdout)['streams']
        print(f.name, ', '.join(f"{q['codec_name']} {q.get('width', '')}x{q.get('height', '')} {q['r_frame_rate']} {q.get('pix_fmt', '')} {q['nb_read_packets']}" for q in s))
        if int(s[0]['nb_read_packets']) != self.total:
            look.append(f"{s[0]['nb_read_packets']} frames, the plan has {self.total}: the picture is from an older plan")
        e = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', str(f), '-vf', 'scale=270:-2,blackdetect=d=0.03:pix_th=0.06,freezedetect=n=-60dB:d=0.4', '-af', 'ebur128=peak=true:framelog=quiet', '-f', 'null', '-'], capture_output=True, text=True).stderr
        lufs, peak = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', e)[-1]), float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', e)[-1])
        black, stuck = re.findall(r'black_start:(\S+)', e), [t for t in re.findall(r'freeze_start: (\S+)', e) if float(t) < self.body / FPS]
        print(f'  loudness {lufs} LUFS, peak {peak} dB, black frames: {black or "none"}, stuck before the end card: {stuck or "none"}')
        if abs(lufs + 14) > .6 or peak > -1:
            look.append('loudness should be about -14 LUFS with a peak under -1 dB')
        look += [f'black at {t} s' for t in black] + [f'the picture stands still at {t} s' for t in stuck]
        rec, x, off = samples(self.src, 16000), samples(f, 16000), []
        for a, b, o in self.cuts:                        # where in the recording does each piece of sound sit, against its picture
            n = min(b - a, 60)
            if n >= 24:
                y, c = x[int((o + 3) / 30 * 16000):int((o + n - 3) / 30 * 16000)], int((a + 3) / 30 * 16000)
                w = rec[max(0, c - 3200):c + len(y) + 3200]
                k = np.fft.irfft(np.fft.rfft(w, 2 ** 18) * np.conj(np.fft.rfft(y, 2 ** 18)))[:6400]
                off.append((np.argmax(k) - min(c, 3200)) / 16)
        print(f'  sound against lips: {np.median(off):.0f} ms, {min(off):.0f} to {max(off):.0f} over {len(off)} pieces')
        if max(map(abs, off)) > 40:
            look.append('sound and lips are more than 40 ms apart somewhere')
        with wave.open(str(self.dir / 'voice.wav')) as w:
            vo = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768.
        db = lambda a: 20 * np.log10(np.sqrt((a ** 2).mean()) + 1e-6)
        say = lambda ls: ''.join(w for l in ls for w, *_ in l)
        dur = [(b - a) / FPS for a, b, _ in self.caps]
        print(f'  {len(self.caps)} captions, on screen {min(dur):.2f} to {max(dur):.2f} s')
        look += [f'caption at {a / FPS:.1f} s starts in silence: {say(ls)}' for a, b, ls in self.caps if db(vo[int(a / FPS * SR):int((a / FPS + .3) * SR)]) < -38]
        look += [f'caption at {a / FPS:.1f} s is up for only {(b - a) / FPS:.2f} s: {say(ls)}' for a, b, ls in self.caps if (b - a) / FPS < .40]
        ends = [s[0] for s in self.shots[1:]] + [self.body]
        look += [f'no camera change for {(b - s[0]) / FPS:.1f} s from {s[0] / FPS:.1f} s' for s, b in zip(self.shots, ends) if (b - s[0]) / FPS > 4.5]
        when = [[self.out(l[0]) / FPS, (self.out(self.P.CAPS[i + 1][0]) if i + 1 < len(self.P.CAPS) else self.body) / FPS] for i, l in enumerate(self.P.CAPS)]
        json.dump(when, open(self.dir / 'when.json', 'w'))
        print('\n'.join('LOOK ' + q for q in look) or '  nothing to fix in the measurements', flush=True)
        listen(self.edit, 'clear', self.name, f)


def frame(src, sec, path):
    """One frame of the recording with a grid, to read FACE = (face centre x, top of hair y, chin y)."""
    s = skia.Surface(W, H)
    c = s.getCanvas()
    c.drawImageRect(grab(src, float(sec)), skia.Rect.MakeWH(W, H), SAMP)
    for v in range(100, H, 100):
        c.drawLine(0, v, W, v, paint(0xFFFF3333 if v % 500 == 0 else 0xFFFFFFFF, .7))
        c.drawString(str(v), 6, v - 6, skia.Font(FACE, 30), paint(SUN))
        if v < W:
            c.drawLine(v, 0, v, H, paint(0xFFFF3333 if v % 500 == 0 else 0xFFFFFFFF, .7))
            c.drawString(str(v), v + 4, 34, skia.Font(FACE, 30), paint(SUN))
    s.makeImageSnapshot().save(path, skia.kJPEG)
    print(path)


# ---------- drawings a plan puts in 'over' (in front) or 'draw' (behind the speaker). Times are recording seconds. ----------
def logo(path, cx, cy, w, at=None, tilt=0.):
    """A real logo on a white card; w is the logo's own width."""
    def f(F, c, n, t0):
        card(c, F.asset(path), cx, cy, w, 1 if n == 0 or (t0 == 0 and at is None) else (n - (F.out(at) if at else t0 + 5)) / FPS / .28, tilt=tilt)
    return f


def label(s, cx, cy, at=None, size=46, bg=BLUE, fg=WHITE):
    """A small pill: a name, a year, a fact."""
    def f(F, c, n, t0):
        m = n - (F.out(at) if at else t0 + 6)
        if m >= 0 or t0 == 0 and at is None:
            u = 1 if t0 == 0 and at is None else m / 8
            pill(c, s, cx, cy, size, bg, fg, clamp(u * 2), .6 + .4 * back(u))
    return f


def big(s, cx, y, size=300, at=None, color=WHITE, a=1.):
    """A huge word or number; use it in 'draw', behind the speaker."""
    def f(F, c, n, t0):
        m = n - (F.out(at) if at else t0 + 3)
        if m >= 0 or t0 == 0 and at is None:
            e = 1 if t0 == 0 and at is None else out3(m / 8)
            text(c, s, cx, y + 60 * (1 - e), size, color, a * e, 14 * (1 - e))
    return f


def count(a, b, t1, t2, fmt, cx, y, size=230, color=SUN):
    """A number that runs from a to b between two seconds and lands with a small bump; fmt turns the number into text."""
    def f(F, c, n, t0):
        p, q = F.out(t1), F.out(t2)
        if n < p - 4:
            return
        u = clamp((n - p) / max(1, q - p))
        z = 1 + .16 * math.exp(-max(0, n - q) / 4) if n >= q else 1
        c.save()
        c.translate(cx, y)
        c.scale(z, z)
        text(c, fmt(b if u >= 1 else a + (b - a) * (1 - (1 - u) ** 2.2)), 0, 0, size, color, clamp((n - p + 4) / 5))
        c.restore()
    return f


def bubble(s, x, y, at, till=None, me=True, size=54, right=False):
    """A chat bubble; with `till` its words (split by |) are typed between the two times. Give each typed word a key sound."""
    def f(F, c, n, t0):
        p = max(F.out(at), t0 + 6)                       # not before the last photo has left
        if n < p:
            return
        words = s.split('|')
        shown = ''.join(words[:int(clamp((n - p) / max(1, F.out(till) - p) * len(words) + 1, 1, len(words)))] if till else words)
        w, h, e = shape(''.join(words), size)[1] + 76, size * 1.95, max(.01, back((n - p) / 8))
        c.save()
        c.translate(x + (w if right else 0), y + h)
        c.scale(e, e)
        c.translate(-(w if right else 0), -h)
        panel(c, 0, 0, w, h, 44, BLUE if me else WHITE)
        text(c, shown, 38, h * .66, size, WHITE if me else INK, shadow=0, align='l')
        if till and n < F.out(till) + 6 and n // 7 % 2 == 0:
            c.drawRect(skia.Rect.MakeXYWH(42 + shape(shown, size)[1], h * .24, 5, h * .52), paint(WHITE if me else INK))
        c.restore()
    return f


def title(lines, y=360, size=104, lead=1.2):
    """The hook, whole from the first frame; it leaves upwards at the end of its shot. Each line: [(text or logo.png, is it the key), ...]"""
    def f(F, c, n, t0):
        u = inout((n - F.shots[[s[0] for s in F.shots].index(t0) + 1][0] + 7) / 7)
        for i, l in enumerate(lines):
            q = size
            while True:
                ws = [shape(t, q)[1] if not t.endswith('.png') else q * 1.05 * F.asset(t).width() / F.asset(t).height() * .72 + q * .5 for t, _ in l]
                if sum(ws) <= 960:
                    break
                q -= 2
            x, base = W / 2 - sum(ws) / 2, y + i * size * lead - 260 * u
            for (t, key), w in zip(l, ws):
                if t.endswith('.png'):
                    h = q * 1.05 * .72
                    panel(c, x + q * .16, base - q * .88, w - q * .20, q * 1.12, 22, WHITE, 1 - u)
                    c.drawImageRect(F.asset(t), skia.Rect.MakeXYWH(x + q * .32, base - q * .88 + (q * 1.12 - h) / 2, w - q * .5, h), SAMP, paint(0xFF000000, 1 - u))
                else:
                    text(c, t, x, base, q, SUN if key else WHITE, 1 - u, 6 * u, shadow=1, align='l')
                x += w
    return f


def button(before, after, cx, cy, at, press, size=58, w=560):
    """A button that a finger presses: text and colour change on the press. For the one call to action."""
    def f(F, c, n, t0):
        p, q = F.out(at), F.out(press)
        if n < p:
            return
        h, done = size * 2.0, n >= q
        z = max(.01, back((n - p) / 9) * (1 - .10 * math.exp(-((n - q) / 2.4) ** 2)))
        c.save()
        c.translate(cx, cy)
        c.scale(z, z)
        panel(c, -w / 2, -h / 2, w, h, h / 2, SUN if done else WHITE)
        text(c, after if done else before, 0, size * .36, size, INK, shadow=0)
        c.restore()
        if n < q + 26:                                   # the finger
            u, k = inout((n - p - 4) / max(1, q - p - 4)), clamp((q + 26 - n) / 8)
            fx, fy, r = cx + w * .30 + 260 * (1 - u), cy + 34 + 210 * (1 - u), 30 - (8 if abs(n - q) < 3 else 0)
            c.drawCircle(fx, fy, r + 9, paint(0xFF021018, .35 * k))
            c.drawCircle(fx, fy, r, paint(WHITE, .92 * k))
            if q <= n < q + 12:
                v = (n - q) / 12
                pr = paint(SUN, (1 - v) * .9)
                pr.setStyle(skia.Paint.kStroke_Style)
                pr.setStrokeWidth(7)
                c.drawCircle(fx, fy, r + 60 * v, pr)
    return f


def main(edit, step, *a):
    if step == 'frame':
        src = Path(a[0]) if Path(a[0]).exists() else Path(edit).parent / 'raw' / a[0]
        if not src.exists():
            raise SystemExit(f'no recording at {src}')
        return frame(src, *a[1:])
    if step not in ('prep', 'stills', 'sounds', 'picture', 'render', 'finish', 'check'):
        raise SystemExit(__doc__)
    getattr(Film(edit, a[0].removesuffix('.py')), step)(*a[1:])


if __name__ == '__main__':
    sys.path.insert(0, str(HERE))
    import talk                                          # so that a plan's `from talk import ...` gets this same copy
    talk.main(*sys.argv[1:])
