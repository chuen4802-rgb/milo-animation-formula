#!/usr/bin/env python3
"""Write the Milo scene-locked animation formula to /output/entry.txt.

The entry is a six-step production pipeline a studio could hand to
a model: a character sheet, frozen settings, a prompt template,
generation and sound-mix levels, a frame-to-frame QC rule, and the
formula applied scene by scene to Milo the Orange Cat and the Rain
Lantern, from the first rainy street to the lantern's glow.

The program is fully deterministic: no input, no network, no
randomness, no clock. Every run writes exactly the same bytes, and
the gate (1-1000 characters of UTF-8 text, not only whitespace) is
checked before writing.
"""

import os

ENTRY = """MILO FORMULA - PRODUCTION PIPELINE
1 SHEET: paint Milo once - ginger tabby, amber eyes, cream chest, red scarf, 2 heads tall - hero still = ref milo_sheet.png; copy this line verbatim into every prompt, never redescribe.
2 FREEZE: seed 7, 3D storybook, 16:9 1280x720, 24fps, teal rain vs gold lantern light; never change mid-film.
3 PROMPTS: one per scene, 6s each; template: [STYLE]. [SHEET LINE]. seed 7. ref milo_sheet.png. [ACTION] in [PLACE]. Camera [SHOT]. Sound [VOICE]+rain+hum. Change only ACTION/PLACE/SHOT.
4 GENERATE: image-to-video, CFG 6, motion 3/10; last frame N = first frame N+1.
5 SOUND: rain bed -20dB, same loop, all scenes; hum 60Hz silent S1, -26dB S2+, swell S4; one voice ID; music D major 72 BPM -16dB, duck under voice.
6 QC: compare frame 1 vs prior last frame + sheet; re-roll changed line only.
SCENES: S1 rainy street, lantern dark, Milo shelters. S2 first flicker, gold spreads. S3 glow grows, mouse friend joins under umbrella. S4 whole street lit, rain sparkles."""

# The sealed gate: /output/entry.txt must be UTF-8 text of 1 to 1000
# characters, not only white space. Only a valid entry goes to the judge.
MAX_CHARS = 1000

# ENTRY_OUTPUT_DIR exists only so a local reproduction can point the
# output at a scratch directory; the grader runs with it unset, so the
# entry always lands at /output/entry.txt there.
OUTPUT_DIR = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= MAX_CHARS, "entry must be 1-1000 characters"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == text, "entry.txt does not match ENTRY"
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
