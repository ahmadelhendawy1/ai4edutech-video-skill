#!/usr/bin/env python3
"""Turn a storyboard into ready-to-paste Google Flow / Veo shot prompts plus the ingredient pictures for each shot.

Usage
  python flow_prompts.py storyboard.json --out flow/
Writes flow/flow_shots.md (human checklist) and flow/flow_shots.json (for an agent driving Flow).
Each prompt is assembled from fixed library blocks: style + characters + action + setting + camera + rules.
"""
import argparse, json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from library import load_index, pose

RULES = ('No text, letters, numbers, captions or subtitles anywhere in the frame. No speech and no lip movement for talking; '
         'keep mouths closed or smiling unless the action says otherwise. Keep every character exactly like the reference pictures: '
         'same face, hair or hijab, outfit, colours and proportions. Smooth, natural, physically believable motion; no morphing.')


def build(idx, sb):
    style = sb['video'].get('style', '3d'); ratio = sb['video'].get('ratio', '16:9')
    recipe = next(s for s in idx['styles'] if s['id'] == style)['prompt']
    chars = {c['id']: c for c in idx['characters']}
    bgs = {b['id']: b for b in idx['settings']['backgrounds']}
    cams = {c['id']: c for c in idx['settings']['camera']}
    out = []
    for i, shot in enumerate(sb['shots'], 1):
        ingredients, blocks = [], []
        for c in shot.get('characters', []):
            ch = chars[c['id']]; first = c.get('poses', [c.get('pose', 'base')])[0]
            p, used = pose(idx, style, c['id'], first)
            ingredients.append(p.get('original', p['image']))
            where = f" {c['position']}" if c.get('position') else ''
            blocks.append(f"{ch['name']} ({ch['prompt']}){where}")
        setting = shot.get('setting'); bg = None
        if setting:
            bg = bgs.get(setting if '/' in setting else f'{style}/{setting}') or bgs.get(f"3d/{setting.split('/')[-1]}")
            ingredients.append(bg['image'])
        cam = cams.get(shot.get('camera', 'static'), cams['static'])
        cue_text = '. Then '.join(c['action'].rstrip('.') for c in shot.get('cues', []))
        prompt = (f"{recipe} {ratio} frame, {shot['duration']:.0f} seconds.\n"
                  f"Characters: {'; '.join(blocks) if blocks else 'none'}.\n"
                  f"Setting: {bg['prompt'] if bg else 'plain light background'}.\n"
                  f"Action, in this order: {shot['action'].rstrip('.')}{('. Then ' + cue_text) if cue_text else ''}.\n"
                  f"Camera: {cam['prompt']}.\n{RULES}")
        out.append(dict(shot=shot['id'], index=i, seconds=shot['duration'], mode='ingredients' if len(ingredients) > 1 else 'frames',
                        ingredients=ingredients[:3], prompt=prompt, narration=shot.get('narration', ''),
                        save_as=f"clips/{i:02d}_{shot['id']}.mp4"))
    return out


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('storyboard'); ap.add_argument('--out', default='flow'); a = ap.parse_args()
    idx = load_index(); sb = json.load(open(a.storyboard, encoding='utf-8')); shots = build(idx, sb)
    os.makedirs(a.out, exist_ok=True)
    json.dump(shots, open(os.path.join(a.out, 'flow_shots.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    with open(os.path.join(a.out, 'flow_shots.md'), 'w', encoding='utf-8') as f:
        f.write(f"# Flow shots: {sb['video'].get('title', '')}\n\nFor each shot: add the ingredient pictures, paste the prompt, generate WITHOUT speech, download as the file name shown.\n\n")
        for s in shots:
            f.write(f"## {s['index']:02d} · {s['shot']} · {s['seconds']:.1f}s\n\nNarration (added later, not in the clip): {s['narration']}\n\nIngredients:\n")
            f.write(''.join(f'- {u}\n' for u in s['ingredients']))
            f.write(f"\nPrompt:\n```\n{s['prompt']}\n```\n\nSave as `{s['save_as']}`\n\n")
    print(f'{len(shots)} shots -> {a.out}/flow_shots.md')


if __name__ == '__main__':
    main()
