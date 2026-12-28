#!/usr/bin/env python3
"""Put new sound on a finished video without touching its picture.

    python3 swap.py <old video> <new sound.wav> <new video.mp4>

The picture is copied, not re-encoded, and checked to be identical. The true peak is brought to -1 dB or lower.
It never overwrites: give the new video its own name (v1 -> v2), so the approved one stays.
Loudness is not changed here: the sound file should already be at the project's level (-14 LUFS).
"""
import re, subprocess, sys
from pathlib import Path



def run(*a):
    r = subprocess.run(a, capture_output=True, text=True)
    if r.returncode: raise SystemExit(f"{a[0]} failed: {r.stderr[-600:]}")
    return r


picture = lambda f: run("ffmpeg", "-v", "error", "-i", str(f), "-map", "0:v:0", "-c", "copy", "-f", "md5", "-").stdout.strip()


def level(f):
    r = run("ffmpeg", "-hide_banner", "-nostats", "-i", str(f), "-vn", "-af", "ebur128=peak=true", "-f", "null", "-").stderr
    return float(re.findall(r"I: +(-?[\d.]+) LUFS", r)[-1]), float(re.findall(r"Peak: +(-?[\d.]+)", r)[-1])


def main(old, wav, new):
    if Path(new).exists(): raise SystemExit(f"{new} exists: use the next version number")
    dur = run("ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=duration", "-of", "csv=p=0", old).stdout.strip().strip(",")
    ceil = -1.6
    for _ in range(4):
        limit = f"aresample=192000,alimiter=limit={10 ** (ceil / 20):.4f}:attack=10:release=200:level=disabled:latency=1,aresample=48000"
        run("ffmpeg", "-v", "error", "-y", "-i", old, "-i", wav, "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-af", limit,
            "-c:a", "aac", "-b:a", "256k", "-t", dur, "-movflags", "+faststart", new)
        lufs, peak = level(new)
        if peak <= -1: break
        ceil -= peak + 1.3
    same = picture(old) == picture(new)
    print(f"{new}: {lufs} LUFS, true peak {peak} dB, {dur} s, picture identical: {same}")
    if not same or peak > -1: raise SystemExit("NOT OK")


if __name__ == "__main__":
    if len(sys.argv) != 4: raise SystemExit(__doc__)
    main(*sys.argv[1:])
