# Optional manual Flow / Veo handoff

Flow is optional. The agent prepares reference frames and prompts; the teacher handles uploads, generation, review, retries and downloads manually. Do not automatically sign in, operate the account, consume credits or purchase anything. Default production is code-based motion graphics.

## Prepare

1. Select requested shots. Use original library references and fixed character descriptions; verify poses/composition. Check third-party terms before provider upload. Keep authentic evidence in the code/editor layer rather than generatively animating it as proof.
2. Compose and inspect a reference/start frame per selected shot in the chosen ratio, without model-drawn text. Save `flow/frames/NN_<shot>.png`. This is an agent composition step: the prompt helper does not render frames.
3. Run `python scripts/flow_prompts.py storyboard.json --out flow/`. Its `.md` and `.json` contain ingredient links, prompts, seconds and suggested `clips/NN_<shot>.mp4` filenames. Treat these as a person's checklist, not browser automation. Review the prompts; the helper does not implement the evidence register or documentary layouts.
4. Deliver inspected frames, reusable ingredients, reviewed prompts, ratio/durations and a return checklist. For this workflow keep character shots at most 8 seconds. Provider features/limits may change; the teacher checks current options. Do not promise a specific mode or outcome.

## Teacher's manual steps

Open Flow, choose an available ingredients/start-frame mode, upload reusable references and paste the prompt. Request no speech/dialogue. Inspect generated clips for consistent identity/outfit/colours, correct actions, no extra limbs/morphing and no fake writing. The teacher chooses retries/credit use, downloads accepted silent clips and returns them with the suggested filenames. Record actual files, not a provider link or promised upload.

## Resume

A frame/prompt pack completes a **handoff** only. For a requested final video save `awaiting_flow_clips` until clips arrive; narration can proceed in parallel. Inspect returned clips, fit visuals to complete uploaded narration, add authentic evidence and code-drawn text separately, then assemble/verify. The clip assembler alone does not compose evidence panels or captions. Confirm clip trims, short beds and duration options do not truncate speech.

Never call prompts, reference frames or silent clips a finished narrated video. Report the delivered handoff and outstanding work accurately.
