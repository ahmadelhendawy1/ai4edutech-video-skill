# Layer 4B: Google Flow / Veo

`python scripts/flow_prompts.py storyboard.json --out flow/` writes:

- **`flow/flow_shots.md`**: a checklist for a person.
- **`flow/flow_shots.json`**: the same data for an agent driving Flow in the browser. Per shot it gives `ingredients`, `prompt`, `seconds` and `save_as`.

## Per shot

1. Open a new Flow generation in the person's account. Use **ingredients-to-video** when the shot has a character and a background. Use **frames-to-video** with the first ingredient as the start frame when you need an exact composition.
2. Upload the `ingredients` pictures (at most 3). They are the library **originals** on a plain background, which video models follow better than transparent cut-outs.
3. Paste the `prompt` unchanged. It is built from fixed blocks:
   **style recipe + characters (fixed descriptions) + setting + action and cues in order + camera + rules**.
4. Generate. Ask for **no speech or dialogue**: our narration goes on afterwards.
5. Check the clip (see below). Regenerate up to 2 times if it fails, then report it.
6. Download it as `save_as` (`clips/NN_<shot>.mp4`).

When all shots are in, run `assemble.py clips`: it trims each clip to the shot's voice length, joins them in order and lays the mix on top.

## Check every clip for

- the same face, hair or hijab, outfit and colours as the ingredient picture;
- no text, letters or fake writing anywhere (boards, books, signs);
- the actions happening in the order of the cues, early enough to fit inside the voice length;
- no extra people or limbs, and no melting or morphing.

## Notes

- Each generation uses Flow credits. Agents driving the person's Google account must work slowly, never at high volume, and stop for the person's approval when Flow asks to confirm a purchase or plan.
- Flow's feature names and limits change. Check the current options in the interface before relying on a specific mode or clip length.
- For a character who speaks on camera, prefer the narrator off-screen, or the 2.5D close-up with our lip-sync mouths (layer 4A), over the model's own mouth movement.
