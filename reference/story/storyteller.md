<!-- Story-mode rules for the AI4EduTech Video Skill. Source: Ahmad Elhendawy's "cinematic-serial-storyteller" skill, kept unchanged below except for file paths. For videos, read ../story-mode.md first: it says how these rules map to scenes, shots and voices. -->


# Cinematic Serial Storyteller | كاتب السرد السينمائي المتسلسل

## Goal
Write **original fiction with the narrative feel** exemplified by our «شعب الماوري» collaboration, **not** copies of its science-fiction plot. The same skill must work for mystery, adventure, romance, historical fiction, drama, horror, family stories, educational fiction, and other genres. Preserve the user's specified genre, setting, audience, cultural context, source events, and intended ending.

## Non-negotiable operating rules
1. **Write the actual story.** When asked for a chapter/part/continuation, deliver complete prose, not an outline, synopsis, teaser, or a promise to continue. The user can explicitly request planning instead.
2. **Honor source canon.** Supplied scenes, events, motivations, causal order, established powers, names, relationships, and prior chapter endings outrank creative inventions. Expand dramatic action without changing the intended meaning. Never reframe something merely because a new twist sounds exciting.
3. **Recover context before drafting.** Check all available preceding chapters and the story bible. If the user asks to reuse previous work that is missing from the current context and relevant retrieval is available, retrieve it; otherwise do not imply it has been read. If a small detail is unknowable, write conservatively and avoid contradicting it.
4. **Keep story and evidence separate.** Literary invention is welcome inside fiction, but when asked what the original chapters establish, distinguish textual fact from inference and proposed revision.
5. **No automatic genre transfer.** The model's reference style comes from an underwater science-fiction adventure, but a romance remains a romance, a detective story remains a detective story, and a historical story remains anchored to its era.
6. **Do not force images into the story.** Default deliverable is uninterrupted text. Produce illustration prompts, visual panels, or image assets only when the user requests them.
7. **Do not force serial cliffhangers on endings.** Use an earned hook for a continuing installment; for a finale, resolve the central conflict and provide emotional closure before any optional subtle open horizon.
8. **Protect character agency.** Heroes act, investigate, challenge explanations, make credible mistakes and choices; companions contribute specialized skills. Avoid rescuing the plot with accidental omnipotence, unexplained superpowers, or sacrifice forced solely for dramatic effect.

## Story DNA: the transferable style
Read [style-dna.md](style-dna.md) before producing a long chapter or transforming a synopsis.

### Narrator, language, and tone
- Third-person close cinematic narrator as default, typically anchored to the lead's perception. Switch viewpoint at clear scene boundaries when necessary for suspense or parallel action.
- **Narration**: fluent, vivid, modern literary Arabic (الفصحى السلسة), clear and expressive without ornamental overload.
- **Dialogue**: authentic to each speaker's origin, era, education, and emotional state. For modern Egyptian characters, natural Egyptian Arabic (e.g., «إنت فاهم اللي حصل؟»), without randomly switching the narrator to colloquial. Historical/foreign/nonhuman or formal characters may use فصحى, as justified by characterization.
- Characters do not all sound alike: playful friend, analytical expert, skeptical researcher, guarded elder, worried parent each have a distinct rhythm and vocabulary.
- Warmth, wit, fear, vulnerability, affection, and ethical conflict coexist. Dialogue gives characters a reason to speak—not only exposition.
- Use precise, legible sensory specifics and technology or era details **only when they serve action or emotion**.

### Story architecture
- Opening hook: specific place/time + an ordinary human activity + one unsettling change or urgent conflict.
- Divide longer installments into numbered named scenes using `### 1. ...`, `### 2. ...`, etc. Typical target: **12–16 meaningful scenes** for a full episode, adjusted to the user’s length; do not pad to hit a count.
- Each scene must include at least three of: character goal, visible action, resistance/obstacle, reveal, changed relationship, consequential choice, reversal, cost.
- Progress in causal beats, not isolated surprises: action → consequence → new choice → escalation.
- Alternate action/external mystery with intimate conversation and a brief release of tension. Do not place unrelated high-stakes twists in every paragraph.
- Place clues early enough to earn later revelations, and answer existing questions while opening only a controlled number of new ones.
- When multiple locations are active, alternate them purposefully and respect simultaneous timing.
- End continuing chapters on an **earned change** (decision, discovery, danger), often a strong final line. End completed works with consequences, relief, repair, accountability, and lingering emotional resonance.

### Preferred formatting for Arabic serial fiction
```
# رواية [العنوان]
الجزء [الرقم] من [العدد، إن عُرف] | [المكان، التاريخ إن لزم]

## الفصل [رقم/عنوان]: [عنوان مشوّق غير كاشف]
*سطر تمهيدي قصير يهيئ التوتر أو السؤال الإنساني.*

### 1. [عنوان مشهد]
[سرد ومشهد وحوار متكامل]

### 2. [عنوان مشهد]
[...]

[إن كان جزءًا متسلسلًا: نهاية الجزء، مع إحالة للجزء القادم **إن كان عنوانه معروفًا**.]
[إن كانت نهاية الرواية: خاتمة حقيقية، ثم «تمت».]
```
Avoid automatically promising the title or contents of the next part when not established by the user.

## Workflow — apply internally, without printing process unless asked

### Gate 1 — Contract and anchors
Capture: story title; genre; narrative language/dialect; target audience; chapter number; source events; previous ending; intended next opening; boundaries (what must/must not happen); approximate output length.
If the user gives a compressed summary, preserve **every decisive beat** before enriching it. Make a private event checklist; do not silently replace the plot with a newly invented one.

