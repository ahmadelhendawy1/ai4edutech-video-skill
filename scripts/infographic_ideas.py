#!/usr/bin/env python3
"""Search the Nano Banana prompt book (Super Designer, by AI4EduTech): 344 bilingual infographic prompts in 34 categories.

The book ships locked (nanabana_prompts.enc, AES-256). Buyers get the password from AI4EduTech.
Give it with --password, or the NANO_BANANA_PASSWORD environment variable. It is never stored.

  python infographic_ideas.py check      --password <pw>             does the password open the book?
  python infographic_ideas.py categories --password <pw>             the 34 categories and counts
  python infographic_ideas.py find "water cycle" --password <pw> [--subject sciences] [--tag "Morphic Glass"] [--shape 9:16] [-n 6]
        best matching prompts for a lesson: id, title, tags, idea, and the look / layout lines to borrow
  python infographic_ideas.py show "#NEW8" --password <pw> [--ar]    one full prompt (English, or Arabic with --ar)
  python infographic_ideas.py fill "#EP1" --password <pw> --topic "دورة المياه" [--subject Science] [--grade "Grade 4"] [--lang ar]
        the prompt with {{LESSON_TOPIC}}, {{SUBJECT}}, {{GRADE_LEVEL}} filled in, ready to adapt

Where the book is looked for: --book <file>, then nanabana_prompts.enc in book/, library/nano-banana/ or next to this script,
then the AI4EduTech video skill on GitHub. A plain nanabana_prompts.json (the owner's copy) is read without a password.
"""
import argparse, base64, hashlib, json, os, re, shutil, subprocess, sys, tempfile, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
REMOTE = 'https://raw.githubusercontent.com/ahmadelhendawy1/ai4edutech-video-skill/main/library/nano-banana/nanabana_prompts.enc'
LOCAL = [os.path.join(HERE, *p) for p in (('..', 'book', 'nanabana_prompts.enc'), ('..', 'library', 'nano-banana', 'nanabana_prompts.enc'), ('nanabana_prompts.enc',))]
SECTIONS = ('STYLE', 'VISUAL STYLE', 'LAYOUT', 'CANVAS', 'BACKGROUND', 'COLOR', 'COLOURS', 'COLORS', 'PALETTE', 'TYPOGRAPHY', 'MAIN CONCEPT', 'ICONS', 'MOTION')
ITER = 200000


def _key_iv(pw, salt):
    k = hashlib.pbkdf2_hmac('sha256', pw.encode('utf-8'), salt, ITER, 48)
    return k[:32], k[32:]


def decrypt(blob, pw):
    """File format = openssl enc -aes-256-cbc -pbkdf2 -iter 200000 -md sha256 -salt (base64). Tries Python 'cryptography', then the openssl command."""
    raw = base64.b64decode(blob)
    if raw[:8] != b'Salted__': raise ValueError('not a locked book file')
    salt, body = raw[8:16], raw[16:]
    try:
        from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        key, iv = _key_iv(pw, salt); d = Cipher(algorithms.AES(key), modes.CBC(iv)).decryptor()
        out = d.update(body) + d.finalize(); n = out[-1]
        if not 1 <= n <= 16 or out[-n:] != bytes([n]) * n: raise ValueError('wrong password')
        return out[:-n]
    except ImportError:
        pass
    if not shutil.which('openssl'): sys.exit('Unlocking needs the openssl command or: pip install cryptography')
    with tempfile.NamedTemporaryFile(delete=False) as f: f.write(raw); src = f.name
    try:
        r = subprocess.run(['openssl', 'enc', '-d', '-aes-256-cbc', '-pbkdf2', '-iter', str(ITER), '-md', 'sha256', '-in', src, '-pass', 'env:NB_PW'],
                           capture_output=True, env={**os.environ, 'NB_PW': pw})
    finally:
        os.unlink(src)
    if r.returncode: raise ValueError('wrong password')
    return r.stdout


def load(book, pw):
    blob = None
    for p in [book] + LOCAL:
        if p and os.path.exists(p):
            if p.endswith('.json'): return json.load(open(p, encoding='utf-8'))
            blob = open(p, 'rb').read(); break
    if blob is None:
        try:
            with urllib.request.urlopen(REMOTE, timeout=30) as r: blob = r.read()
        except Exception as e:
            sys.exit(f'The prompt book is not reachable here ({e}). Upload nanabana_prompts.enc and pass --book <path>.')
    pw = pw or os.environ.get('NANO_BANANA_PASSWORD')
    if not pw: sys.exit('LOCKED: the prompt book needs its password (--password, or NANO_BANANA_PASSWORD). Ask the user for it; buyers get it from AI4EduTech.')
    try:
        return json.loads(decrypt(blob, pw).decode('utf-8'))
    except Exception:
        sys.exit('WRONG PASSWORD: the prompt book did not open. Ask the user to check the password.')


