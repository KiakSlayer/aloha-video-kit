#!/bin/bash
# The one door to every tool in the ALOHA video kit. Runs on a Mac, and in Git Bash on Windows.
#
#   bash kit.sh setup                            once per computer: downloads the tools (about 4 GB), then tests them
#   bash kit.sh check                            does everything work here?
#   bash kit.sh update                           get the newest kit (brand, claims, skills)
#
#   Our own recordings (skill aloha-talking-video). <edit> = working/<campaign>/edit
#   bash kit.sh talk <edit> <step> <video> ...   steps: hear frame prep cutout stills sounds music picture finish check
#   bash kit.sh photos <edit> find "words" ...   real photos and logos with their licence
#   bash kit.sh photos <edit> get 04_shop="File name.jpg" ... <sheet.jpg>
#
#   No-face films (skill aloha-motion). <film> = motion-lemo/<film folder>
#   bash kit.sh film build <film>                the whole film
#   bash kit.sh film still <film> 5 11.5 ...     single frames, saved in <film>/stills
#   bash kit.sh film sound <film>                only the sound, saved as <film>/out/mix.wav
#
#   Sound (skill aloha-sound)
#   bash kit.sh earshot sounds --search "zip"    find or make an effect
#   bash kit.sh repeats|balance|swap|mix ...     see the skill
set -u
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILLS="$ROOT/.claude/skills"; TALK="$SKILLS/aloha-talking-video/scripts"; SOUND="$SKILLS/aloha-sound/scripts"
export LIB="${LEMO_OPUSCAR_HOME:-$HOME/lemo-opuscar}"      # the film library: drawing engine, instruments, its own Python
TOOLS="${KIT_TOOLS:-$ROOT/working/_tools}"                 # not in git: the drawing Python and the cut-out model

# exact versions, so every computer makes the same video
LEMO_REPO=https://github.com/lemomo-ai/lemo-opuscar.git; LEMO_REV=439b98af08b04400f8fd8a8dd19cd773c0c96532
EARSHOT="earshot @ git+https://github.com/Leonxlnx/earshot@613c86743cc912c1dbbbf7a8c54ac472184b5b05"
MODNET_REV=fa2fa546052fba4c08921230a26cc69a333fca12; MODNET_SHA=07c308cf0fc7e6e8b2065a12ed7fc07e1de8febb7dc7839d7b7f15dd66584df9
PACKS="vsco2ce vcsl freepats karoryfer"

case "$(uname -s)" in MINGW*|MSYS*|CYGWIN*) WIN=1 ;; *) WIN= ;; esac
native() { if [ -n "$WIN" ]; then cygpath -m "$1"; else printf '%s' "$1"; fi; }                              # C:/... for programs that are not Git Bash
python_in() { if [ -n "$WIN" ]; then printf '%s/Scripts/python.exe' "$1"; else printf '%s/bin/python' "$1"; fi; }
DRAW="$(python_in "$TOOLS/venv")"; LISTEN="$(python_in "$LIB/.venv")"
TMP_="${TMPDIR:-${TEMP:-/tmp}}"; if [ -n "$WIN" ]; then TMP_="$(cygpath -u "$TMP_")"; fi; TMP_="${TMP_%/}"
export PATH="$HOME/.local/bin:$PATH" PYTHONUTF8=1 PYTHONIOENCODING=utf-8 PYTHONDONTWRITEBYTECODE=1 LEMO_FETCH=0
export NUMBA_CACHE_DIR="$(native "$TMP_/kit-numba")" TALK_TOOLS="$(native "$TOOLS")" TALK_LISTEN="$(native "$LISTEN")" LEMO_LIB="$(native "$LIB")"
say() { printf '%s\n' "$*"; }
die() { say "STOP: $*" >&2; exit 1; }