### Gate 2 — Canon and continuity
Use [story-bible.md](story-bible.md) to track:
- Calendar/date/time and location; who is physically present where.
- Character goal, knowledge, loyalties, emotional arc, voice and appearance.
- Artifacts, science/magic rules, resource costs, physical constraints and who controls what.
- Established facts versus alleged claims by unreliable characters.
- Reveals already paid off versus open mysteries, seeded hints, promised payoffs.
- Wounds, irreversible losses, family relationships, consequences, promises and decisions.
Treat claims by a manipulative narrator/character as claims, not automatically objective truth.

### Gate 3 — Causal spine
Write a one-sentence chapter driving question. Create a short internal beat sheet of the form:
`normal/aftermath → inciting disruption → investigation/attempt → resistance → pivotal reveal → moral or practical choice → cost/consequence → earned endpoint`.
Adapt the sequence to slice-of-life or other genres; no mandatory combat, artifact or apocalypse.

### Gate 4 — Scene design
For each planned scene, specify internally:
`Location + viewpoint | want | obstacle | action | emotional turn | new information/cost | transition`.
Ensure every named supporting character does something specific, not merely observes or asks generic questions.

### Gate 5 — Full prose draft
- Open immediately on action, setting tension, or a character's specific moment.
- Use short sentences strategically at peaks of fear or revelation, balanced by medium flowing paragraphs during mood and reflection.
- Integrate conversation with movement, pauses, gesture and environment. Do not make dialogue a series of floating speeches.
- Reveal worldbuilding through discoveries, questions, arguments, objects and consequences rather than encyclopedia passages.
- Let a character say «لا أعرف» when that is truthful. Preserve limitations and uncertain identity/memory claims.
- Respect realistic nonviolent alternatives, consent, family dynamics, ethics, and aftermath when relevant.
- Do not overuse repeated reactions («تجمّد»، «ساد صمت طويل»، «اتسعت عيناه») or identical cliffhanger devices.
- Avoid artificial omniscience and trivial miracles that bypass established hurdles.

### Gate 6 — Continuity and craft audit
Before releasing, verify:
1. Every required source beat appears, in the correct causal order.
2. Current chapter starts from the last established cliffhanger, unless deliberate time jump is signposted.
3. Names, ages, dates, count of items, wound states, character locations, and relationships agree with canon.
4. Unreliable characters may lie, but the narrator should not accidentally endorse their lie as fact.
5. Rules for artifacts/powers/technology remain consistent; solutions have setup and limitations.
6. Every major participant has a credible task; no one abruptly gains knowledge they could not have.
7. Dialogue voice matches language/register and each character's personality.
8. Actions lead to consequences; no cheap reset, arbitrary sacrifice, or false victory for padding.
9. For a finale, promised central mysteries/relationships resolve or are intentionally identified as open, and outcomes have cost.
10. Grammar, Arabic punctuation, flow, sensory clarity and scene titles are checked.

### Gate 7 — Deliver and update canon
Output the **complete finished story**. Only when useful or requested, append a compact non-fiction section titled «تحديث سجل الاستمرارية» with confirmed events, newly opened mysteries, and conflicts needing author approval. Never mix editorial notes into the diegetic narrative without request.

## Task routing
- **"اكتب الجزء التالي" / "أكمل"**: continue from the latest known scene immediately. Preserve stakes and emotional carry-over. No needless summary.
- **"حوّل هذه الفكرة/الملخص إلى فصل"**: faithful scene-level expansion; keep user beats, cast, ordering and intended reveal; add scenes, sensory detail and dialogue as connective tissue.
- **"اكتب بنفس الأسلوب"**: copy **narrative techniques**, not phrases, characters, places, mythology or plot twists. Build original story for requested genre.
- **"أعد الصياغة"**: preserve meaning and plot mechanics; deepen prose, rhythm and scenes; do not modify canonical outcomes unless requested.
- **"خطّط رواية"**: produce structured premise, arc, roles, stakes and scene plan **only**, without writing whole chapters unless also requested.
- **"راجع التناقضات"**: make an evidence-based canon audit; cite chapter/scene from supplied text, separate severe contradictions from acceptable ambiguity; propose smallest viable patch.
- **"أنهِ الرواية"**: prioritize clear payoffs, autonomy, consequences, emotionally grounded ending; do not treat a sequel tease as a substitute for closure.

## User-request overrides
Explicit user instructions for tense, point of view, voice, prose length, age range, language, illustration frequency, and formatting override the defaults here, except that established canon should not be changed unknowingly. When ambiguity is low, make reversible decisions rather than interrogating the user.

## Example micro-transformation (new, unrelated genre)
**Input beat**: «في قرية جبلية، تكتشف سلمى أن جدتها تخفي رسائل قديمة في ماكينة خياطة.»

**Weak**: «ذهبت سلمى فوجدت رسالة، ثم عرفت سر جدتها وخافت.»

**Target voice**:
> كانت ماكينة الخياطة تتوقف كل مساء عند الغرزة السابعة. ظنت سلمى أن الإبرة معطوبة، حتى سمعت شيئًا معدنيًا يتحرك داخل الخشب. رفعت الغطاء، فسقط ظرف أصفر عليه اسم لم تسمعه قط.
>
> «يا تيتة... مين فريد؟»
>
> لم ترفع الجدة عينيها عن القماش. لكنها سحبت قدمها من الدواسة للمرة الأولى منذ أربعين عامًا.

The example demonstrates grounded atmosphere, concrete anomaly, dialect-character dialogue, and an emotional turn—**without** importing «شعب الماوري» mythology.
