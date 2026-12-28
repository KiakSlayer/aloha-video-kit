#!/usr/bin/env python3
"""Can the effects be heard over the music? Needs numpy, scipy and soundfile (~/lemo-opuscar/.venv/bin/python has them).

    balance.py <music.wav> <effects.wav> <second> [<second> ...]      e.g. 7.95 25.5
    balance.py <music.wav> <effects.wav> <events.json>                a Lemo-Opuscar film: every event, by type

Compares the two stems in the band a phone speaker plays (900 to 9000 Hz), loudest 50 ms near each moment.
A main effect should be about +5 dB or more. Below 0 the music hides it: raise it, thin the music there, or drop the effect.
"""
import json, sys
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt


def main(music, effects, *at):
    (m, r), (f, r2) = (sf.read(x, always_2d=True) for x in (music, effects))
    if r != r2: raise SystemExit(f"different sample rates: {r} and {r2}")
    n = max(len(m), len(f)); band = butter(2, [900, 9000], "band", fs=r, output="sos")
    m, f = (sosfilt(band, np.pad(x.mean(1), (0, n - len(x)))) for x in (m, f))
    db = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-6)
    if at[0].endswith(".json"): marks = [(e["type"], e["t"]) for e in json.load(open(at[0]))["ev"] if e["type"] not in ("silence", "step")]
    else: marks = [(f"{float(t):g} s", float(t)) for t in at]
    w, got = int(.05 * r), {}
    for name, t in marks:
        a, b = int(max(0, t - .06) * r), min(n, int((t + .34) * r))
        d = [db(f[i:i + w]) - db(m[i:i + w]) for i in range(a, b - w, w // 2) if db(f[i:i + w]) > -55]          # quieter: no effect was placed here
        if d: got.setdefault(name, []).append((round(max(d)), t))
    for name, v in sorted(got.items(), key=lambda x: min(x[1])):
        lo, t = min(v); print(f"{name:12} {lo:+4d} dB" + (f" (weakest, at {t:g} s) to {max(v)[0]:+d}" if len(v) > 1 else "") + ("   hidden" if lo < 0 else ""))


if __name__ == "__main__":
    if len(sys.argv) < 4: raise SystemExit(__doc__)
    main(*sys.argv[1:])
