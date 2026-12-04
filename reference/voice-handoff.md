# Teacher-operated voice generation

Read this as soon as the script and storyboard are written. v1.3 hands the script off **before** any scene is built or rendered; the teacher generates and returns the voice recording while the scenes are built. Also read [cast-and-voice.md](cast-and-voice.md).

## Script deliverables

- `voice-script.txt`: UTF-8, exact narration from the storyboard in playback order, natural punctuation and paragraph breaks. No title, scene numbers, timestamps, markdown, camera instructions or unspoken notes. Do not read teacher/school credits aloud unless the lesson script calls for it.
- `voice-map.json`: an ordered array of objects with `shot_id`, `text`, `script_version` and `audio_file` (null until supplied). Preserve exact spoken text. The map is for production, not the TTS input box.
- **Agreed voice advice**: selected narrator gender and language/dialect, matched to any speaking presenter. `cast.py` advice is a starting point for presenter-led/hybrid mode, not an override of the teacher's choice. Documentary mode has no cast dependency. Pupil-narrated stories use a suitable young voice matching the pupil. State the advice separately from narration.
- Separate voice-direction text: requested language/dialect, friendly teacher tone, learner age, clear pronunciation and natural pace. Put instructions in a provider's style/instructions field only when supported; otherwise choose settings or a suitable voice. Do not prepend instructions to speech.

Keep one narrator by default. If dialogue is explicitly requested, supply clearly separated per-speaker scripts and a mapping rather than trusting unsupported speaker labels. If a service imposes length limits, split at sentence/scene boundaries, number files in order and preserve the same voice settings. Do not invent current service limits or promise free access.

## Exact teacher-facing handoff

"Your narration script is ready. Choose the agreed [male/female] voice in [selected language/dialect]. [If a presenter appears: it should match the selected presenter.] Copy the narration below and generate its voice using either option:

1. ElevenLabs: https://elevenlabs.io/app/speech-synthesis/text-to-speech
2. Google AI Studio: https://aistudio.google.com/generate-speech?model=gemini-3.8-flash-tts

If the Google model is retired or that link does not open, visit https://aistudio.google.com/ manually. Look for Audio or Generate Media, then Text-to-Speech / Generate Speech, and choose an available TTS model. Labels may differ.

Paste only the narration into the speech text box. Choose the language and voice, generate it, and listen for missing words or pronunciation errors. Download the audio, preferably WAV or MP3, then upload the downloaded file here. I will synchronize the scenes to your recording and export the finished video."

Replace all bracketed choices with actual agreed values; omit the presenter sentence in documentary mode. Translate guidance into the conversation language. Show the actual script in a copyable block and offer the text file; never show a placeholder instead of the script. Never say a video or draft is ready unless it exists. Tell the teacher the script is ready and that the scenes are being built while they record.

For Egyptian Arabic, conclude: "نزّل ملف الصوت وارفعه هنا، وأنا هظبط توقيت المشاهد والحركة عليه وأطلع لك الفيديو النهائي بالصوت."

The user-supplied model link is a convenience, not a permanent dependency. Never require that exact model or claim the account can access it. Sign-in, voice availability and plan limits are controlled by the provider. Do not request credentials, clone someone's voice without authorization, or automate paid generation merely to avoid waiting.

## Script length

Size the script before handing it off: Egyptian Arabic TTS read the first real script at about **2.0 words per second** (235 words = 117.8 s). Target `seconds × 2.0` words (±10%) and count them. After the first recording, use that teacher's measured pace.

## Wait and resume

Save `awaiting_audio` state with the exact script version. Ask for the actual file and end the turn; do not poll or produce a fake final video. If the teacher supplies multiple numbered clips, retain order. If they supply an unrelated, incomplete, corrupt or silent recording, explain the specific issue and request the missing/corrected file. A teacher's own recording is acceptable if it matches the script.
