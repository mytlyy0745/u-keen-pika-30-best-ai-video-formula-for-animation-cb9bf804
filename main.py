#!/usr/bin/env python3
"""Best AI Video Formula for Animation — Lock Character, Sound & Quality.

Standard library only, fully deterministic. The entry is one fixed string,
ENTRY, written to $MAKEFUN_OUTPUT_DIR/entry.txt (falling back to
$OUTPUT_DIR, then /output). Before writing, main() checks the entry
against the competition gate: 1 to 1000 characters, not blank, single line.
After writing it reads the file back and compares it byte for byte with
ENTRY, failing loudly on any mismatch. No randomness, no clock, no network,
so two runs produce byte-identical output.
"""

import os
import sys

# Final draft (see drafts.md): a compact, repeatable formula — prompt
# template, 5-step workflow, tool chain, and three locks (character: sheet
# + seed 42 + ref image every scene; sound: one fixed ElevenLabs voice for
# Milo's meow, rain foley, one piano motif; quality: 1080x1920, one Pixar
# style, slow push-ins, no fast cuts) — applied scene by scene to Milo
# the Orange Cat and the Rain Lantern, ending with the carry rule: sheet,
# seed, ref, voice and last frame into the next scene; drift means
# regenerate with the same seed.
ENTRY = (
    "TEMPLATE: Pixar-style 3D, [Milo: orange tabby, green eyes, blue "
    "scarf], [action], [setting], soft warm light, smooth motion, 9:16, "
    "24fps, seed 42. WORKFLOW: 1 character sheet + ref image 2 one prompt "
    "per scene from the template 3 generate, seed 42 4 add sound 5 check "
    "the last frame before the next scene. TOOLS: Midjourney (stills), "
    "Runway Gen-4 (video), ElevenLabs (voice), CapCut (edit). CHAR LOCK: "
    "same sheet, seed 42 and ref image in every scene. SOUND LOCK: Milo's "
    "warm meow is one fixed ElevenLabs voice; soft rain foley and one "
    "gentle piano motif run through all scenes. QUALITY LOCK: 1080x1920, "
    "one Pixar style, slow push-ins, no fast cuts. SCENES: 1 Milo walks "
    "alone in gentle rain, lantern unlit. 2 Lantern lights warm gold, rain "
    "turns to sparkles. 3 Milo shares the light with friends under one "
    "big umbrella. CARRY: sheet, seed, ref, voice and last frame into "
    "the next scene; if Milo drifts, regenerate that scene with the same "
    "seed."
)


def die(message):
    print("error: " + message, file=sys.stderr)
    sys.exit(1)


def main():
    if not 1 <= len(ENTRY) <= 1000:
        die("entry is %d chars, outside the 1-1000 gate" % len(ENTRY))
    if not ENTRY.strip():
        die("entry is only whitespace")
    if "\n" in ENTRY or "\r" in ENTRY:
        die("entry must be a single line")
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    with open(path, encoding="utf-8") as handle:
        roundtrip = handle.read()
    if roundtrip != ENTRY:
        die("read-back mismatch: output differs from entry")
    print("wrote %s (%d chars)" % (path, len(ENTRY)))
    print(ENTRY)


if __name__ == "__main__":
    main()
