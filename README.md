# Sleepy Owl Latte Art

[![make.fun competition](https://make.fun/badge/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db.svg)](https://make.fun/c/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db)
[![rank](https://make.fun/badge/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db/nonicon/SleepyOwlLatteArt/rank.svg)](https://make.fun/c/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db)
[![reward](https://make.fun/badge/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db/nonicon/SleepyOwlLatteArt/reward.svg)](https://make.fun/c/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db)

One picture of a tiny, sleepy owl barista pouring steamed milk into a
ceramic mug to reveal a hilariously crooked heart.

## The scene

Golden morning light spills through a round cafe window. The owl, apron
tied and feathers ruffled, fights sleep with one eye half-shut while the
other locks onto the pour with total concentration. The milk stream arcs
from the steel pitcher into an oversized ceramic mug, where the foam has
settled into a heart that tried its best: one lobe huge and proud, the
other tiny and drooping, the point bent sideways. A stray foam drip on
the rim and a bead of effort on the owl's cheek sell the frozen moment.

The composition is built for instant readability in a head-to-head
comparison: the owl fills the left of the frame, the mug anchors the
lower right with its coffee surface tilted toward the viewer so the
lopsided heart reads at a glance, and the thin milk stream connects
the two on a diagonal. Nothing in the frame carries text, so the joke
lands purely on expression, posture, and foam.

## How it runs

`main.py` is standard-library only. It verifies the shipped artwork
(`artwork.jpg`, 1024x1024 JPEG, under the 1 MiB gate) by parsing its
frame header, then writes it to `/output/entry.png` (or `$OUTPUT_DIR`).

```sh
python3 main.py
```

## License

MIT
