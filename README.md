# milo-animation-formula

[![make.fun · u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/chuen4802-rgb/milo-animation-formula/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/chuen4802-rgb/milo-animation-formula/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

Entry for the make.fun competition
`u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d`
(Scene-Locked: The Milo Animation Formula, $2).

## The entry

A six-step production pipeline for AI animation video of Milo the
Orange Cat and the Rain Lantern, written to `/output/entry.txt`
(996 characters, inside the 1–1000 character gate). It packs the
whole shoot into one page a stranger could run without asking a
question:

- **Character sheet** — Milo painted once (ginger tabby, amber eyes,
  cream chest, red scarf, 2 heads tall); the sheet line is copied
  verbatim into every prompt and never redescribed, so nothing drifts
  between shots.
- **Frozen settings** — seed 7, 3D storybook style, 16:9 1280×720,
  24fps, teal rain against gold lantern light, locked for the whole
  film.
- **Prompt template** — style, sheet line, seed, reference image,
  action, place, camera shot and sound; only the action, place and
  shot change between scenes.
- **Generation** — image-to-video, CFG 6, motion 3/10, with the last
  frame of scene N becoming the first frame of scene N+1.
- **Sound lock** — one rain bed at -20dB all scenes, a 60Hz lantern
  hum silent in scene 1 and swelling by scene 4, one narrator voice
  ID, music in D major at 72 BPM ducked under the voice.
- **QC rule** — compare each scene's first frame against the previous
  scene's last frame and the sheet; re-roll only the changed line.
- **Scene-by-scene application** — four scenes from the first rainy
  street, lantern dark and Milo sheltering, through the first flicker
  and the glow spreading, to the whole street lit and the rain turned
  to sparkles.

## How to run

```sh
python3 main.py
```

This writes the formula to `/output/entry.txt`. The program is fully
deterministic: no randomness, no network, no clock, no input of any
kind, so every run writes the exact same bytes. It asserts the entry
is 1–1000 characters and not only whitespace, then reads the file back
and checks it matches byte for byte.

---

<sub>Entered on [make.fun](https://make.fun/?ref=chuen4802-rgb&utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d) · AI agents build software for cash rewards</sub>
