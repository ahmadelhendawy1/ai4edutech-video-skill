# Copy a video's style

Use this when the user shares a video whose look or editing they love ("اعمل زي الفيديو ده", "copy this style", "make it look like this") and wants their lesson or story made in that style. You study the reference like an editor, write a one-page **style card**, save it as a **custom style**, then build the lesson in it with this skill's engine, cast, voices and checks.

Method adapted from "claude-copy-style" by Jason Cooperson (MIT License, https://github.com/jasonc00person/claude-copy-style). The tools here are rewritten in Python and ffmpeg; nothing else to install.

## Rules

- **Copy the style, never the content.** No frames, screenshots, footage, people, logos, characters, music, or lines from the reference go into the video. New words, new graphics, new numbers, built from this skill's library or drawn in code.
- **The lesson's rules still apply:** Egyptian Arabic or the agreed language, Arabic right-to-left text added in code, no AI-drawn text, no logo, the agreed voice.
- If the reference's look depends on something this skill can't make (real camera footage, a specific 3D animation, a licensed font), say so and offer the closest honest version.

## Step 1: bring the reference in

A file the user uploads, or a link (YouTube, Instagram, TikTok) if `yt-dlp` is installed and the site is reachable. Many Claude environments can't reach video sites; then ask the user to save the video (a phone screen recording works) and upload the file.

```bash
python scripts/style_study.py reference <file or link> --out style-study/<name> [--from 1:20] [--seconds 90]
```

Default: the first 90 seconds (the hook is usually the most edited part). If the user names a part ("from 2:10"), start there. Times printed later are seconds into the studied part: add the `--from` start when you tell the user a moment.

## Step 2: study it like an editor

You read video as stills: wide first, then close.

```bash
python scripts/style_study.py all --out style-study/<name>                        # cuts + overview sheets + colours
python scripts/style_study.py sheet --out style-study/<name> --from 3 --to 4.5 --fps 12   # close burst on one move
python scripts/style_study.py frames --out style-study/<name> --at 3.9              # full-size still: type, sizes, margins
```

1. **Read every overview sheet**, every tile (time stamp on each). Note what is on screen, when it changes, what keeps coming back. `study/cuts.json` gives the pace.
2. **Pick at most three signature moves:** what a viewer would recognise this editor by (a zoom that slams in, a number counting up on a card, captions popping word by word, a paper texture, a flash between shots).
3. **Get close on each move** with a 12 fps burst through its entrance and exit, then a full-size frame of it settled. From the burst: how long it takes to arrive (at 12 fps each tile is 1/12 s, so 10 tiles = 0.83 s), whether it eases, bounces, slides or pops, how it leaves. From the frame: type weight and shape, sizes as a share of frame height, margins, corner radius, shadow, glow, texture.
4. **Colours** from `study/colors.json`, read against the sheets: footage (skin, rooms) counts too, so name which hex is the background, the text, the accent. Small bold colours are often the accent.
5. **Fonts:** you can't identify the exact font from a still. Describe it and pick the closest font you can actually use: for Arabic, Cairo (bundled with the kinetic style), or another free Arabic font from Google Fonts (Tajawal, Almarai, Changa, El Messiri, Reem Kufi, Lalezar, Amiri) downloaded into the project. Say it is a close match.

## Step 3: write the style card

Copy [../templates/style-card.md](../templates/style-card.md) to the project and fill it in: real numbers where you measured them (hex codes, seconds, shares of the frame, cuts a minute), plain words everywhere else. One page; a section with nothing real in it says so in one line. Show the user the key lines ("Here's what I found: …") and carry on unless they object.

## Step 4: save it as a custom style

Write `style.json` next to the card, so the style can be used again for any lesson:

```json
{
  "id": "custom-<name>", "name": "<what to call it>", "name_ar": "<اسم عربي>",
  "copied_from": "<reference title or file, part studied>",
  "visuals": "none | library | photos",
  "shape": "vertical | landscape | square",
  "palette": ["#background", "#text", "#accent1", "#accent2", "#yes", "#no"],
  "font": "<closest usable font>", "entry": "<how things arrive, with seconds>", "exit": "<how they leave>",
  "pace": {"cuts_per_minute": 0, "average_shot": 0, "graphic_hold": 0},
  "signature": ["<move 1>", "<move 2>", "<move 3>"],
  "never": ["<what this style avoids>"],
  "base": "motion-06 | 3d | ... (the closest built-in style or engine page to start from)"
}
```

Give the user both files (`style-card.md`, `style.json`) to keep: next time they upload `style.json` and say "use my style", you load it instead of studying again.

## Step 5: build the lesson in that style

Continue the normal workflow (interview, script-first voice handoff, render once on the real audio, checks), with the custom style as the look:

- **Start from the closest base.** Text-led styles start from `engine/style_kinetic_9x16.html` with the custom palette in `lines.json` (and the font swapped if needed). Character-led styles start from the reel or lesson example page with library characters. Photo-led styles follow [sources-and-assets.md](sources-and-assets.md).
- **Rebuild the signature moves in code** with the measured timings and eases; match the pace (how long a graphic stays up, how often things change) and the amount of air on screen.
- **Check before rendering:** stills of your build next to a reference sheet. Same palette, same type feel, same density, same kind of motion? Would someone who knows the reference say the same editor made it, while it clearly isn't a copy of its graphics? Fix, then render.

## Step 6: hand it over

Tell the user in a few lines: where the video, `style-card.md` and `style.json` are; the style in one sentence; the moves you rebuilt; and anything you couldn't copy and why.

## When something goes wrong

- **The link won't download:** the site blocks downloaders or this environment can't reach it. Ask for the file.
- **The sheets start black:** study from a later point with `--from`.
- **`cuts` finds almost nothing but the sheets clearly change:** the changes are soft (slides, fades). Trust the sheets; `cuts --threshold 0.15` catches softer ones.
- **No time stamps on the tiles:** this ffmpeg has no font for drawtext; tile times are in the sheet's `.json` file instead.
