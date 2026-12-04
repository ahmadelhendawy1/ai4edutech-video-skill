#!/usr/bin/env python3
"""AI4EduTech Asset Library client: read index.json, search it, resolve style -> character -> pose, download with a cache.

Usage
  python library.py info
  python library.py search apple                  # any words, English or Arabic
  python library.py search wave --kind pose --character nour
  python library.py pose comic nour wave          # falls back to 3d if the style is missing
  python library.py fetch --storyboard storyboard.json --out assets/            # motion graphics: cut-out PNGs only (default)
  python library.py fetch --storyboard storyboard.json --out assets/ --mode flow   # Flow / Veo: original JPGs only
  python library.py styles science lab                                             # the 50 code-drawn motion styles (palette, font, signature), optional filter words
  python library.py styles --visuals none                                          # only styles drawn fully in code (no pictures); also: library, photos
  python library.py styles --trending                                              # the styles trending in 2026
  python library.py looks                                                          # the look menu to offer the teacher before starting
  python library.py sweep apple fruit تفاح                                         # every kind, plus the full list of hands and states
  python library.py fetch characters/3d/nour/wave.png objects/food/red-apple.png --out assets/

Environment
  AI4E_LIBRARY   index location: a local GitHub clone/index or a GitHub raw URL
  AI4E_CACHE     cache folder; downloads use an isolated GitHub cache namespace
"""
import argparse, json, os, sys, time, urllib.request, urllib.error, urllib.parse, shutil

BASE = 'https://raw.githubusercontent.com/ahmadelhendawy1/ai4edutech-asset-library/main/'
DEFAULT = BASE + 'index.json'
CACHE = os.path.join(os.path.expanduser(os.environ.get('AI4E_CACHE', '~/.cache/ai4e-library')), 'github-v1')


def _get(url):
    if not url.startswith(BASE):
        raise ValueError('Only the configured GitHub asset repository is allowed')
    req = urllib.request.Request(url, headers={'User-Agent': 'ai4e-library/1.3'})
    data = None
    for attempt in range(4):                      # wait and retry on 'too many requests' and server hiccups, as the library README promises
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                if not r.geturl().startswith(BASE):
                    raise ValueError('Unexpected asset download destination')
                data = r.read()
            break
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 504) and attempt < 3:
                time.sleep(min(30, float(e.headers.get('Retry-After') or 2 ** (attempt + 1)))); continue
            raise
        except (urllib.error.URLError, TimeoutError):
            if attempt < 3: time.sleep(2 ** (attempt + 1)); continue
            raise
    if not data or data.startswith(b'version https://git-lfs.github.com/spec/v1'):
        raise ValueError('Empty file or Git LFS pointer; obtain actual bytes from the GitHub repository')
    return data


def load_index(src=None):
    src = src or os.environ.get('AI4E_LIBRARY', DEFAULT)
    if os.path.isdir(src):
        src = os.path.join(src, 'index.json')
    local_root = None
    if os.path.exists(src):
        with open(src, encoding='utf-8') as f:
            idx = json.load(f)
        local_root = os.path.dirname(os.path.abspath(src))
    else:
        if not src.startswith(BASE):
            raise ValueError('Index must be from the configured GitHub repository or a local copy')
        os.makedirs(CACHE, exist_ok=True)
        cp = os.path.join(CACHE, 'index.json')
        try:
            data = _get(src)
            idx = json.loads(data)
            with open(cp, 'wb') as f:
                f.write(data)
        except (OSError, ValueError) as e:
            if not os.path.exists(cp):
                sys.exit(f'Cannot reach the GitHub index ({e}). Use the GitHub connector or set AI4E_LIBRARY to the bundled index/local GitHub clone. Asset downloads still require GitHub access.')
            print(f'warning: using cached GitHub index ({e})', file=sys.stderr)
            with open(cp, encoding='utf-8') as f:
                idx = json.load(f)
    # The selected repository is authoritative, even if index metadata changes.
    idx['base_url'] = BASE
    if local_root:
        idx['_local_root'] = local_root
    return idx


