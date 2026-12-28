"""Downloads the models for `bash kit.sh setup`: get.py modnet <file> <revision> <sha256>   |   get.py speech

Certificates are checked by the system, which is right on most computers. Some computers and sandboxes do not allow
that. Then it runs itself once more: plain downloads, certificates checked with Python's own list."""
import hashlib
import os
import shutil
import ssl
import subprocess
import sys

import huggingface_hub as hf

if os.environ.get('KIT_PLAIN'):
    import httpx2
    hf.set_client_factory(lambda: httpx2.Client(verify=ssl.create_default_context(), follow_redirects=True, timeout=60))


def main(what, *a):
    if what == 'modnet':
        out, rev, sha = a
        f = hf.hf_hub_download('Xenova/modnet', 'onnx/model.onnx', revision=rev)
        if hashlib.sha256(open(f, 'rb').read()).hexdigest() != sha:
            sys.exit('the file is not the one we tested')
        shutil.copy(f, out)
    else:
        from faster_whisper import download_model
        for size in ('small', 'medium'):
            download_model(size)
            print('speech model', size, 'is here', flush=True)


try:
    main(*sys.argv[1:])
except Exception as e:
    if os.environ.get('KIT_PLAIN'):
        raise
    print('trying a second way:', type(e).__name__, flush=True)
    sys.exit(subprocess.run([sys.executable, __file__, *sys.argv[1:]], env={**os.environ, 'KIT_PLAIN': '1', 'HF_HUB_DISABLE_XET': '1'}).returncode)
