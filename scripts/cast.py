#!/usr/bin/env python3
"""Pick the on-screen cast, voice advice and backgrounds for a lesson video from the AI4EduTech Asset Library index.

The narrator's voice, the teacher on screen and (in a first-person story) the pupil on screen must match in gender.
Variety is seeded by the lesson title, so the same lesson always gets the same cast but different lessons rotate.

Usage
  python cast.py --teacher-gender male --subject science --grade 5 --lesson "المواد الموصلة والمواد العازلة"
  python cast.py --teacher-gender female --subject math --grade 2 --lesson "الجمع" --avoid nour --pupils 2
  python cast.py ... --story-narrator pupil      # first-person story told by a pupil: the voice must be a child's, same gender as the pupil

Options
  --teacher-gender  male | female (required; ask the teacher, never guess from a doubtful name)
  --subject         science | math | arabic | english | social | religion | sports | art | computer | any
  --grade           school grade 1-12 or learner age
  --lesson          lesson title (seed for the rotation)
  --pupils          number of supporting pupils, 0-2 (default 1)
  --sidekick        auto | none | zaki | kitto | hoody (default auto; auto adds a mascot only for grades 1-3 and some maths/computer/science lessons)
  --avoid           character ids to skip (for example the cast of the previous video)
  --story-narrator  teacher (default) | pupil
  Output also lists lip_sync_mouths_available (Karim has none; Mona, Omar, Malak, Gedo do) and two motion-style suggestions.
  --index           path to a local index.json (default: the bundled library/index.json next to the skill, else GitHub)
Prints one JSON object. Put it into project-state.json as "cast" and into storyboard.json characters.
"""
import argparse, hashlib, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

TEACHERS = {'male': ['karim'], 'female': ['mona', 'salma']}
PUPILS = {'omar': ('boy', 9), 'yassin': ('boy', 10), 'malak': ('girl', 8), 'nour': ('girl', 8)}
MASCOTS = {'zaki': 'robot helper (maths, computers, science experiments)', 'kitto': 'cat mascot (grades 1-3, fun reminders)', 'hoody': 'wise owl (facts, vocabulary, science)'}
BACKGROUNDS = {
    'science': ['lab', 'science_fair', 'classroom'], 'math': ['classroom', 'library', 'science_fair'],
    'arabic': ['library', 'classroom', 'corridor'], 'english': ['classroom', 'library', 'playground', 'city_park'],
    'social': ['museum', 'cairo_street', 'desert_pyramids', 'nile_sunset', 'souq', 'classroom'],
    'religion': ['classroom', 'library', 'cairo_rooftop'], 'sports': ['sports_field', 'playground'],
    'art': ['art_room', 'classroom'], 'computer': ['computer_lab', 'classroom'], 'any': ['classroom', 'library', 'corridor'],
}
VOICE = {
    ('male', 'teacher'): {'en': 'Warm adult male Egyptian voice, friendly teacher tone, clear and unhurried. Pick a male voice in the TTS tool.',
                          'ar': 'اختار صوت رجل مصري دافئ وواضح، بنبرة مدرّس ودود وإيقاع هادي.'},
    ('female', 'teacher'): {'en': 'Warm adult female Egyptian voice, friendly teacher tone, clear and unhurried. Pick a female voice in the TTS tool.',
                            'ar': 'اختار صوت سيدة مصرية دافئ وواضح، بنبرة مدرّسة ودودة وإيقاع هادي.'},
    ('male', 'pupil'): {'en': 'Bright young boy voice (a child or very young-sounding male voice), curious and lively.',
                        'ar': 'اختار صوت ولد صغير مرح وفضولي.'},
    ('female', 'pupil'): {'en': 'Bright young girl voice (a child or very young-sounding female voice), curious and lively.',
                          'ar': 'اختار صوت بنت صغيرة مرحة وفضولية.'},
}
MOTION = {   # suggested code-drawn motion styles (index.styles, mode=code) that sit well around the 3d library characters; the teacher's own choice wins
    'science': ['motion-19', 'motion-18', 'motion-17', 'motion-14', 'motion-43', 'motion-04'], 'math': ['motion-05', 'motion-04', 'motion-15', 'motion-49'],
    'arabic': ['motion-06', 'motion-13', 'motion-40', 'motion-20', 'motion-05'], 'english': ['motion-06', 'motion-20', 'motion-40', 'motion-30', 'motion-41'],
    'social': ['motion-22', 'motion-23', 'motion-48', 'motion-50', 'motion-45'], 'religion': ['motion-13', 'motion-06', 'motion-15'],
    'sports': ['motion-29', 'motion-36', 'motion-41'], 'art': ['motion-26', 'motion-33', 'motion-13'], 'computer': ['motion-17', 'motion-14', 'motion-02'],
    'any': ['motion-10', 'motion-07', 'motion-04'],
}
COMMON = ['explain', 'point_up', 'point_side', 'wave', 'think', 'surprise', 'cheer']


def seed(*parts):
    return int(hashlib.sha1('|'.join(map(str, parts)).encode('utf-8')).hexdigest(), 16)


def pick(options, n, *parts):
    """deterministic rotation: start at a hash-based offset and take n distinct items"""
    if not options or n <= 0:
        return []
    s = seed(*parts) % len(options)
    return [options[(s + i) % len(options)] for i in range(min(n, len(options)))]


