"""Plumbing for a film's audio/mix.py: events, effects, room, silence, master. NO NOTES IN HERE, on purpose:
the tune and the choice of effects belong to each film (SOUND.md), so copying a film never copies a tune with it.

    K = Kit(film folder, seed)
    K.fx('stamp', 'stamp/press', 41)                 an earshot sound, rendered once into audio/fx/ (must report "clean")
    K.own('tick', S.hit('woodblock', 'a'), 'sampler: woodblock, CC0')     a sound from anywhere else: a file path or an array at SR,
                                                     with its source and licence, copied into audio/fx/
    K.E(time, instrument, pitch, length, force, pan) one sampled note
    K.cue('stamp', t, db=0, pan=0)                   its loudest moment lands on t;  at='start' starts it there instead
    K.finish()                                       out/mix.wav, -14 LUFS, plus stem-music.wav and stem-effects.wav
"""
import json, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, soundfile as sf, soxr

os.environ.setdefault("LEMO_FETCH", "0")             # a missing instrument stops the run instead of downloading a big pack
LIB = Path(os.environ.get("LIB", Path.home() / "lemo-opuscar")).resolve()
sys.path.insert(0, str(LIB))
from core.audio import sampler as S
from core.audio import sfx as X
from core.audio.sfx import SR, add

MUSIC, FX_RMS, FX_PEAK = -17.0, -20.0, -7.0          # music LUFS; an effect's loudest 50 ms; no single peak above


class Kit:
    def __init__(self, here, seed):
        self.here = Path(here); S.seed(seed); self.R = np.random.default_rng(seed)
        d = json.load(open(self.here / "events.json")); self.dur, self.ev = d["dur"], d["ev"]
        self.score, self.spec, self.cues = [], {}, []
        self.sil = tuple(next(e["t"] for e in self.ev if e["type"] == ty) for ty in ("silence", "final"))

    def E(self, t, inst, p=None, d=None, v=.6, pan=0, human=True):
        if human and t > .05: t += self.R.normal(0, .004); v *= self.R.uniform(.93, 1.05)
        self.score.append((max(0, t), inst, p, d, min(1, v), pan))

    def fx(self, name, sound, seed, *extra, cut=None): self.spec[name] = (sound, seed, extra, cut)
    def own(self, name, sound, source, cut=None):
        if not source.strip(): raise SystemExit(f"{name}: say where it comes from and its licence")
        self.spec[name] = (sound, None, (source,), cut)
    def cue(self, name, t, db=0, pan=0, at='hit'): self.cues.append((name, t, db, pan, at))

    def _render_fx(self):
        out = self.here / "audio" / "fx"; out.mkdir(parents=True, exist_ok=True)
        src = out / "sources.json"; have = json.load(open(src)) if src.exists() else {}
        def one(it):
            name, (sound, seed, extra, _) = it; f = out / f"{name}.wav"
            if seed is None:                                                                 # own(): a file or an array, no earshot
                if isinstance(sound, (str, Path)): x, r = sf.read(Path(sound).expanduser(), always_2d=True, dtype="float32")
                else: x, r = np.asarray(sound, np.float32), SR
                sf.write(f, x, r); return name, {"source": extra[0], "from": Path(sound).name if isinstance(sound, (str, Path)) else "array"}
            want = [sound, seed, *extra]
            if f.exists() and have.get(name, {}).get("made") == want: return name, have[name]
            r = subprocess.run(["earshot", "make", "--sound", sound, "--seed", str(seed), *extra, "-o", str(f)], capture_output=True, text=True)
            line = (r.stdout.strip().splitlines() or [r.stderr[-300:]])[0]
            if r.returncode or not re.search(r"\bclean\b", line): raise SystemExit(f"{name} ({sound}): not clean: {line} {r.stderr[-300:]}")
            return name, {"made": want, "earshot": line}
        with ThreadPoolExecutor(3) as ex: got = dict(ex.map(one, self.spec.items()))
        json.dump(got, open(src, "w"), indent=1)
        self.snd = {}
        for name, (_, _, _, cut) in self.spec.items():
            x, r = sf.read(out / f"{name}.wav", always_2d=True, dtype="float32"); x = x.mean(1)
            if r != SR: x = soxr.resample(x, r, SR)
            on = np.argmax(np.abs(x) > .02 * np.abs(x).max()); x = x[max(0, on - 48):]           # no silence in front
            if cut: x = x[:int(cut * SR)].copy(); n = int(.04 * SR); x[-n:] *= np.linspace(1, 0, n)
            k = 2400; e = np.sqrt(np.convolve(x ** 2, np.ones(k) / k, 'full').max())
            g = min(10 ** (FX_RMS / 20) / e, 10 ** (FX_PEAK / 20) / np.abs(x).max())
            v = np.convolve(np.abs(x), np.ones(240) / 240, 'same')               # the hit = first time it gets loud, not a later second knock
            self.snd[name] = (x * g, int(np.argmax(v >= .6 * v.max())))

    def lufs(self, x):
        t = self.here / "out" / "_m.wav"; sf.write(t, x, SR)
        r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(t), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
        t.unlink(); return float(r.rsplit("I:", 1)[1].split("LUFS")[0])

    def gate(self, x, f=.008):
        a, b, n = int(self.sil[0] * SR), int(self.sil[1] * SR), int(f * SR)
        x[a - n:a] *= np.linspace(1, 0, n)[:, None]; x[a:b] = 0

    def finish(self, size=.3, wet=.12, fx_db=0.0):
        out = self.here / "out"; out.mkdir(exist_ok=True); N = int((self.dur + .5) * SR)
        self._render_fx()
        music = S.room(S.render(self.score, dur=self.dur + .5), size=size, mix=wet)[:N].astype(np.float64)
        self.gate(music); music *= 10 ** ((MUSIC - self.lufs(music)) / 20)
        bus = np.zeros((N, 2), np.float32)
        for name, t, db, pan, at in self.cues:
            if self.sil[0] <= t < self.sil[1]: continue
            x, hit = self.snd[name]; t0 = t - (hit / SR if at == 'hit' else 0)
            if t >= self.sil[1] and t0 < self.sil[1]: x = x[int((self.sil[1] - t0) * SR):]; t0 = self.sil[1]     # nothing leaks into the silence
            if t0 < 0: x = x[int(-t0 * SR):]; t0 = 0
            add(bus, x, t0, 10 ** ((db + fx_db) / 20), pan)
        self.gate(bus)
        for n, b in (("music", music), ("effects", bus)): sf.write(out / f"stem-{n}.wav", b, SR)
        mix = music + bus; k = int(.025 * SR); mix[:k] *= np.linspace(0, 1, k)[:, None] ** 2
        for _ in range(3):
            mix *= 10 ** ((-14.0 - self.lufs(mix)) / 20)
            for c in range(2): mix[:, c] = X.limit(mix[:, c], 10 ** (-1.8 / 20), look=.004)
        print("mix", round(self.lufs(mix), 2), "LUFS; music", round(self.lufs(music), 1), "effects", round(self.lufs(bus), 1), "| cues", len(self.cues))
        sf.write(out / "mix.wav", mix, SR)
        print("\n".join(S.credits(sorted({e[1] for e in self.score}))))
