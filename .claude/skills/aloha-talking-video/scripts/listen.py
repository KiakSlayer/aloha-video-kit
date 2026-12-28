"""The parts that listen to or look at the recording. Run through: bash kit.sh talk <edit folder> <step> ...

    hear <recording>     what is said and when: one line per spoken stretch, to write KEEP and CAPS from
    words <video>        the second of every caption word: aligns the plan's own text to the voice, it does not guess text
    cutout <video>       the speaker cut out of every kept frame (about 3 minutes for a minute of video; only new frames)
    clear <video> <mp4>  how clearly each line is still heard under the effects, against the recording
"""
import json
import os
import subprocess
import sys
from pathlib import Path

import numpy as np

RATE, FPS, w, h = 16000, 30, 352, 640
edit, step, a = Path(sys.argv[1]), sys.argv[2], sys.argv[3:]
B = lambda v: edit / 'build' / v


def samples(f):
    return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', str(f), '-vn', '-ac', '1', '-ar', str(RATE), '-af', 'aresample=async=1:first_pts=0', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)


def whisper(size, threads):
    from faster_whisper import WhisperModel
    from faster_whisper.tokenizer import Tokenizer
    m = WhisperModel(size, device='cpu', compute_type='int8', cpu_threads=threads, local_files_only=True)
    return m, Tokenizer(m.hf_tokenizer, True, task='transcribe', language='th')


def align(M, T, x, text):
    from faster_whisper.audio import pad_or_trim
    f = M.feature_extractor(x)
    return M.find_alignment(T, [T.encode(text)], M.encode(pad_or_trim(f)), min(f.shape[-1], 3000))[0]


def hear(src):
    f = Path(src) if Path(src).exists() else edit.parent / 'raw' / src
    x = samples(f)
    q = RATE // 100
    lv = 20 * np.log10(np.sqrt((x[:len(x) // q * q].reshape(-1, q) ** 2).mean(1)) + 1e-6)
    loud = np.flatnonzero(lv > max(-52, np.percentile(lv, 90) - 30))
    parts = np.split(loud, np.flatnonzero(np.diff(loud) > 35) + 1)          # a pause of 0.35 s starts a new stretch
    parts = [(p[0] / 100, p[-1] / 100 + .01) for p in parts if len(p) > 8]
    M, _ = whisper('medium', 6)
    segs, _ = M.transcribe(x, language='th', beam_size=2, word_timestamps=True, condition_on_previous_text=False)
    said = [[] for _ in parts]
    for s in segs:
        for wd in s.words:
            mid = (wd.start + wd.end) / 2
            said[min(range(len(parts)), key=lambda i: max(parts[i][0] - mid, mid - parts[i][1], 0))].append(wd.word)
    print(f'{f.name}: {len(x) / RATE:.1f} s, {len(parts)} spoken stretches. The words are a guess: check them against the plan and by ear.')
    for (p, r), t in zip(parts, said):
        print(f'{p:6.2f}-{r:6.2f}  {"".join(t).strip()}')


def words(v):
    J = json.loads((B(v) / 'job.json').read_text())
    x, f = samples(J['src']), B(v) / 'words.json'
    old = {(r['t'], r['text'], r['end']): r for r in json.loads(f.read_text())} if f.exists() else {}
    M, out, fresh = None, [], 0
    for i, (t, text) in enumerate(J['lines']):
        nxt = J['lines'][i + 1][0] if i + 1 < len(J['lines']) else 1e9
        s, e = max(0, t - .2), round(min(max(q for p, q in J['keep'] if p < nxt - .02) + .2, nxt + .1), 2)
        r = old.get((t, text, e))
        if not r:
            if M is None:
                M, T = whisper('small', 4)
            r = dict(t=t, end=e, text=text, al=[(k['word'], round(s + float(k['start']), 2), round(s + float(k['end']), 2), round(float(k['probability']), 2)) for k in align(M, T, x[int(s * RATE):int(e * RATE)], text)])
            fresh += 1
        out.append(r)
    f.write_text(json.dumps(out, ensure_ascii=False))
    weak = [(r['t'], r['text']) for r in out if np.mean([k[3] for k in r['al']]) < .45]
    print(f'{v}: {fresh} of {len(out)} lines timed. Hard to hear, check that these words are really said: {weak or "none"}')


def cutout(v):
    import onnxruntime as ort
    J, f, g = json.loads((B(v) / 'job.json').read_text()), B(v) / 'cutout.npy', B(v) / 'cutout.idx.npy'
    want = np.unique(np.concatenate([np.arange(max(0, p), q) for p, q in J['spans']]))
    have = {int(n): i for i, n in enumerate(np.load(g))} if g.exists() else {}
    new = [int(n) for n in want if int(n) not in have]
    if not new:
        return print(f'{v}: all {len(want)} frames are there')
    old = np.load(f, mmap_mode='r') if have else None
    runs = np.split(new, np.flatnonzero(np.diff(new) > 1) + 1)
    sel = '+'.join(f'between(t\\,{(r[0] - .5) / FPS:.5f}\\,{(r[-1] + .5) / FPS:.5f})' for r in runs)
    d = subprocess.Popen(['ffmpeg', '-v', 'error', '-threads', '2', '-i', J['src'], '-an', '-vf', f"fps={FPS},select='{sel}',scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,scale={w}:{h}:flags=area",
                          '-fps_mode', 'passthrough', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    so = ort.SessionOptions()
    so.intra_op_num_threads = 4
    s = ort.InferenceSession(os.environ['TALK_TOOLS'] + '/modnet.onnx', so, providers=['CPUExecutionProvider'])
    t = f.with_suffix('.new.npy')
    m = np.lib.format.open_memmap(t, 'w+', np.uint8, (len(want), h, w))
    for i, n in enumerate(want):
        if int(n) in have:
            m[i] = old[have[int(n)]]
            continue
        b = d.stdout.read(w * h * 3)
        if len(b) != w * h * 3:                          # past the end of the recording: repeat the last frame
            m[i] = m[i - 1]
            continue
        x = np.frombuffer(b, np.uint8).reshape(h, w, 3).astype(np.float32) / 127.5 - 1
        m[i] = (np.clip(s.run(None, {'input': x.transpose(2, 0, 1)[None]})[0][0, 0], 0, 1) * 255 + .5).astype(np.uint8)
    m.flush()
    del m, old                                           # Windows cannot replace a file that is still open
    t.replace(f)
    np.save(g, want)
    print(f'{v}: {len(new)} new frames cut out, {len(want)} in all')


def clear(v, mp4):
    J, R, when = (json.loads((B(v) / f'{n}.json').read_text()) for n in ('job', 'words', 'when'))
    vo, x, (M, T) = samples(B(v) / 'voice.wav'), samples(mp4), whisper('small', 6)
    say = lambda y, p, r, t: float(np.mean([k['probability'] for k in align(M, T, y[int(max(0, p - .15) * RATE):int((r + .1) * RATE)], t)]))
    A = [(p, t, say(vo, p, r, t), say(x, p, r, t)) for (p, r), (_, t) in zip(when, J['lines'])]
    low = [f'{p:.1f} s {t} ({q:.2f} -> {z:.2f})' for p, t, q, z in A if z < q - .12]
    print(f'  speech clarity, voice alone {np.mean([k[2] for k in A]):.2f}, finished {np.mean([k[3] for k in A]):.2f}')
    print('\n'.join('LOOK an effect covers the words at ' + k for k in low) or '  no line is covered by an effect')


{'hear': hear, 'words': words, 'cutout': cutout, 'clear': clear}[step](*a)
