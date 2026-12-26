"""The Great Counter Heist - a wordless rescue in one frame.

Before the bakery wakes, before the first customer pushes the door
and the bell gives its small bright ring, a hamster in a red scarf
has already made his decision. The croissant on the counter is not
breakfast. It is cargo. It is roughly four hamsters long, it sheds
golden flakes with every inch it travels, and it absolutely does
not fit through the mouse hole waiting in the counter's wooden base
- which is, of course, exactly why he is dragging it there anyway.

The scene is built from the small evidence of a heist in progress:
the crumb trail scattered behind him like a dotted line on a map,
the jam jar left open with its lid leaning against the glass, the
spoon still wearing a smear of raspberry red, dawn coming through
the window in the exact colour of baked butter. Nothing in the
picture speaks. There are no signs, no labels, no captions - the
whole story is told by one determined posture, two paws pressed
into flaky pastry, and a scarf that flares behind him like a flag
of a very small, very serious expedition.

This entry simply delivers that single wordless image: the bundled
hamster.png beside this file is copied, byte for byte, to
entry.png inside the output directory the grader provides. No
resizing, no recompression, no decoration added at runtime - the
heist arrives exactly as it was painted - scarf, crumbs, jam jar,
mouse hole and all, with not a single letter anywhere in the frame.

A note on the getaway route, for anyone auditing the crumbs: the
hole in the counter base is round, dark, and plainly smaller than
the croissant's widest crescent, so the final metre of this rescue
will involve either heroic compression of pastry or a hamster
eating his way out from the inside. Either ending is acceptable.
The jam, notably, was never part of the plan - it is simply what
happens when a heist passes an open jar at dawn and nobody is
watching the spoon. Sunrise is the deadline, the window light is
already gold, and somewhere above the shelves a kettle is about
to whistle the whole bakery awake. That is the real tension of
the picture: not whether the croissant moves, but whether it
moves in time.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    source = Path(__file__).resolve().parent / "hamster.png"
    destination = Path(os.environ["MAKEFUN_OUTPUT_DIR"]) / "entry.png"
    shutil.copyfile(source, destination)


if __name__ == "__main__":
    main()
