#!/usr/bin/env python3
"""AI4EduTech Asset Library client: read index.json, search it, resolve style -> character -> pose, download with a cache.

Usage
  python library.py info
  python library.py search apple                  # any words, English or Arabic
  python library.py search wave --kind pose --character nour
  python library.py pose comic nour wave          # falls back to 3d if the style is missing
  python library.py fetch --storyboard storyboard.json --out assets/
  python library.py fetch characters/3d/nour/wave.png objects/food/red-apple.png --out assets/

Environment
  AI4E_LIBRARY   index location: a local folder or file, or a URL (default: GitHub, then Hugging Face)
  AI4E_SOURCE    'github' (default: GitHub first, Hugging Face if GitHub fails) or 'hf' (Hugging Face first)
  HF_TOKEN       optional free Hugging Face token (higher download limits)

GitHub comes first because Claude's default network settings allow github.com (and raw.githubusercontent.com)
but not huggingface.co. Both hold the same files at the same paths.
  AI4E_CACHE     cache folder (default ~/.cache/ai4e-library)
"""
import argparse, json, os, sys, time, urllib.error, urllib.request, shutil

GITHUB = 'https://raw.githubusercontent.com/ahmadelhendawy1/ai4edutech-asset-library/main/'
HF = 'https://huggingface.co/datasets/Ahmadelhendawy/ai4edutech-asset-library/resolve/main/'
BASES = [HF, GITHUB] if os.environ.get('AI4E_SOURCE', 'github').lower() == 'hf' else [GITHUB, HF]
CACHE = os.path.expanduser(os.environ.get('AI4E_CACHE', '~/.cache/ai4e-library'))


def _get(url, tries=6):
    """download one URL; waits and retries when the host says 'too many requests' (429) or has a passing error"""
    for n in range(tries):
        req = urllib.request.Request(url, headers={'User-Agent': 'ai4e-library/1.0'})
        tok = os.environ.get('HF_TOKEN')
        if tok and 'huggingface.co' in url:
            req.add_header('Authorization', f'Bearer {tok}')
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code not in (429, 500, 502, 503, 504) or n == tries - 1: raise
            wait = e.headers.get('Retry-After')
            time.sleep(min(60, float(wait) if wait and wait.isdigit() else 2 ** n + 1))
        except (urllib.error.URLError, TimeoutError) as e:
            if 'Tunnel connection failed' in str(e) or 'Forbidden' in str(e) or n == tries - 1: raise   # host blocked: go to the next mirror
            time.sleep(2 ** n)


def _get_any(p):
    """try each mirror in order; return (bytes, base used)"""
    errs = []
    for b in BASES:
        try:
            return _get(b + p), b
        except Exception as e:
            errs.append(f'{b.split("/")[2]}: {e}')
    raise OSError('; '.join(errs))


def load_index(src=None):
    src = src or os.environ.get('AI4E_LIBRARY')
    if src and os.path.isdir(src):
        src = os.path.join(src, 'index.json')
    if src and os.path.exists(src):
        idx = json.load(open(src, encoding='utf-8')); idx['_local_root'] = os.path.dirname(os.path.abspath(src)); return idx
    os.makedirs(CACHE, exist_ok=True); cp = os.path.join(CACHE, 'index.json')
    try:
        data = _get(src) if src else _get_any('index.json')[0]; open(cp, 'wb').write(data)
    except Exception as e:
        if not os.path.exists(cp):
            sys.exit(f'Cannot reach the library index ({e}). Set AI4E_LIBRARY to a local copy.')
        print(f'warning: using cached index ({e})', file=sys.stderr)
    return json.load(open(cp, encoding='utf-8'))


def rel(idx, url):
    for b in (HF, GITHUB):
        if url.startswith(b): return url[len(b):]
    return url.split('/resolve/main/', 1)[1] if '/resolve/main/' in url else url


def fetch(idx, paths, out):
    """download (or copy from a local library) each relative path into out/, keeping the folder pattern"""
    got = []
    for p in paths:
        p = rel(idx, p); dst = os.path.join(out, p); os.makedirs(os.path.dirname(dst), exist_ok=True)
        if os.path.exists(dst) and os.path.getsize(dst) > 0:
            got.append(dst); continue
        if idx.get('_local_root') and os.path.exists(os.path.join(idx['_local_root'], p)):
            shutil.copy(os.path.join(idx['_local_root'], p), dst)
        else:
            cp = os.path.join(CACHE, p)
            if not os.path.exists(cp) or os.path.getsize(cp) == 0:
                os.makedirs(os.path.dirname(cp), exist_ok=True); data = _get_any(p)[0]
                open(cp + '.part', 'wb').write(data); os.replace(cp + '.part', cp); time.sleep(.15)   # gentle pace, never a half file in the cache
            shutil.copy(cp, dst)
        got.append(dst)
    return got