programs() {                                               # what the person installs by hand, see README.md
  local miss= v
  for p in git node ffmpeg ffprobe uv; do command -v $p >/dev/null || miss="$miss $p"; done
  if command -v node >/dev/null; then v="$(node -p 'process.versions.node.split(".")[0]')"; [ "$v" -ge 20 ] || miss="$miss node-20-or-newer(found-$v)"; fi
  if command -v ffmpeg >/dev/null; then v="$(ffmpeg -version | sed -n '1s/^ffmpeg version n\{0,1\}\([0-9]*\)\..*/\1/p')"; [ -z "$v" ] || [ "$v" -ge 7 ] || miss="$miss ffmpeg-7-or-newer(found-$v)"; fi
  [ -z "$miss" ] && return 0
  say "Missing on this computer:$miss"
  if [ -n "$WIN" ]; then say "Run step 1 for Windows in README.md again (winget install ...), then close every terminal and Claude, and open them again."
  else say "Run step 1 for Mac in README.md again (brew install ...)."; fi
  return 1
}

setup() {
  programs || exit 1
  if [ -z "$WIN" ] && [ "$(uname -s)" = Darwin ] && [ "$(uname -m)" != arm64 ]; then say "Note: this is an Intel Mac. The kit is made for Apple chips (M1 or newer) and may fail here."; fi
  local d="$ROOT"; [ -d "$HOME" ] && d="$HOME"
  [ "$(df -Pk "$d" | awk 'NR==2{print int($4/1048576)}')" -ge 8 ] || say "Note: less than 8 GB free on this disk. The setup needs about 7 GB while it runs."

  say "1/6 film library"
  if [ ! -f "$LIB/AGENTS.md" ]; then
    [ ! -e "$LIB" ] || [ -z "$(ls -A "$LIB")" ] || die "$LIB exists but is not the film library. Rename that folder and run setup again."
    git clone -q --filter=blob:none --no-checkout "$LEMO_REPO" "$LIB" || die "the download failed: check the internet and run setup again"
    ( cd "$LIB" && MSYS_NO_PATHCONV=1 git sparse-checkout set --no-cone '/*' '!/styles/*/demo/' '!/styles/*/poster.jpg' '!/styleboard/' '!/docs/' '/styles/kino-montage/demo/' && git -c advice.detachedHead=false checkout -q "$LEMO_REV" ) || die "the film library did not unpack"
  fi
  LEMO_OPUSCAR_HOME="$LIB" sh "$LIB/plugin/skills/lemo-opuscar/scripts/setup.sh" deps music || die "the film library's own setup failed (message above)"

  say "2/6 speech and cut-out programs"
  "$LISTEN" -c "import faster_whisper, onnxruntime, huggingface_hub" 2>/dev/null || uv pip install -q --python "$(native "$LISTEN")" faster-whisper==1.2.1 onnxruntime==1.32.0 "av<19" huggingface_hub==2.5.0 || die "could not install the speech programs"

  say "3/6 instruments (1.2 GB, the longest step)"
  for p in $PACKS; do [ -d "$LIB/core/audio/instruments/$p" ] || ( cd "$LIB" && sh tools/fetch.sh instruments $p ) || die "instruments did not download: run setup again, it continues where it stopped"; done

  say "4/6 sound effects"
  command -v earshot >/dev/null || uv tool install -q --python 3.13 "$EARSHOT" || die "could not install earshot"

  say "5/6 drawing program and cut-out model"
  mkdir -p "$TOOLS"
  [ -x "$DRAW" ] || { uv venv -q --python 3.12 "$(native "$TOOLS/venv")" && uv pip install -q --python "$(native "$DRAW")" skia-python==144.1 uharfbuzz==0.57.0 numpy==2.5.5; } || die "could not install the drawing program"
  [ -f "$TOOLS/modnet.onnx" ] || "$LISTEN" "$(native "$ROOT/tools/get.py")" modnet "$TALK_TOOLS/modnet.onnx" "$MODNET_REV" "$MODNET_SHA" || die "could not download the cut-out model: run setup again"

  say "6/6 speech models (1.9 GB)"
  "$LISTEN" "$(native "$ROOT/tools/get.py")" speech || die "could not download the speech models: run setup again"
  say "Downloads finished. Testing:"; check
}

