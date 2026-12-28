#!/usr/bin/env python3
"""python3 mix.py cues.json <out folder>  ->  mix.wav and mix-novoice.wav, -14 LUFS. Needs ffmpeg only.

cues.json (paths are relative to it):
{"seconds": 58.7,
 "voice": "voice.wav",                     leave out for a film with no voice
 "music": "sound/guitar.wav",              starting on its first beat
 "loop": [96, 8],                          optional: bpm and whole bars (4/4) in the file, to repeat it on the beat
 "music_lufs": -31,                        optional: -31 under a voice, -17 without one
 "full": [[0, 4.3], [47.7, 58.7]],         optional: where the music is a little fuller
 "fx": [-24, -13],                         optional: an effect's loudest 50 ms, and its highest peak, in dB
 "effect_at_start": true,                  optional: this project lets an effect open the film
 "sounds": "sound",
 "cues": [["whoosh_1", 4.33, -2],          sound file, second its HIT lands, dB louder or softer (0 = normal)
          ["type", 13.3, -3, 1.3]]}        a 4th value: start there and play that many seconds
"""
import json, math, array, os, re, subprocess as sp, sys, wave
C = os.path.abspath(sys.argv[1]); H = os.path.dirname(C); W = sys.argv[2]; J = json.load(open(C)); os.makedirs(W, exist_ok=True)
D = J['seconds']; V = J.get('voice'); P = lambda f: os.path.join(H, f); SND = lambda n: P(os.path.join(J.get('sounds', 'sound'), n + '.wav'))
MUSIC = J.get('music_lufs', -31 if V else -17); FX, CAP = J.get('fx') or ((-24, -13) if V else (-20, -8))   # an effect's loudest 50 ms; no single peak above CAP
def ff(*a): return sp.run(['ffmpeg', '-hide_banner', '-nostats', '-y', *a], capture_output=True, text=True, check=True).stderr
def wav(f):                                                                  # any file -> 48 kHz stereo samples
    return array.array('h', sp.run(['ffmpeg', '-v', 'error', '-i', f, '-ar', '48000', '-ac', '2', '-f', 's16le', '-'], capture_output=True, check=True).stdout)
db = lambda x: 20 * math.log10(max(1, x) / 32768)
def look(n):                                                                 # second of the hit, loudest 50 ms, highest peak
    a = wav(SND(n)); i = max(range(len(a)), key=lambda i: abs(a[i])); k = 4800
    return i / 96000, db(max((sum(v * v for v in a[j:j + k]) / k) ** .5 for j in range(0, max(1, len(a) - k + 1), k))), db(abs(a[i]))