def rel(idx, url):
    if url.startswith(BASE):
        url = url[len(BASE):]
    decoded = urllib.parse.unquote(url)
    if (not url or '://' in decoded or decoded.startswith(('/', '\\'))
            or '\\' in decoded or ':' in decoded
            or any(x in ('', '.', '..') for x in decoded.split('/'))):
        raise ValueError('Expected a safe relative asset path or configured GitHub raw URL')
    return url


def fetch(idx, paths, out):
    """Copy from a local GitHub clone or download only from its canonical raw URL."""
    got = []
    for p in paths:
        p = rel(idx, p)
        dst = os.path.join(out, p)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        if os.path.isfile(dst) and os.path.getsize(dst) > 0:
            got.append(dst)
            continue
        local = os.path.join(idx.get('_local_root', ''), p)
        if idx.get('_local_root') and os.path.isfile(local) and os.path.getsize(local) > 0:
            shutil.copy(local, dst)
        else:
            cp = os.path.join(CACHE, p)
            if not os.path.isfile(cp) or os.path.getsize(cp) == 0:
                data = _get(BASE + p)
                os.makedirs(os.path.dirname(cp), exist_ok=True)
                temp = cp + '.part'
                with open(temp, 'wb') as f:
                    f.write(data)
                os.replace(temp, cp)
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


def storyboard_paths(idx, sb, mode='motion'):
    """every library file a storyboard needs: cut-outs for the engine, originals for Flow"""
    style = sb['video'].get('style', '3d'); paths = set()
    bgs = {b['id']: b for b in idx['settings']['backgrounds']}
    objs = {o['id']: o for o in idx['objects']}
    for shot in sb['shots']:
        for c in shot.get('characters', []):
            for name in c.get('poses', [c.get('pose', 'base')]):
                p, _ = pose(idx, style, c['id'], name)
                if mode in ('motion', 'both'): paths.add(p['image'])
                if mode in ('flow', 'both'): paths.add(p.get('original', p['image']))
        s = shot.get('setting')
        if s:
            key = s if '/' in s else f'{style}/{s}'
            b = bgs.get(key) or bgs.get(f'3d/{s.split("/")[-1]}')
            if not b: raise KeyError(f'no background {s!r}')
            paths.add(b['image'])
        for o in shot.get('objects', []):
            paths.add(objs[o]['image'] if o in objs else o)
    return sorted(rel(idx, p) for p in paths)


def sweep(idx, words):
    """Search every kind for each word (English or Arabic), then always list the motion helpers, which have no Arabic names."""
    seen = set()
    for w in words:
        print(f'== {w}')
        for sc, kind, ident, url in search(idx, [w], limit=12):
            if (kind, ident) not in seen:
                seen.add((kind, ident)); print(f'  {kind:10} {ident:38} {rel(idx, url)}')
    print('== all hands :', ', '.join(h['name'] for h in idx['motion_helpers']['hands']))
    print('== all states:', ', '.join(h['name'] for h in idx['motion_helpers']['states']))
    print('== backgrounds (3d):', ', '.join(b['scene'] for b in idx['settings']['backgrounds'] if b['style'] == '3d'))
    print('== object categories:', ', '.join(sorted({o['category'] for o in idx['objects']})))


def styles(idx, words, visuals=None, trending=False):
    """List the code-drawn motion styles (mode == 'code'): what pictures they need, look, palette, font and signature move.
    visuals: 'none' (drawn fully in code, no pictures), 'library' (uses library characters/props), 'photos' (real photographs)."""
    w = [x.lower() for x in words]
    for s in idx['styles']:
        if s.get('mode') != 'code': continue
        if visuals and s.get('visuals') != visuals: continue
        if trending and not s.get('trending'): continue
        text = ' '.join(str(s.get(k, '')) for k in ('id', 'name', 'name_ar', 'signature', 'implementation')).lower()
        if w and not any(x in text for x in w): continue
        print(f"{s['id']}{' *' if s.get('trending') else ''}  {s['name']} / {s['name_ar']}  needs={s.get('visuals', '?')}  font={s.get('font')} entry={s.get('entry')}\n    palette: {' '.join(s.get('palette', []))}\n    signature: {s['signature']}\n    how: {s['implementation']}")


