# AI4EduTech Video Skill

A layered skill any AI agent can use to turn a lesson into a finished educational video, built from the **AI4EduTech Asset Library**:

- **Motion graphics:** 2.5D animation in code, rendered to MP4.
- **3D cartoon:** made with Google Flow / Veo from library pictures.

**Pictures and index:** https://github.com/ahmadelhendawy1/ai4edutech-asset-library
(mirror on Hugging Face: https://huggingface.co/datasets/Ahmadelhendawy/ai4edutech-asset-library; a copy of the index is in [`library/index.json`](library/index.json))

Start with [`SKILL.md`](SKILL.md).

Works with any HTML-to-video renderer: the built-in one (Python + headless Chrome), or [HyperFrames](https://github.com/heygen-com/hyperframes) by HeyGen. See [`reference/hyperframes.md`](reference/hyperframes.md).

```bash
pip install numpy pillow playwright && playwright install chromium   # plus ffmpeg
python scripts/library.py info
python scripts/library.py search apple
python scripts/flow_prompts.py examples/storyboard_prepositions.json --out flow/
```

Install as a Claude skill: copy this folder into your skills folder (for example `~/.claude/skills/ai4edutech-video-skill/`).

Made by Ahmad Elhendawy · [AI4EduTech.com](https://ai4edutech.com). Code: MIT. Library pictures: CC BY 4.0.
