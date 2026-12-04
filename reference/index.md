# index.json format

```
{
 "name", "version", "base_url", "skill", "counts",
 "characters": [ { "id", "name", "ar", "role", "age", "prompt",          // fixed description, reuse word for word
                   "reference_image", "available_styles",
                   "styles": { "<style>": [ { "name", "tags", "image", "original", "thumb", "size" } ] },
                   "mouths": { "mouth_m" | "mouth_ee" | "mouth_oo" | "mouth_eh" | "eyes_half": { "image", ... } } } ],
 "objects":     [ { "id": "<category>/<slug>", "name", "name_ar", "category", "category_name", "category_ar", "tags", "image", "original", "thumb" } ],
 "styles":      [ { "id", "mode": "generated", "prompt", "characters", "how_to_add" },          // picture styles
                  { "id": "motion-NN", "mode": "code", "name", "name_ar", "signature", "implementation", "palette", "font", "entry",
                    "visuals": "none|library|photos", "visuals_note" } ],
 "settings":    { "backgrounds": [ { "id": "<style>/<scene>", "scene", "style", "prompt", "image", "thumb" } ],
                  "camera": [ { "id", "prompt", "code" } ] },
 "motion_helpers": { "hands": [ ... ], "states": [ { "name", "sequence", "step", "image", ... } ] },
 "flags":       [ { "code", "country", "country_ar", "continent", "arab_league", "image", "wave", "thumb" } ],
 "rules":       { "naming", "lookup", "cutouts", "originals", "character_pictures", "objects", "backgrounds", "text", "new_assets" }
}
```

- `image` is a transparent PNG cut-out for code; `original` is a JPG on plain light grey for Flow / Veo; `thumb` is a 256 px preview.
- `visuals` on a motion style says what it needs: `none` = drawn fully in code, `library` = library characters/props, `photos` = verified real photographs (documentary). See [looks.md](looks.md).
- Lookup is **style → character → pose**. If a style has no picture yet, use `3d` and make the missing one with the style's `prompt`.

## Adding new pictures

Follow `rules.naming`, add the entry to `index.json`, and upload both the cut-out and the original. Keep the cut-out trimmed with a 6 px margin, with the feet on the bottom edge.