LOOK_GROUPS = [
    ('3d', '3D characters (default)', 'شخصيات 3D (الأساسي)', 'library', 'The 12 library characters in 3D with props and backgrounds.'),
    ('art', 'Other art styles', 'ستايلات رسم تانية', 'library', 'Comic, watercolor and paper for all 12; flat, clay and felt for Gedo, Mona, Omar and Malak.'),
    ('code', 'Drawn in code, no pictures', 'رسم بالكود من غير صور', 'none', 'Stickman, whiteboard, chalkboard, kinetic text, infographics, maps, blueprint, pixel art and more.'),
    ('photos', 'Documentary with real photos', 'وثائقي بصور حقيقية', 'photos', 'Verified photos, documents and maps from museums, science and space agencies, with credits.'),
    ('hybrid', 'Hybrid', 'مزيج', 'mixed', 'A presenter from the library explains real photos or code-drawn diagrams.'),
    ('flow', '3D cartoon with Google Flow / Veo (optional, manual)', 'كرتون 3D بـ Google Flow / Veo (اختياري)', 'library', 'Reference frames and prompts; the teacher generates the clips in their own account.'),
]


def looks(idx):
    """Print the look menu to offer the teacher before starting, with example motion styles for each group."""
    code = [s for s in idx['styles'] if s.get('mode') == 'code']
    art = [s for s in idx['styles'] if s.get('mode') != 'code' and s['id'] != '3d']
    hot = set(idx.get('looks_trending', []))
    for key, en, ar, vis, desc in LOOK_GROUPS:
        print(f"[{key}]{' * trending' if key in hot else ''} {en} / {ar}\n    {desc}")
        if key == 'art':
            print('    styles: ' + ', '.join(f"{s['id']} ({len(s.get('characters', []))} characters)" for s in art))
        elif vis in ('none', 'photos'):
            ex = [f"{s['id']}{'*' if s.get('trending') else ''} {s['name']} / {s['name_ar']}" for s in code if s.get('visuals') == vis]
            print(f"    {len(ex)} motion styles: " + '; '.join(ex))
    tr = [f"{s['id']} {s['name']}" for s in code if s.get('trending')]
    print('\n* trending in 2026: ' + ', '.join(tr))
    fin = idx.get('finishes', [])
    if fin: print('finishes for any look: ' + '; '.join(f"{f['name']} / {f['name_ar']}" for f in fin))
    print('formats: full lesson video, or a short reel of 20-30 s; a long lesson can be split into a series of short parts')


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    sub.add_parser('info')
    s = sub.add_parser('search'); s.add_argument('words', nargs='+'); s.add_argument('--kind'); s.add_argument('--character')
    p = sub.add_parser('pose'); p.add_argument('style'); p.add_argument('character'); p.add_argument('name')
    f = sub.add_parser('fetch'); f.add_argument('paths', nargs='*'); f.add_argument('--storyboard'); f.add_argument('--out', default='assets'); f.add_argument('--mode', choices=['motion', 'flow', 'both'], default='motion')
    w = sub.add_parser('sweep'); w.add_argument('words', nargs='+')
    y = sub.add_parser('styles'); y.add_argument('words', nargs='*'); y.add_argument('--visuals', choices=['none', 'library', 'photos']); y.add_argument('--trending', action='store_true')
    sub.add_parser('looks')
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
    elif a.cmd == 'styles':
        styles(idx, a.words, a.visuals, a.trending)
    elif a.cmd == 'looks':
        looks(idx)
    elif a.cmd == 'sweep':
        sweep(idx, a.words)
    elif a.cmd == 'fetch':
        paths = list(a.paths)
        if a.storyboard: paths += storyboard_paths(idx, json.load(open(a.storyboard, encoding='utf-8')), a.mode)
        for g in fetch(idx, paths, a.out): print(g)


if __name__ == '__main__':
    main()
