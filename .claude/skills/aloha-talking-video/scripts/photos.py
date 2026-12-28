"""Real photos and logos from Wikimedia Commons, with author and licence. Run through:

    bash kit.sh photos <edit folder> find "BOOKOFF store" "古本屋 店内"
    bash kit.sh photos <edit folder> get 04_shop="BOOKOFF Nara Higashiyama store.jpg" 04_logo="Bookoff Corporation Logo.svg" sheet.jpg
    bash kit.sh photos <edit folder> add 04_bag=<path to the file> "Pexels licence" "Author" https://page   a photo from elsewhere

get saves into assets/, notes the source in assets/credits.json and draws a sheet to look at.
"""
import io
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

from PIL import Image, ImageDraw

edit, step, a = Path(sys.argv[1]), sys.argv[2], sys.argv[3:]
A = edit / 'assets'
CREDITS = A / 'credits.json'
plain = lambda s: re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', s or '')).strip()
bad = lambda lic: not lic or re.search(r'\b(NC|ND)\b|fair use|non-free', lic, re.I)


def load(url):
    for wait in (3, 10, 30, 0):                              # Wikimedia asks fast callers to slow down
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'video-kit/1.0'}), timeout=60).read()
        except urllib.error.HTTPError as e:
            if e.code not in (429, 503) or not wait:
                raise
            time.sleep(wait)


def ask(**q):
    u = 'https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode(dict(q, format='json', action='query', prop='imageinfo', iiextmetadatafilter='LicenseShortName|LicenseUrl|Artist'))
    for wait in (4, 10, 25, 0):
        j = json.loads(load(u))
        if 'error' not in j:
            return sorted(j.get('query', {}).get('pages', {}).values(), key=lambda p: p.get('index', 0))
        if 'busy' not in j['error'].get('code', '') or not wait:
            raise SystemExit('Wikimedia says: ' + j['error'].get('info', 'error') )
        time.sleep(wait)


def find(*words):
    for w in words:
        print('##', w)
        found = ask(generator='search', gsrnamespace=6, gsrlimit=8, gsrsearch=w, iiprop='size|mime|extmetadata')
        found = [p for p in found if p['imageinfo'][0]['mime'].startswith('image/')]
        if not found:
            print('nothing found: try other words, or the language of the place')
        for p in found:
            i = p['imageinfo'][0]
            m = {k: plain(v.get('value')) for k, v in i.get('extmetadata', {}).items()}
            lic = m.get('LicenseShortName', '')
            print(' | '.join([p['title'][5:], f"{i['width']}x{i['height']}", (lic or 'no licence') + (' DO NOT USE' if bad(lic) else ''), m.get('Artist', '')[:40]]))


def save(key, data, info):
    if not re.fullmatch(r'[\w-]+', key):
        raise SystemExit(f'{key}: use letters, numbers, - and _ only, such as 04_shop')
    A.mkdir(exist_ok=True)
    im = Image.open(io.BytesIO(data))
    clear = im.mode in ('RGBA', 'LA', 'P')
    im = im.convert('RGBA' if clear else 'RGB')
    name = f"{key}.{'png' if clear else 'jpg'}"
    im.save(A / name, quality=93)
    cred = json.loads(CREDITS.read_text(encoding='utf-8')) if CREDITS.exists() else {}
    cred[name] = info
    CREDITS.write_text(json.dumps(cred, ensure_ascii=False, indent=1), encoding='utf-8')
    print('DO NOT USE' if bad(info['license']) else 'saved', name, f'{im.size[0]}x{im.size[1]}', info['license'], '|', info['artist'])
    t = Image.new('RGB', im.size, 'white')
    t.paste(im, mask=im.getchannel('A') if clear else None)
    t.thumbnail((300, 220))
    c = Image.new('RGB', (310, 250), 'white')
    c.paste(t, (5, 5))
    ImageDraw.Draw(c).text((5, 230), f"{key} {im.size[0]}x{im.size[1]} {info['license']}", fill='black')
    return c


def get(*args):
    sheet = args[-1] if '=' not in args[-1] else None
    thumbs = []
    for it in args[:-1] if sheet else args:
        key, f = it.split('=', 1)
        p = next(iter(ask(titles='File:' + f, iiprop='url|size|extmetadata', iiurlwidth=1920)), {})
        if 'imageinfo' not in p:
            print('NOT FOUND', key, f)
            continue
        i = p['imageinfo'][0]
        m = {k: plain(v.get('value')) for k, v in i.get('extmetadata', {}).items()}
        src = i['url'] if i['width'] <= 1920 and not f.lower().endswith('.svg') else i['thumburl']
        thumbs.append(save(key, load(src), {'file': f, 'page': i['descriptionurl'], 'src': src, 'license': m.get('LicenseShortName', ''), 'licenseUrl': m.get('LicenseUrl', ''), 'artist': m.get('Artist', '')}))
    if sheet and thumbs:
        n = min(6, len(thumbs))
        s = Image.new('RGB', (310 * n, 250 * -(-len(thumbs) // n)), 'white')
        for i, t in enumerate(thumbs):
            s.paste(t, (310 * (i % n), 250 * (i // n)))
        s.save(sheet, quality=88)
        print('look at', sheet)


def add(it, lic, artist, page):
    key, f = it.split('=', 1)
    save(key, Path(f).read_bytes(), {'file': Path(f).name, 'page': page, 'src': page, 'license': lic, 'licenseUrl': '', 'artist': artist})


{'find': find, 'get': get, 'add': add}[step](*a)
