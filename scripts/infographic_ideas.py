#!/usr/bin/env python3
"""Find infographic ideas in the Nano Banana prompt book (Super Designer, by AI4EduTech) to inspire a lesson video.
See reference/infographic-inspiration.md for how to use them.

  python infographic_ideas.py categories                         list the book's 34 categories and counts
  python infographic_ideas.py find "water cycle" [--subject sciences] [--tag "Morphic Glass"] [--shape 9:16] [-n 6]
        best matching prompts for a lesson: id, title, tags, and the look / layout lines to borrow
  python infographic_ideas.py show "#NEW8" [--ar]                  the full prompt (English, or Arabic with --ar)

The book is read from --book <path to nanabana_prompts.json>, or the NANO_BANANA_BOOK environment variable,
or library/nano-banana/nanabana_prompts.json in the skill folder, or the AI4EduTech library on GitHub.
"""
import argparse, json, os, re, sys, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
REMOTE = 'https://raw.githubusercontent.com/ahmadelhendawy1/ai4edutech-asset-library/main/nano-banana/nanabana_prompts.json'
SECTIONS = ('STYLE', 'VISUAL STYLE', 'LAYOUT', 'CANVAS', 'BACKGROUND', 'COLOR', 'COLOURS', 'COLORS', 'PALETTE', 'TYPOGRAPHY', 'MAIN CONCEPT', 'ICONS', 'MOTION')


def load(book):
    for p in [book, os.environ.get('NANO_BANANA_BOOK'), os.path.join(HERE, '..', 'library', 'nano-banana', 'nanabana_prompts.json')]:
        if p and os.path.exists(p):
            return json.load(open(p, encoding='utf-8'))
    try:
        with urllib.request.urlopen(REMOTE, timeout=30) as r:
            return json.loads(r.read().decode('utf-8'))
    except Exception as e:
        sys.exit(f'The prompt book is not available here ({e}). Upload nanabana_prompts.json and pass --book <path>.')


def prompts(d):
    for c in d['categories']:
        for p in c['prompts']:
            yield c, p


def words(s):
    return set(w for w in re.findall(r'[\w؀-ۿ]+', (s or '').lower()) if len(w) > 2)


def shape(p):
    t = p.get('prompt_en', '') + ' ' + ' '.join(p.get('tags', []))
    return '9:16' if '9:16' in t or 'vertical' in t.lower() else '16:9' if '16:9' in t or 'landscape' in t.lower() else '1:1' if '1:1' in t else 'any'


def borrow(text):
    """The look and layout lines of a prompt: what to rebuild in code."""
    out, cur = [], None
    for line in text.replace('. ', '.\n').splitlines():
        s = line.strip()
        m = re.match(r'([A-Z][A-Z /&]+):\s*(.*)', s)
        if m:
            cur = m.group(1).strip() if m.group(1).strip() in SECTIONS else None
            s = m.group(2)
        if cur and s:
            out.append(f'{cur.lower()}: {s.lstrip("- ")}')
    if not out:
        out = [x.strip() for x in re.split(r'(?<=\.)\s+', text) if re.match(r'(Style|Layout|Background|Canvas)', x.strip())]
    return out[:8]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('cmd', choices=['categories', 'find', 'show']); ap.add_argument('query', nargs='?', default='')
    ap.add_argument('--book'); ap.add_argument('--subject'); ap.add_argument('--tag'); ap.add_argument('--shape'); ap.add_argument('-n', type=int, default=6)
    ap.add_argument('--ar', action='store_true')
    o = ap.parse_args(); d = load(o.book)
    if o.cmd == 'categories':
        for c in d['categories']:
            print(f"{c['id']:22} {len(c['prompts']):3}  {c['name']}")
        print(f"{sum(len(c['prompts']) for c in d['categories'])} prompts, book version {d.get('meta', {}).get('version', '?')}")
    elif o.cmd == 'show':
        for c, p in prompts(d):
            if p['id'].lower() == o.query.lower():
                print(f"{p['id']}  {p['title']}  [{c['name']}]  tags: {', '.join(p.get('tags', []))}\n")
                print(p['prompt_ar'] if o.ar and p.get('prompt_ar') else p['prompt_en']); return
        sys.exit(f'No prompt with id {o.query}')
    else:
        q = words(o.query); hits = []
        for c, p in prompts(d):
            if o.subject and o.subject.lower() not in (c['id'] + ' ' + c['name']).lower(): continue
            if o.tag and o.tag.lower() not in ' '.join(p.get('tags', [])).lower(): continue
            if o.shape and shape(p) not in (o.shape, 'any'): continue
            head = words(' '.join([p.get('title', ''), p.get('title_ar', ''), p.get('description', ''), p.get('description_ar', ''), p.get('keywords', ''), ' '.join(p.get('tags', [])), c['name']]))
            body = words(p.get('prompt_en', ''))
            score = 3 * len(q & head) + len(q & body) + (1 if '{{LESSON_TOPIC}}' in p.get('prompt_en', '') or 'Any Topic' in p.get('tags', []) else 0)
            hits.append((score, c, p))
        hits.sort(key=lambda x: -x[0])
        for score, c, p in hits[:o.n]:
            print(f"\n{p['id']}  {p['title']}   [{c['name']}]  shape {shape(p)}")
            print('   tags: ' + ', '.join(p.get('tags', [])))
            print('   idea: ' + (p.get('description') or ''))
            for b in borrow(p.get('prompt_en', '')): print('   - ' + b[:150])
        print(f"\nFull prompt: python infographic_ideas.py show \"<id>\"   (add --ar for Arabic)")


if __name__ == '__main__':
    main()