def load_index(path=None):
    import library
    if path:
        return library.load_index(path)
    bundled = os.path.join(HERE, '..', 'library', 'index.json')
    return library.load_index(bundled if os.path.exists(bundled) else None)


def poses_of(idx, cid):
    ch = next(c for c in idx['characters'] if c['id'] == cid)
    return [p['name'] for p in ch['styles']['3d']], ch


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--teacher-gender', required=True, choices=['male', 'female'])
    ap.add_argument('--subject', default='any'); ap.add_argument('--grade', type=int, default=5); ap.add_argument('--lesson', default='lesson')
    ap.add_argument('--pupils', type=int, default=1); ap.add_argument('--sidekick', default='auto'); ap.add_argument('--avoid', nargs='*', default=[])
    ap.add_argument('--story-narrator', default='teacher', choices=['teacher', 'pupil']); ap.add_argument('--index')
    a = ap.parse_args()
    idx = load_index(a.index); have = {c['id'] for c in idx['characters']}
    age = a.grade if a.grade > 12 else a.grade + 5      # grade 1 ~ age 6, grade 5 ~ age 10

    # 1 · lead teacher: always the same gender as the voice
    leads = [t for t in TEACHERS[a.teacher_gender] if t in have and t not in a.avoid] or [t for t in TEACHERS[a.teacher_gender] if t in have]
    if a.teacher_gender == 'female' and a.subject == 'science' and len(leads) > 1:
        lead = leads[0] if seed(a.lesson, 'lead') % 2 == 0 else 'salma'   # Ms. Mona or Dr. Salma (scientist), rotated for science
    else:
        lead = leads[0]
    # 2 · pupils: nearest age first, then rotate by lesson; boys and girls both appear over time
    pool = sorted((p for p in PUPILS if p in have and p not in a.avoid), key=lambda p: (abs(PUPILS[p][1] - age), p))
    near = [p for p in pool if abs(PUPILS[p][1] - age) <= abs(PUPILS[pool[0]][1] - age) + 2] if pool else []
    pupils = pick(near or pool, a.pupils, a.lesson, 'pupil')
    narrator_role = 'pupil' if a.story_narrator == 'pupil' else 'teacher'
    if narrator_role == 'pupil':
        narrating = pupils[0] if pupils else None
        gender = PUPILS[narrating][0].replace('boy', 'male').replace('girl', 'female') if narrating else a.teacher_gender
    else:
        narrating, gender = lead, a.teacher_gender
    # 3 · optional mascot
    sidekick = None
    if a.sidekick in MASCOTS:
        sidekick = a.sidekick
    elif a.sidekick == 'auto':
        if a.grade <= 3 and a.grade > 0: sidekick = pick(['kitto', 'hoody', 'zaki'], 1, a.lesson, 'mascot')[0]
        elif a.subject in ('math', 'computer') and seed(a.lesson, 'mx') % 3 == 0: sidekick = 'zaki'
        elif a.subject == 'science' and seed(a.lesson, 'mx') % 4 == 0: sidekick = 'hoody'
    if sidekick and (sidekick not in have or sidekick in a.avoid): sidekick = None
    # 4 · poses every chosen character really has (they differ: Karim has no 'clap', Mona has no 'board')
    cast_ids = [lead] + pupils + ([sidekick] if sidekick else [])
    pose_sets = {cid: poses_of(idx, cid)[0] for cid in cast_ids}
    common = [p for p in COMMON if all(p in v for v in pose_sets.values())]
    # 5 · backgrounds, rotated by lesson
    bgs_all = {b['id'].split('/')[-1] for b in idx['settings']['backgrounds'] if b['style'] == '3d'}
    cand = [b for b in BACKGROUNDS.get(a.subject, BACKGROUNDS['any']) if b in bgs_all]
    s = seed(a.lesson, 'bg') % max(1, len(cand)); bgs = cand[s:] + cand[:s]
    mot_ids = MOTION.get(a.subject, MOTION['any']); smap = {s['id']: s for s in idx['styles'] if s.get('mode') == 'code'}
    ms = [smap[m] for m in pick(mot_ids, 2, a.lesson, 'motion') if m in smap]
    motion_styles = [{k: m.get(k) for k in ('id', 'name', 'name_ar', 'font', 'palette', 'entry', 'signature', 'implementation')} for m in ms]
    lip = {cid: bool(poses_of(idx, cid)[1].get('mouths')) for cid in cast_ids}
    voice = VOICE[(gender, narrator_role)]
    out = {
        'lead': {'id': lead, 'name': poses_of(idx, lead)[1]['name'], 'gender': a.teacher_gender, 'role': 'teacher / on-screen presenter'},
        'pupils': [{'id': p, 'gender': PUPILS[p][0], 'age': PUPILS[p][1]} for p in pupils],
        'sidekick': ({'id': sidekick, 'why': MASCOTS[sidekick]} if sidekick else None),
        'narrator': {'character': narrating, 'role': narrator_role, 'voice_gender': gender},
        'voice_advice': voice,
        'backgrounds_in_order': bgs,
        'motion_style_suggestions': motion_styles,
        'lip_sync_mouths_available': lip,
        'poses_all_cast_have': common,
        'poses_by_character': pose_sets,
        'rules': ['voice gender = on-screen narrator gender', 'never show the opposite-gender teacher while a teacher voice speaks',
                  'grandparents (gedo, teta) are guests or story characters, never the teacher', 'use only poses every used character has, or switch characters only between shots'],
    }
    print(json.dumps(out, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main()
