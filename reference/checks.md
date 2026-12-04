# Layer 6: checks before delivering

Pull frames from the finished MP4 and look at them. Don't rely on the source frames.

```bash
for t in 1 5 10 ...; do ffmpeg -loglevel error -ss $t -i out.mp4 -frames:v 1 -vf scale=480:-1 chk_$t.png; done
```

1. **Every scene change:** check frames just before and after each cut. No black flashes, no half-drawn scenes.
2. **Every pose switch:** check two frames, 1/30 s apart. No see-through ghost bodies.
3. **Every cue:** the visual lands within about 0.2 s of its word in the voice.
4. **Close-ups:** only the mouth changes while talking; the eyes stay steady. No white fringe around cut-outs.
5. **Text:**
   - every word is spelled right;
   - Arabic is right-to-left and joined correctly;
   - nothing overlaps a face;
   - captions stay inside the safe area.
6. **Audio:**
   - duration = video duration;
   - the voice is clear above the music;
   - no clipping (peak below -1 dB).
7. **Flow clips:** the character matches the library picture, there is no model-made text, and actions finish inside the voice length.

Report what you checked, and say plainly what you didn't (for example, "not watched with sound").

## v1.2 workflow checks

- Subject, grade, lesson title and source were collected; optional branding/teacher representation were resolved only when relevant.
- All source pages were extracted or OCR-checked; critical uncertainties were resolved.
- Ratio, duration and narration language were selected by the teacher.
- The script/storyboard were prepared and narration handed over before scene building; a full silent draft was produced only if requested.
- Both requested TTS links and the manual AI Studio fallback were supplied.
- Finalization waited for a real uploaded recording and used the matching script version.
- Actual audio length, ending and scene boundaries were checked; the bed and visual timeline do not truncate speech.
- Final export has the chosen ratio and includes the teacher's uploaded audio.
- Drafts and unrendered sources are clearly distinguished from the final narrated MP4.

## v1.3 additions

- The on-screen presenter has the same gender as the narrator's voice (Mr. Karim with a male voice, Ms. Mona or Dr. Salma with a female voice). Listen to the first sentence over the first frame.
- Every pose used exists for its character (`poses_all_cast_have` from `scripts/cast.py`).
- Video length is the audio length plus about 1 s (0.4 s lead-in, 0.6 s tail), and the last word is not cut.


## v1.5 look checks

- The look was offered in the opening round (or the teacher had already named it) and is saved as `look`. The final video uses that look.
- A code-drawn look downloads no library pictures and contains no library characters; its figures, objects and diagrams are drawn in the page with the style's palette, font and entry. Text is added in code, Arabic right-to-left.
- A documentary look uses only registered, verified photos (see the sourcing checks below), with credits.

## v1.4 sourcing and interview checks

- Sourcing mode, presentation mode and narrator voice were selected or already supplied; no repeated interview or guessed teacher identity. Documentary mode has no presenter dependency. Any visible speaking presenter matches the agreed voice/language.
- Topic-specific accuracy checks were applied to actual claims/media, including date/version/context where needed. Curriculum scope remains faithful; supplementary examples and reconstructions are labelled.
- Source IDs resolve to inspected items, claim locators and actual local media. Content verification, download availability and reuse permission are distinct. Pending/disallowed media is excluded; unavailable evidence is reported.
- External evidence remains separate from library IDs and downloader policy. The scene page actually loads/composes each selected item; added storyboard fields alone do not prove implementation.
- Photos/maps/documents retain identity, aspect ratio and essential detail. Annotation anchors are correct, source panels and credits readable, and presenter/captions do not cover evidence. Both ratios were recomposed if requested.
- Credits satisfy actual item terms and match final media use. Non-redistributable files are excluded from editable bundles with retrieval instructions; no unsupported ownership/license claims.
- For Flow, reference frames are actually rendered/inspected and prompts reviewed. Generation/retries/downloads remain manual. A pack is labelled a handoff, and a requested final video waits for returned clips and narration.
- Deliver source register and credits with the script/editable project; state verification gaps and untested techniques honestly. These documentary changes do not repair legacy assembly/rendering code: inspect full audio/video endings and version output names explicitly.
