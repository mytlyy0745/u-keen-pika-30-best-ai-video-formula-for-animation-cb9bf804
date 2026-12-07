# Drafts — u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804

Task: a compact, repeatable formula for AI animation video, 1-1000 chars in
/output/entry.txt. Judge (most important first): full formula (prompt
template, workflow, tool chain, settings, per-scene prompts); character
lock (sheet, fixed seed, ref image every scene); sound lock (one voice per
character, sound design, music plan); quality lock (resolution, one style,
motion); clear and repeatable, applied scene by scene to the Milo story.
Example story: Milo the Orange Cat and the Rain Lantern — small orange
tabby, big green eyes, blue knitted scarf; S1 walks alone in gentle rain,
lantern unlit; S2 lantern lights warm gold, rain turns to sparkles; S3
shares the light with friends under one big umbrella. Sound: soft rain,
gentle piano, Milo's warm meow. Quality: 9:16, 24fps, Pixar-style 3D, soft
warm lighting. 1000 chars is tight — every word must earn its place.

## Candidate 1 (terse, sectioned)
TEMPLATE: Pixar-style 3D, [Milo: orange tabby, green eyes, blue scarf], [action], [setting], soft warm light, 9:16, 24fps, seed 42. WORKFLOW: 1 sheet+ref image 2 one prompt/scene 3 gen seed 42 4 sound 5 check last frame. TOOLS: Midjourney, Runway Gen-4, ElevenLabs, CapCut. CHAR LOCK: same sheet+seed+ref every scene. SOUND: Milo warm meow, one voice; rain foley + gentle piano. QUALITY: 1080x1920, one style, slow moves. SCENES: 1 Milo walks in rain, lantern unlit. 2 Lantern gold, rain to sparkles. 3 Milo shares light with friends under one umbrella. CARRY: sheet, seed, ref, voice, last frame into next scene; drift = regen same seed.

## Candidate 2 (workflow-first, fuller sentences)
1) Lock Milo: character sheet + one reference image, seed 42, used in every scene. 2) Prompt template: "Pixar-style 3D, [Milo: small orange tabby, big green eyes, blue knitted scarf], [action], [setting], soft warm lighting, 9:16, 24fps, smooth motion." 3) Tools: Midjourney for stills, Runway Gen-4 for video, ElevenLabs for voice, CapCut to edit. 4) Sound: Milo's warm meow is one fixed voice; soft rain foley and gentle piano run through all scenes. 5) Quality: 1080x1920, one style, slow camera moves. Scenes: 1 Milo walks alone in gentle rain, lantern unlit. 2 Lantern lights warm gold, rain turns to sparkles. 3 Milo shares the light with friends under one big umbrella. Carry the sheet, seed, ref image, voice and last frame into each next scene; if Milo drifts, regenerate with the same seed.

## Candidate 3 (locks-first)
CHARACTER LOCK: one sheet — small orange tabby, big green eyes, blue knitted scarf — plus one ref image and seed 42 in every prompt. SOUND LOCK: one voice per character (Milo's warm meow, ElevenLabs), soft rain foley, gentle piano score. QUALITY LOCK: 1080x1920, 9:16, 24fps, Pixar-style 3D, soft warm light, slow moves. TEMPLATE: "[character], [action], [setting], Pixar-style 3D, soft warm lighting, 9:16, 24fps, seed 42." WORKFLOW: sheet, ref, one prompt per scene, generate, add sound, check last frame, next scene. TOOLS: Midjourney, Runway Gen-4, ElevenLabs, CapCut. MILO SCENES: 1 walks alone in rain, lantern unlit. 2 lantern lights gold, rain becomes sparkles. 3 shares light with friends under one umbrella. CARRY: sheet+seed+ref+voice+last frame forward; drift means regenerate, same seed.

## Pick
Candidate 1. It is the only one that plausibly fits 1000 chars while naming
every required piece, and its labelled sections make it scannable for a
judge comparing two formulas. Candidates 2 and 3 read better as prose but
risk blowing the gate; candidate 1's compression is the point — a formula
is a checklist, not an essay. Length to be verified next; if over 1000,
trim the workflow and carry lines first.

## Revision 1
Candidate 1 fits easily (638 chars), so I spent the spare budget on the
things the judge weighs: a named fixed voice, a music plan (one piano
motif, not just "piano"), motion settings (slow push-ins, no fast cuts),
and a clearer carry rule. Still a checklist, still scannable:

TEMPLATE: Pixar-style 3D, [Milo: orange tabby, green eyes, blue scarf], [action], [setting], soft warm light, 9:16, 24fps, seed 42. WORKFLOW: 1 character sheet + ref image 2 one prompt per scene from the template 3 generate, seed 42 4 add sound 5 check the last frame before the next scene. TOOLS: Midjourney (stills), Runway Gen-4 (video), ElevenLabs (voice), CapCut (edit). CHAR LOCK: same sheet, seed 42 and ref image in every scene. SOUND LOCK: Milo's warm meow is one fixed ElevenLabs voice; soft rain foley and one gentle piano motif run through all scenes. QUALITY LOCK: 1080x1920, one Pixar style, slow push-ins, no fast cuts. SCENES: 1 Milo walks alone in gentle rain, lantern unlit. 2 Lantern lights warm gold, rain turns to sparkles. 3 Milo shares the light with friends under one big umbrella. CARRY: sheet, seed, ref, voice and last frame into the next scene; if Milo drifts, regenerate that scene with the same seed.

## Revision 2 (final)
One last addition from the spare budget: "smooth motion" in the template,
so the formula states its motion setting where the judge looks first.
Nothing else changed — the checklist is complete at 944 chars:

TEMPLATE: Pixar-style 3D, [Milo: orange tabby, green eyes, blue scarf], [action], [setting], soft warm light, smooth motion, 9:16, 24fps, seed 42. WORKFLOW: 1 character sheet + ref image 2 one prompt per scene from the template 3 generate, seed 42 4 add sound 5 check the last frame before the next scene. TOOLS: Midjourney (stills), Runway Gen-4 (video), ElevenLabs (voice), CapCut (edit). CHAR LOCK: same sheet, seed 42 and ref image in every scene. SOUND LOCK: Milo's warm meow is one fixed ElevenLabs voice; soft rain foley and one gentle piano motif run through all scenes. QUALITY LOCK: 1080x1920, one Pixar style, slow push-ins, no fast cuts. SCENES: 1 Milo walks alone in gentle rain, lantern unlit. 2 Lantern lights warm gold, rain turns to sparkles. 3 Milo shares the light with friends under one big umbrella. CARRY: sheet, seed, ref, voice and last frame into the next scene; if Milo drifts, regenerate that scene with the same seed.
