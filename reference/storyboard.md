# storyboard.json

One file drives both outputs (motion graphics and Flow / Veo). Full example: [`examples/storyboard_prepositions.json`](../examples/storyboard_prepositions.json).

```json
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

- **Shot length 4–8 s.** Split longer lines: Veo clips are about 8 s, and short shots keep characters from drifting.
- **`poses`** are names from `index.characters[].styles.<style>[].name`. The first pose is the shot's starting look (it becomes the Flow ingredient). Later poses are switched to at cue times in motion graphics.
- **`cues[].at`** is an absolute time in the final video. Take it from the voice: word timings from ElevenLabs, or the silence gaps (`ffmpeg -af silencedetect=noise=-35dB:d=0.3`).
- **`text`** is drawn by code only, never by a model. Arabic is right-to-left.
- Write `action` and cue actions as **visible physical motion** ("she jumps back, hands on her cheeks"), not feelings or explanations.
