#!/usr/bin/env python3
"""python3 repeats.py <this video's sound folder or script> <folder with the project's other videos>

Finds sound reused between videos: identical audio files, score scripts whose written notes match, and earshot
effects chosen again (more than 2 shared with one video, or more than 2 from the generic pack, references/earshot.md).
Reads only. It cannot tell whether two different files feel alike."""
import hashlib, json, os, re, shutil, subprocess, sys
AUDIO = ('.wav', '.mp3', '.flac', '.m4a', '.ogg', '.aac'); SKIP = {'node_modules', '.git', '.venv', '__pycache__'}
NOTE = re.compile(r"""['"][A-G][#b]?-?\d['"]""")
CHORD = re.compile(r"\[\s*\d{2}(?:\s*,\s*\d{2}){2,}\s*\]")
def files(p):
    if os.path.isfile(p): yield os.path.realpath(p); return
    for d, sub, fs in os.walk(p):
        sub[:] = [s for s in sub if s not in SKIP]
        for f in fs:
            if f.lower().endswith(AUDIO + ('.py',)): yield os.path.realpath(os.path.join(d, f))
def tune(f):                                          # the lines that hold notes, without comments or spacing
    s = re.sub(r'(\"\"\"|\'\'\').*?\1', '', open(f, errors='ignore').read(), flags=re.S)
    return {re.sub(r'\s+', '', re.sub(r'#(?![\d\'"]|\w*[\'"]).*', '', l)) for l in s.splitlines() if NOTE.search(l) or CHORD.search(l)}
GENERIC = re.compile(r"(whoosh|swoosh|whoosh_big|whoosh_fast|ui_pop|impact|boom|sub_drop|cut_hit|riser|shine|glitch|pro_\w+)/|(pop/soft|slam/title)$")
def catalogue():
    try: d = json.loads(subprocess.run(['earshot', 'sounds', '--json'], capture_output=True, text=True, timeout=60).stdout)
    except Exception: return set()
    return {x['id'] for x in (d if isinstance(d, list) else d.get('sounds') or d.values())}
def effects(p, known):                                # the earshot sounds a video's scripts and lists name
    got = set()
    for d, sub, fs in os.walk(p if os.path.isdir(p) else os.path.dirname(p)):
        sub[:] = [x for x in sub if x not in SKIP]
        for f in fs:
            if f.endswith(('.py', '.sh', '.json')) and os.path.getsize(q := os.path.join(d, f)) < 2e6:
                got |= set(re.findall(r"[a-z_]+/[a-z0-9_]+", open(q, errors='ignore').read())) & known
    return got
def digest(f): return hashlib.md5(open(f, 'rb').read()).hexdigest()
if len(sys.argv) != 3 or not all(map(os.path.exists, sys.argv[1:])): sys.exit(__doc__)
mine = list(files(sys.argv[1])); home = os.path.realpath(sys.argv[1]); others = [f for f in files(sys.argv[2]) if f != home and not f.startswith(home + os.sep)]
size = {}
for f in others:
    if f.lower().endswith(AUDIO): size.setdefault(os.path.getsize(f), []).append(f)
tunes = {f: t for f in others if f.endswith('.py') and len(t := tune(f)) >= 2}
rel = lambda f: os.path.relpath(f, sys.argv[2]); hits = 0
def show(kind, f, found):
    global hits; hits += 1
    print(f"{kind}: {os.path.basename(f)} is also in {len(found)} other place(s): " + ', '.join(found[:4]) + (' ...' if len(found) > 4 else ''))
for f in mine:
    if f.endswith('.py'):
        t = tune(f)
        same = [f"{rel(o)} ({len(t & u) * 100 // len(t | u)}%)" for o, u in tunes.items() if len(t) >= 2 and len(t & u) / len(t | u) >= .8]
        if same: show('SAME TUNE', f, same)
    else:
        same = [rel(o) for o in size.get(os.path.getsize(f), []) if digest(o) == digest(f)]
        if same: show('SAME FILE', f, same)
known = catalogue() if shutil.which('earshot') else set(); fx = effects(home, known)
if not known: print('effects not compared: earshot is not available')
if fx:
    root = os.path.realpath(sys.argv[2])
    for v in sorted(os.listdir(root)):
        q = os.path.join(root, v)
        if not os.path.isdir(q) or v in SKIP or v.startswith('_') or (home + os.sep).startswith(q + os.sep): continue
        both = sorted(fx & effects(q, known))
        if len(both) > 2: hits += 1
        if both: print(('SAME EFFECTS' if len(both) > 2 else 'shared, fine') + f": {len(both)} with {v}: {', '.join(both)}")
    g = sorted(x for x in fx if GENERIC.match(x))
    if len(g) > 2: hits += 1
    print(('TOO GENERIC' if len(g) > 2 else 'generic, fine') + f": {len(g)} of {len(fx)} effects: {', '.join(g) or 'none'}")
print(f"checked {len(mine)} file(s) against {len(others)}: " + (f'{hits} to fix' if hits else 'nothing repeated'))
sys.exit(1 if hits else 0)