notes = []; info = {n: look(n) for n in {c[0] for c in J['cues']}}
I = []; f = []; bus = []
if J.get('music'):
    x = wav(P(J['music']))
    if J.get('loop'):
        bpm, bars = J['loop']; R = 48000; X = 960; step = bars * 240 / bpm; out = array.array('i', [0]) * int(2 * (D + 1) * R); b = 0
        if len(x) / 96000 < step - .05: notes.append(f"music is {len(x)/96000:.2f} s but {bars} bars at {bpm} bpm last {step:.2f} s: the loop will have a hole")
        while b * step < D:
            at = round(b * step * R); k = min(round(step * R) + X, len(x) // 2)
            for j in range(k):
                p = 2 * (at + j)
                if p + 1 >= len(out): break
                g = min(1, (j / X) if b else 1, (k - j) / X); out[p] += int(x[2 * j] * g); out[p + 1] += int(x[2 * j + 1] * g)
            b += 1
        x = array.array('h', (max(-32768, min(32767, v)) for v in out))
    elif len(x) / 96000 < D - 1: notes.append(f"music ends at {len(x)/96000:.1f} s of {D:.1f}: give it a loop")
    w = wave.open(W + '/music.wav', 'w'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(48000); w.writeframes(x.tobytes()); w.close()
    full = '+'.join(f"0.4*min(1,max(0,(t-{a:.2f})/1.2+{1 if a <= 0 else 0}))*(1-min(1,max(0,(t-{b - .4:.2f})/1.2)))" for a, b in J.get('full', [])) or '0'
    I += ['-i', W + '/music.wav']; f.append(f"[0]atrim=0:{D},loudnorm=I={MUSIC + 3 if V else MUSIC}:TP=-9:LRA=7,aresample=48000,aformat=channel_layouts=stereo,volume='1+{full}':eval=frame,afade=in:d=0.1,afade=out:st={max(0, D - 1.6):.2f}:d=1.5[m0]")
if V:
    I += ['-i', P(V)]; n = len(I) // 2 - 1; key = ',asplit[v][key]' if J.get('music') else '[v]'
    f.append(f"[{n}]highpass=f=80,acompressor=threshold=-22dB:ratio=3:attack=8:release=120:makeup=2,loudnorm=I=-15:TP=-2:LRA=7,aresample=48000,aformat=channel_layouts=stereo{key}")
if J.get('music'): f.append('[m0][key]sidechaincompress=threshold=0.03:ratio=3:attack=60:release=450[m]' if V else '[m0]anull[m]'); bus.append('[m]')
for i, (n, t, g, *d) in enumerate(J['cues']):
    hit, loud, top = info[n]; at = t if d else t - hit; vol = min(FX + g - loud, CAP - top); I += ['-i', SND(n)]
    cut = f"atrim=0:{d[0]:.3f},afade=in:d=0.08,afade=out:st={max(0, d[0] - .25):.3f}:d=0.25," if d else ''
    f.append(f"[{len(I)//2-1}]aresample=48000,aformat=channel_layouts=stereo,atrim=start={max(0, -at):.3f},asetpts=PTS-STARTPTS,{cut}volume={vol:.1f}dB,adelay={max(0, round(at * 1000))}:all=1[e{i}]"); bus.append(f'[e{i}]')
    if t > D: notes.append(f'{n} at {t:.2f} s is after the end')
end = f"alimiter=limit=0.85:level=0,apad=whole_dur={D},atrim=0:{D},afade=out:st={D - .4:.2f}:d=0.4"
f.append(''.join(bus) + f'amix={len(bus)}:normalize=0' + (',asplit[x][y]' if V else f',{end}[n]'))
if V: f += [f'[v][x]amix=2:normalize=0,{end}[o]', f'[y]{end}[n]']
ff(*I, '-filter_complex', ';'.join(f), *(['-map', '[o]', W + '/pre.wav'] if V else []), '-map', '[n]', W + '/pre-n.wav')
main = '/pre.wav' if V else '/pre-n.wav'
gain = -14 - float(json.loads(re.findall(r'\{[^{}]*\}', ff('-i', W + main, '-af', 'loudnorm=print_format=json', '-f', 'null', '-'))[-1])['input_i'])
for a, b in [(main, '/mix.wav')] + ([('/pre-n.wav', '/mix-novoice.wav')] if V else []): ff('-i', W + a, '-af', f'volume={gain}dB,alimiter=limit=0.78:level=0', '-ar', '48000', W + b)
# What to look at before handing over
jobs = {}
for n, t, *_ in J['cues']: jobs.setdefault(re.sub(r'_\d+$', '', n), []).append(t)
first = min((c[1] for c in J['cues']), default=9)
if first < 1 and J.get('music') and not J.get('effect_at_start'): notes.append(f'an effect plays at {first:.2f} s, over the opening of the music: meant?')
edit = [j for j in ('impact', 'whoosh', 'shutter', 'key', 'pop', 'bell') if j in jobs]
if len(edit) > 4: notes.append(f"{len(edit)} editing jobs in one video ({', '.join(edit)}): choose fewer")
for t in jobs.get('rise', []):
    if not any(abs(t - u) < .06 for u in jobs.get('impact', [])): notes.append(f'the riser at {t:.2f} s has no impact on the same moment')
if len(jobs.get('rise', [])) > 1: notes.append('more than one riser')
for k in ('mix',) + (('mix-novoice',) if V else ()):
    r = re.findall(r'(?:I|Peak): +(-?[\d.]+|-inf)', ff('-i', f'{W}/{k}.wav', '-af', 'ebur128=peak=true', '-f', 'null', '-'))[-2:]; print(f'{k}.wav: {r[0]} LUFS, peak {r[1]} dB')
print(' · '.join(f'{j} ×{len(t)}' for j, t in jobs.items())); print('\n'.join('CHECK: ' + n for n in notes) or 'nothing to check')