check() {                                                  # each line really uses the tool once
  local bad=0 t="$TOOLS/check"; export HF_HUB_OFFLINE=1
  programs || exit 1
  mkdir -p "$t"; rm -f "$t"/*
  ok() { local n="$1"; shift; if "$@" >"$t/log.txt" 2>&1; then say "  OK    $n"; else say "  FAIL  $n"; tail -3 "$t/log.txt" | sed 's/^/        /'; bad=1; fi; }
  ok "drawing Thai text and writing a video" "$DRAW" "$(native "$ROOT/tools/check.py")" draw "$(native "$t")"
  ok "finding words in speech"               "$LISTEN" "$(native "$ROOT/tools/check.py")" speech "$(native "$t")"
  ok "cutting a person out"                  "$LISTEN" "$(native "$ROOT/tools/check.py")" cutout "$(native "$t")"
  ok "playing instruments"                   "$LISTEN" "$(native "$ROOT/tools/check.py")" music "$(native "$t")"
  ok "making a sound effect"                 effect "$(native "$t/bell.wav")"
  ok "drawing a no-face film"                film still "$ROOT/motion-lemo/_style/demo" 5 --out "$(native "$t")"
  if [ $bad = 0 ]; then say "ready"; date > "$TOOLS/ready"; else say "Something does not work yet. Ask Claude to fix the FAIL lines, or send them to Kiak."; rm -f "$TOOLS/ready"; return 1; fi
}
effect() { earshot make --sound bell/desk --seed 3 -o "$1" | tee /dev/stderr | grep -q clean; }

inside() { case "$1/" in "$ROOT/$2"/*) ;; *) die "$1 is not in $2/ of this kit. This style is for ALOHA only." ;; esac; }
folder() { [ -d "$1" ] || die "no folder $1"; ( cd "$1" && pwd ); }
installed() { [ -x "$DRAW" ] && [ -x "$LISTEN" ] && [ -f "$TOOLS/modnet.onnx" ] || die "run this first: bash kit.sh setup"; }

talk() {
  [ $# -ge 2 ] || die "usage: bash kit.sh talk working/<campaign>/edit <step> <video> ..."
  installed; export HF_HUB_OFFLINE=1
  local e s="$2"; e="$(folder "$1")" || exit 1; inside "$e" working; e="$(native "$e")"; shift 2
  case "$s" in
    hear|cutout) "$LISTEN" "$(native "$TALK/listen.py")" "$e" "$s" "$@" ;;
    music)       "$LISTEN" "$(native "$TALK/bed.py")" "$e" "$@" ;;
    *)           "$DRAW" "$(native "$TALK/talk.py")" "$e" "$s" "$@" ;;
  esac
}
photos() {
  [ $# -ge 3 ] || die 'usage: bash kit.sh photos working/<campaign>/edit find "words"   or   get 04_shop="File name.jpg" sheet.jpg'
  installed; local e; e="$(folder "$1")" || exit 1; inside "$e" working; shift
  "$LISTEN" "$(native "$TALK/photos.py")" "$(native "$e")" "$@"
}
film() {
  [ $# -ge 2 ] || die "usage: bash kit.sh film build|still|sound|events|readcheck motion-lemo/<film> ..."
  installed; local s="$1" f; f="$(folder "$2")" || exit 1; inside "$f" motion-lemo; shift 2
  [ -f "$f/index.html" ] || die "no index.html in $f"
  if [ "$s" = sound ]; then LIB="$LEMO_LIB" "$LISTEN" "$(native "$f/audio/mix.py")"; return; fi
  cd "$LIB" || exit 1
  case "$s" in
    build)     sh "$f/build.sh" ;;
    still)     node core/render/still.mjs "$(native "$f")" "$@" --size 1080x1920 ;;
    events)    node core/render/events.mjs "$(native "$f")" --size 1080x1920 ;;
    readcheck) node core/render/readcheck.mjs "$(native "$f")" --size 1080x1920 "$@" ;;
    *) die "film knows: build still sound events readcheck" ;;
  esac
}

cmd="${1:-help}"; [ $# -gt 0 ] && shift
case "$cmd" in
  setup|check|talk|photos|film) "$cmd" "$@" ;;
  update)  git -C "$ROOT" pull --ff-only ;;
  earshot) earshot "$@" ;;
  repeats|balance|swap|mix) installed; "$LISTEN" "$(native "$SOUND/$cmd.py")" "$@" ;;
  *) sed -n '2,/^set -u/p' "$0" | sed '$d; s/^# \{0,1\}//' ;;
esac