def prompts(d):
    for c in d['categories']:
        for p in c['prompts']: yield c, p


def words(s):
    return set(w for w in re.findall(r'[\w؀-ۿ]+', (s or '').lower()) if len(w) > 2)


def shape(p):
    t = p.get('prompt_en', '') + ' ' + ' '.join(p.get('tags', []))
    return '9:16' if '9:16' in t or 'vertical' in t.lower() else '16:9' if '16:9' in t or 'landscape' in t.lower() else '1:1' if '1:1' in t else 'any'


def borrow(text):
    out, cur = [], None
    for line in text.replace('. ', '.\n').splitlines():
        s = line.strip(); m = re.match(r'([A-Z][A-Z /&]+):\s*(.*)', s)
        if m:
            cur = m.group(1).strip() if m.group(1).strip() in SECTIONS else None; s = m.group(2)
        if cur and s: out.append(f'{cur.lower()}: {s.lstrip("- ")}')
    if not out: out = [x.strip() for x in re.split(r'(?<=\.)\s+', text) if re.match(r'(Style|Layout|Background|Canvas)', x.strip())]
    return out[:8]


def get(d, pid):
    for c, p in prompts(d):
        if p['id'].lower() == pid.lower(): return c, p
    sys.exit(f'No prompt with id {pid}')


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('cmd', choices=['check', 'categories', 'find', 'show', 'fill']); ap.add_argument('query', nargs='?', default='')
    ap.add_argument('--book'); ap.add_argument('--password'); ap.add_argument('--subject'); ap.add_argument('--tag'); ap.add_argument('--shape')
    ap.add_argument('-n', type=int, default=6); ap.add_argument('--ar', action='store_true')
    ap.add_argument('--topic'); ap.add_argument('--grade'); ap.add_argument('--lang', choices=['ar', 'en'])
    o = ap.parse_args(); d = load(o.book, o.password)
    if o.cmd == 'check':
        print(f"OPEN: {sum(1 for _ in prompts(d))} prompts in {len(d['categories'])} categories, book version {d.get('meta', {}).get('version', '?')}")
    elif o.cmd == 'categories':
        for c in d['categories']: print(f"{c['id']:22} {len(c['prompts']):3}  {c['name']}")
    elif o.cmd == 'show':
        c, p = get(d, o.query)
        print(f"{p['id']}  {p['title']}  [{c['name']}]  shape {shape(p)}  tags: {', '.join(p.get('tags', []))}\n")
        print(p['prompt_ar'] if o.ar and p.get('prompt_ar') else p['prompt_en'])
    elif o.cmd == 'fill':
        c, p = get(d, o.query); t = p['prompt_ar'] if o.lang == 'ar' and p.get('prompt_ar') else p['prompt_en']
        for k, v in (('LESSON_TOPIC', o.topic), ('TOPIC', o.topic), ('SUBJECT', o.subject or c['name']), ('GRADE_LEVEL', o.grade), ('GRADE LEVEL', o.grade), ('GRADE', o.grade)):
            if v:
                t = re.sub(r'\{\{\s*' + k.replace(' ', '_') + r'\s*\}\}', v, t)
                t = re.sub(r'\[' + k + r'\]', v, t)
        left = sorted(set(re.findall(r'\{\{\s*(\w+)\s*\}\}', t)) | set(re.findall(r'\[([A-Z][A-Z _]{2,})\]', t)))
        print(t + (f"\n\n[still to fill: {', '.join(left)}]" if left else ''))
    else:
        q = words(o.query); hits = []
        for c, p in prompts(d):
            if o.subject and o.subject.lower() not in (c['id'] + ' ' + c['name']).lower(): continue
            if o.tag and o.tag.lower() not in ' '.join(p.get('tags', [])).lower(): continue
            if o.shape and shape(p) not in (o.shape, 'any'): continue
            head = words(' '.join([p.get('title', ''), p.get('title_ar', ''), p.get('description', ''), p.get('description_ar', ''), p.get('keywords', ''), ' '.join(p.get('tags', [])), c['name']]))
            score = 3 * len(q & head) + len(q & words(p.get('prompt_en', ''))) + (1 if '{{LESSON_TOPIC}}' in p.get('prompt_en', '') or 'Any Topic' in p.get('tags', []) else 0)
            hits.append((score, c, p))
        hits.sort(key=lambda x: -x[0])
        for score, c, p in hits[:o.n]:
            print(f"\n{p['id']}  {p['title']}   [{c['name']}]  shape {shape(p)}")
            print('   tags: ' + ', '.join(p.get('tags', [])))
            print('   idea: ' + (p.get('description') or '') + (f"  |  {p['description_ar']}" if p.get('description_ar') else ''))
            for b in borrow(p.get('prompt_en', '')): print('   - ' + b[:150])
        print('\nFull prompt: show "<id>"  (--ar for Arabic)   Filled for a lesson: fill "<id>" --topic ...')


if __name__ == '__main__':
    main()
