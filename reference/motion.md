# Motion rules (layer 4A, motion graphics)

Whole-pose pictures can feel like a 3D cartoon if every one of these is on. Both engine examples in `engine/` already implement them.

## Characters

- **Mesh rig:** draw each pose as a soft triangle mesh (about 18–22 columns). Deform it every frame:
  - weight shift with the feet planted;
  - breathing in the torso;
  - head tilt and nod around the neck point;
  - a blink, with an eye squeeze, every 3–4 s;
  - a small drift of raised hands.
- **Rig points per pose:** `eyes`, `neck`, `arms`; the feet are the bottom edge. Find them once on a grid image of the head and save them in the page's `RIG` table.
- **Pose switch:**
  - the old pose stays solid underneath while the new one fades in over 0.07 s on top, so nothing is see-through;
  - add a spring squash and settle (`exp(-7t)·sin(22t)`), a hop of 30–40 px for joy, a step back for fear.
- **Talking:**
  - close-ups use one base face, and only the mouth patch changes;
  - mouth shapes come from the voice audio: closed on pauses, ee/ah/eh by sound, oo only when held 3+ frames.
  - Never swap the whole face picture.

## Scene and camera

- **Every shot moves:**
  - a slow push-in or pull-out (5–12 %) plus a gentle handheld drift (±3 px);
  - the background at about half the camera motion; characters and props at full motion.
- **Depth:** blur the background 1–7 px; contact shadows under feet, which shrink when a character jumps; a vignette.
- **Life:** floating dust in the light, twinkling stars, a swinging thread, waves.
- **Props:**
  - pop in with a spring;
  - hover with a slow sine;
  - sparkle on reveal.
- **Transitions:** a 0.6 s diagonal colour swipe between scenes.

## Text (code only)

- **Chips:** rounded labels. The key word is highlighted.
- **Wrong words:** a red strike-through animates across them; a ✓ or ✗ icon comes from the library (`symbols/check-mark`, `symbols/cross-mark`).
- **Captions:** a dark rounded bar near the bottom, wrapped to 2 lines.
- **Arabic:** the Cairo font, right-to-left.
