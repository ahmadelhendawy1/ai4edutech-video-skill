# storyboard.json

The storyboard plans motion graphics and optional manual Flow / Veo handoffs. The agent adapts scene code; it is not an automatic compiler for every field. Full example: [`examples/storyboard_prepositions.json`](../examples/storyboard_prepositions.json).

```jsonc
{
 "video": {"title": "...", "ratio": "9:16", "style": "3d", "language": "ar", "voice": "vo/narration.mp3"},
 "shots": [
  {
   "id": "ice_melts",                      // short slug, used in file names
   "duration": 6.2,                        // seconds, set from the real voice
   "narration": "لما الشمس تدفّي التلج… شوفوا بيحصل إيه!",
   "characters": [{"id": "mona", "poses": ["explain", "point_up"], "position": "right, full body"}],
   "setting": "lab",                       // scene id; style is taken from video.style, 3d fallback
   "camera": "push_in",                    // id from index.settings.camera
   "objects": ["nature/ice-cube"],         // object ids from the index
   "action": "Mona stands by a table where an ice cube sits under the sun.",
   "cues": [{"word": "شوفوا", "at": 19.5, "action": "the ice cube slowly melts into a puddle"}],
   "text": [{"text": "صلب", "from": 18.0, "to": 21.8}, {"text": "سائل", "from": 23.8, "to": 28.8}]
  }
 ]
}
```

## Rules

- **Shot length:** plan focused 4–8 s shots; manual Flow character shots stay at most 8 s in this workflow. A code-rendered evidence shot may hold longer when reading requires it. Do not trim narration to fit a clip limit.
- **`poses`** are names from `index.characters[].styles.<style>[].name`. The first pose is the shot's starting look (it becomes the Flow ingredient). Later poses are switched to at cue times in motion graphics.
- **`cues[].at`** is an absolute time in the final video. Take it from checked word alignment against the actual recording. Silence detection can suggest boundaries but cannot identify spoken words.
- **`text`** is drawn by code only, never by a model. Arabic is right-to-left.
- Write `action` and cue actions as **visible physical motion** ("she jumps back, hands on her cheeks"), not feelings or explanations.

## Timing (v1.2 two-pass, v1.3 one render)

Before the voice arrives, durations and cues are explicitly provisional and no full render is made (a silent draft video is optional). For presenter-led/hybrid scenes take `characters` from `scripts/cast.py` so presenter and voice match; documentary shots use `characters: []`. After the teacher returns the audio, replace them with checked real timings before final export. Save teacher/school/grade, source provenance and workflow stage in `project-state.json`; keep the existing storyboard engine schema compatible. Respect the chosen narration dialect, including MSA. Silence detection suggests gaps but cannot establish word timings. See [audio-finalization.md](audio-finalization.md).


## Optional sourcing fields (v1.4)

Keep existing library fields backward-compatible. `characters`, `objects` and `setting` remain library IDs, never external URLs or source-register IDs. At video level add `visual_source_mode`, `presentation_mode`, `source_register_path`, and `research_as_of` when relevant. Each shot may add `layout`, `source_refs`, `claim_refs` and `evidence`:

```json
{
  "id": "artifact_detail",
  "duration": 6.0,
  "narration": "Replace with approved source-backed narration.",
  "characters": [],
  "objects": [],
  "layout": "evidence_led",
  "source_refs": ["SRC-001"],
  "claim_refs": ["CLAIM-001"],
  "evidence": [{
    "source_id": "SRC-001",
    "local_path": "evidence/approved-item.jpg",
    "fit": "contain",
    "caption": null,
    "credit": null,
    "annotations": []
  }]
}
```

This is a structural example, not verified media or production-ready narration. Replace placeholder IDs/path with registered, inspected sources and approved claims; resolve required credits before rendering. Evidence entries describe composition intent. The existing helpers ignore these new fields; the agent must load local evidence, place it in scene code and draw captions/credits. They do not automatically validate source IDs, permissions or layout. `layout` values: `presenter_led`, `evidence_led`, `blended`. Keep cue/text times absolute on the final voice timeline. See [sources-and-assets.md](sources-and-assets.md).
