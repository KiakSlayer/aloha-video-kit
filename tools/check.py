"""Small real tests for `bash kit.sh check`: draw | speech | cutout | music, then the folder to write in."""
import os
import subprocess
import sys
from pathlib import Path

what, out = sys.argv[1], Path(sys.argv[2])
root = Path(__file__).resolve().parents[1]

if what == 'draw':
    import numpy as np
    import skia
    import uharfbuzz  # noqa: F401
    f = skia.Font(skia.Typeface.MakeFromFile(str(root / 'brand/assets/fonts/Kanit-SemiBold.ttf')), 90)
    s = skia.Surface(540, 960)
    s.getCanvas().clear(0xFF055C85)
    s.getCanvas().drawString('ALOHA', 100, 480, f, skia.Paint(Color=0xFFFCCF18))
    a = np.array(s.toarray(colorType=skia.kRGBA_8888_ColorType))
    assert len(np.unique(a.reshape(-1, 4), axis=0)) > 5, 'the text was not drawn'
    v = out / 'draw.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', '540x960', '-r', '30', '-i', '-', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', str(v)], input=a.tobytes() * 15, check=True)
    assert v.stat().st_size > 1000, 'the video is empty'
elif what == 'speech':
    import numpy as np
    from faster_whisper import WhisperModel
    for size in ('small', 'medium'):
        m = WhisperModel(size, device='cpu', compute_type='int8', cpu_threads=4, local_files_only=True)
    list(m.transcribe(np.zeros(16000, np.float32), language='th', beam_size=1)[0])
elif what == 'cutout':
    import numpy as np
    import onnxruntime as ort
    s = ort.InferenceSession(os.environ['TALK_TOOLS'] + '/modnet.onnx', providers=['CPUExecutionProvider'])
    assert s.run(None, {'input': np.zeros((1, 3, 640, 352), np.float32)})[0].shape == (1, 1, 640, 352)
elif what == 'music':
    sys.path.insert(0, os.environ['LEMO_LIB'])
    import numpy as np
    from core.audio import sampler as S
    for inst, p in (('contrabass_pizz', 'G2'), ('marimba', 'C4'), ('guitar_nylon', 'E3'), ('jazz_bass', 'E2')):          # one from each instrument pack
        assert np.abs(S.render([(0, inst, p, .5, .6, 0)], dur=1)).max() > .001, f'{inst} is silent'
