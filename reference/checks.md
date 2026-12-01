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
