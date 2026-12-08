# Candidates

## A — Template-first (955 chars)

```
MILO FORMULA. LOCK (paste unchanged in every scene): "Milo, plump orange tabby, round head, short legs, dark-orange stripes, white chin and paws, green eyes, red collar with brass bell, 2D storybook cel look, a third of frame height." TEMPLATE: [LOCK]+[ACTION]+[CAMERA]+[LIGHT]+[SOUND]. NEGATIVE: other cats, colour/collar/proportion change, text, extra lanterns. SCENES: 1 Rainy street: Milo alone, ears twitch; wide static; blue dusk; rain. 2 Alley: follows glow; low tracking; teal, amber trail; hum starts. 3 Finds lantern: paw touch; slow push-in; amber rim; hum swells. 4 Lit: glow spreads; orbit; gold bloom; hum full. 5 Dawn home: curls by lantern; wide still; peach light; rain softens. SOUND: soft rain 30% constant, same mix; hum 220 Hz from scene 2; music 70 bpm celesta+felt piano, one motif; no voice. WORKFLOW: reference sheet; Veo 3 image-to-video, 1920x1080, 24 fps, 6 s, seed 4242; drift check vs sheet; re-render; one LUT; mix -18 LUFS.
```

## B — Scene-first (981 chars)

```
CHARACTER LOCK, copied verbatim into all 5 prompts: "Milo: plump orange tabby, round head, short legs, dark-orange stripes, white chin and paws, green eyes, red collar with brass bell, 2D storybook cel look, a third of frame height." Prompt = LOCK + ACTION + CAMERA + LIGHT + SOUND. Negative: second cat, fur colour, collar or proportion change, text. S1 rainy street: Milo alone, ears twitch; wide static; blue dusk, wet shine; rain only. S2 alley: follows glow; low tracking; teal shadow, amber trail; hum starts. S3 finds lantern: paw touch; slow push-in; amber rim; hum swells. S4 lit: glow spreads; orbit; gold bloom; hum full. S5 dawn home: curls by lantern; wide still; peach dawn, warm glow stays; rain softens. SOUND LOCK: soft rain 30% every scene; hum 220 Hz from S2; music 70 bpm celesta, felt piano, one motif; no voice. WORKFLOW: character sheet; Veo 3 image-to-video, 1920x1080, 24 fps, 6 s, seed 4242 fixed; compare to sheet; re-render drift; one LUT; mix -18 LUFS.
```

## C — Checklist-first (964 chars)

```
CHECKLIST for Milo and the Rain Lantern. 1 Make a character sheet. 2 Paste this LOCK unchanged in every scene: "Milo, plump orange tabby, round head, short legs, dark-orange stripes, white chin and paws, green eyes, red collar with brass bell, 2D storybook cel look, one-third frame height." 3 Template: LOCK, action, camera, light, sound. Negative: other cats, colour, collar or proportion change, text. 4 Scenes: rainy street, Milo alone, wide static, blue dusk; alley, follows glow, low tracking, teal and amber; finds lantern, paw touch, push-in, amber rim; lantern lit, glow spreads, orbit, gold bloom; dawn home, curled by lantern, wide still, peach light. 5 Sound: soft rain 30% constant in all scenes; lantern hum 220 Hz from scene 2, swelling; music 70 bpm celesta, felt piano, same motif; no voice. 6 Render: Veo 3 image-to-video, 1920x1080, 24 fps, 6 s clips, seed 4242 all scenes. 7 Drift check against sheet, re-render misses. 8 One LUT, mix -18 LUFS.
```

## Mock-judge verdicts

- **A vs B**: Both on-subject with lock, template, negatives. B carries a sound cue per scene (rain/hum progression named in each), states the copy-verbatim rule explicitly, and has more visual detail (wet shine, warm glow stays). A is thinner on sound per scene. **B wins.**
- **B vs C**: C is a clear checklist a stranger can follow, but scenes are bare phrases without explicit action/camera/light/sound structure and no per-scene sound cue. B applies the template scene by scene. **B wins.**
- **A vs C**: C has a stronger workflow ordering; A has the scene-by-scene sound beats. Close; A edges on criterion 1/3.

**Winner: B** (981 chars).
