# Cast, gender and voice

In presenter-led or hybrid scenes, a speaking presenter represents the narrator and must match the agreed voice. Documentary mode has no presenter: skip `cast.py`, use `cast: null`, and honor the selected narration voice. A photographed historical person is the subject, not the narrator avatar. A mismatch (a hijabi female teacher on screen with a male voice, or the reverse) looks like a mistake and breaks trust.

## Rules

1. **Agree voice and presenter separately.** Ask teacher representation only when depicting that teacher. Never infer identity from a name. Set `cast_gender` from the agreed presenter/voice and pass it to the legacy `--teacher-gender` argument. A generic male/female presenter can be chosen independently of teacher identity. Resolve conflicting requests before recording.
2. **Agreed male presenter → Mr. Karim** (`karim`, 38, short black hair, trimmed beard, rectangular glasses, light-blue shirt and red tie). Advise the agreed **male adult voice** in the selected language/dialect.
3. **Agreed female presenter → Ms. Mona** (`mona`, 30, teal hijab, long navy dress) as the default, or **Dr. Salma** (`salma`, 32, purple hijab, lab coat) for some science lessons (rotated by lesson title). Advise the agreed **female adult voice** in the selected language/dialect.
4. **Grandparents** (`gedo`, `teta`) are guests or story characters, never the teacher.
5. **Pupils are silent supporting actors** unless the lesson is a first-person story. Choose by age, nearest first, then rotate by lesson title so boys and girls both appear over time: Nour (8, girl), Malak (8, girl, hijab), Omar (9, boy), Yassin (10, boy, glasses). For grades 4 to 6 expect Yassin and Omar most often, with Malak and Nour as alternates.
6. **First-person story told by a pupil** (`--story-narrator pupil`): the narrator is that pupil. Use a child or very young-sounding voice of the same gender and tell the teacher the limits of adult TTS voices for children.
7. **Mascots** (`zaki` robot, `kitto` cat, `hoody` owl) are optional sidekicks, added automatically only for grades 1 to 3 and for some maths, computer and science lessons.
8. Never show the opposite-gender teacher while the teacher's voice speaks. Two presenters of different gender are fine only when the script is a dialogue with separate recordings per speaker.
9. A character may change inside a video only between shots, never mid-sentence.

## Poses differ per character

Not every pose exists for every character: Karim has `board` but no `clap`, Mona has `clap` and `book` but no `board`, Salma has `flask`. `scripts/cast.py` prints `poses_all_cast_have`. Use only those, or check one pose with `python scripts/library.py pose 3d karim clap`.

## Lip-sync mouths

Mouth shapes (`mouth_m`, `mouth_ee`, `mouth_oo`, `mouth_eh`, `eyes_half`) exist only for Gedo, Mona, Omar and Malak. **Karim, Salma, Nour, Yassin, Teta and the mascots have none.** The 16:9 engine example uses Mona's mouths for a close-up. For a male teacher, either keep Karim in full-body poses (the 9:16 style) or generate his five mouth shapes from the library recipe, cut them out and save them back to `mouths/3d/karim/` before using a lip-sync close-up.

## Variety

- `cast.py` rotates pupils, mascot and backgrounds from the lesson title, so the same lesson is stable on a re-run and different lessons look different. Pass `--avoid <ids>` to skip the previous video's cast.
- Backgrounds come from the subject: science → lab, science_fair, classroom; maths → classroom, library; social studies → museum, cairo_street, desert_pyramids, nile_sunset, souq; art → art_room; computer → computer_lab; sports → sports_field, playground. Use two or three over a video.
- Pick a **motion style** from the 50 code-drawn styles in the index (`library.py styles`): each has a palette, font and signature move. `cast.py` suggests two for the subject. Styles that replace the characters (stickman, pixel, shadow puppets) are used only when the teacher asks for that look.
- Run `python scripts/library.py sweep <keywords>` for every lesson. Besides objects, it shows hands (for example `light_switch`, `wire_battery`) and states (for example `bulb_1`, `bulb_2`), which are ready-made motion. Check object categories too: an electricity lesson has a `simple-circuit-board`, a `switch` and a glowing and an unlit `light-bulb`.
- If a needed object is missing (for example a wooden spoon or copper wire in a lesson on conductors), draw a simple one in code, or generate it from the library recipe and save it back to the library with the naming pattern.

## Voice advice examples (use the selected language/dialect)

These Egyptian Arabic examples apply only when Egyptian narration is selected. Documentary mode uses the agreed narrator voice without a cast recommendation.

- Male teacher: "Choose a warm adult male Egyptian voice." / "اختار صوت رجل مصري دافئ وواضح."
- Female teacher: "Choose a warm adult female Egyptian voice." / "اختاري صوت سيدة مصرية دافئ وواضح." (or the neutral wording printed by `cast.py`)
- Say it before the teacher generates the audio, not after. A wrong voice means regenerating and re-timing.