def pose(idx, style, character, name):
    """style -> character -> pose, with 3d fallback. returns (entry, used_style)"""
    ch = next((c for c in idx['characters'] if c['id'] == character), None)
    if not ch:
        raise KeyError(f'no character {character!r}; have {[c["id"] for c in idx["characters"]]}')
    for st in [style, '3d']:
        for p in ch['styles'].get(st, []):
            if p['name'] == name:
                return p, st
    raise KeyError(f'no pose {name!r} for {character}; 3d poses: {[p["name"] for p in ch["styles"]["3d"]]}')


def search(idx, words, kind=None, character=None, limit=25):
    w = [x.lower() for x in words]
    hits = []
    def score(texts):
        t = ' '.join(x for x in texts if x).lower()
        return sum(1 for x in w if x in t)
    if kind in (None, 'pose'):
        for c in idx['characters']:
            if character and c['id'] != character: continue
            for p in c['styles'].get('3d', []):
                s = score([c['id'], c['name'], c['ar'], c['role'], p['name']] + p['tags'])
                if s: hits.append((s, 'pose', f"{c['id']}/{p['name']}", p['image']))
    if kind in (None, 'object'):
        for o in idx['objects']:
            s = score([o['id'], o['name'], o['name_ar'], o['category'], o['category_name'], o['category_ar']] + o['tags'])
            if s: hits.append((s, 'object', o['id'], o['image']))
    if kind in (None, 'background'):
        for b in idx['settings']['backgrounds']:
            s = score([b['id'], b['scene'], b['prompt']])
            if s: hits.append((s, 'background', b['id'], b['image']))
    if kind in (None, 'state', 'hand'):
        for k in ['states', 'hands']:
            for h in idx['motion_helpers'][k]:
                s = score([h['name']])
                if s: hits.append((s, k[:-1], h['name'], h['image']))
    if kind in (None, 'flag'):
        for f in idx['flags']:
            s = score([f['code'], f['country'], f['country_ar']])
            if s: hits.append((s, 'flag', f['code'], f['image']))
    hits.sort(key=lambda h: -h[0])
    return hits[:limit]


def storyboard_paths(idx, sb):
    """every library file a storyboard needs: cut-outs for the engine, originals for Flow"""
    style = sb['video'].get('style', '3d'); paths = set()
    bgs = {b['id']: b for b in idx['settings']['backgrounds']}
    objs = {o['id']: o for o in idx['objects']}
    for shot in sb['shots']:
        for c in shot.get('characters', []):
            for name in c.get('poses', [c.get('pose', 'base')]):
                p, _ = pose(idx, style, c['id'], name); paths.add(p['image']); paths.add(p.get('original', p['image']))
        s = shot.get('setting')
        if s:
            key = s if '/' in s else f'{style}/{s}'
            b = bgs.get(key) or bgs.get(f'3d/{s.split("/")[-1]}')
            if not b: raise KeyError(f'no background {s!r}')
            paths.add(b['image'])
        for o in shot.get('objects', []):
            paths.add(objs[o]['image'] if o in objs else o)
    return sorted(rel(idx, p) for p in paths)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    sub.add_parser('info')
    s = sub.add_parser('search'); s.add_argument('words', nargs='+'); s.add_argument('--kind'); s.add_argument('--character')
    p = sub.add_parser('pose'); p.add_argument('style'); p.add_argument('character'); p.add_argument('name')
    f = sub.add_parser('fetch'); f.add_argument('paths', nargs='*'); f.add_argument('--storyboard'); f.add_argument('--out', default='assets')
    a = ap.parse_args(); idx = load_index()
    if a.cmd == 'info':
        print(json.dumps(idx['counts'], indent=1))
        for c in idx['characters']:
            print(f"{c['id']:7} {c['name']:14} styles: {', '.join(c['available_styles'])}")
    elif a.cmd == 'search':
        for sc, kind, ident, url in search(idx, a.words, a.kind, a.character):
            print(f'{kind:10} {ident:40} {rel(idx, url)}')
    elif a.cmd == 'pose':
        e, st = pose(idx, a.style, a.character, a.name)
        if st != a.style: print(f'note: no {a.style} picture yet, using 3d (make it with the {a.style} recipe and save it back)', file=sys.stderr)
        print(json.dumps(e, ensure_ascii=False, indent=1))
    elif a.cmd == 'fetch':
        paths = list(a.paths)
        if a.storyboard: paths += storyboard_paths(idx, json.load(open(a.storyboard, encoding='utf-8')))
        for g in fetch(idx, paths, a.out): print(g)


if __name__ == '__main__':
    main()
