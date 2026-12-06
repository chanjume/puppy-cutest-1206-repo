# Strategy — Draw the Cutest Puppy

## Idea
A front-facing golden-cream cartoon puppy that reads as cute in the
first half-second: huge glossy eyes with big highlights, floppy
caramel ears, a pink bow, blush cheeks, pink nose and tongue out.
No text in the image — the judge compares pictures, so every pixel
works on charm, not explanation.

## Why it should win pairwise
- **First glance:** oversized eyes (the single strongest cute cue)
  plus a bow and tongue give three instant "aww" signals at once.
- **Craft:** soft pastel pink/cream palette, polka-dot background,
  hearts and paw prints frame the face without crowding it; the
  image is supersampled 2x in Pillow, so edges are smooth.
- **Originality:** a hand-built vector-style pup (not a photo, not a
  generic clip-art dog) with a bow on one ear and little paws
  peeking at the bottom — a small story in one frame, drawn
  entirely with code.

## Build
Rendered locally with Pillow (`/tmp/puppy_render.py`, not committed)
to `entry.png` (1024x1024, ~77 KB, well under the 1 MiB gate).
`main.py` is stdlib-only and copies `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png`, so the grader needs no network
and no third-party packages (the earlier news-image lesson: Pillow
in main.py fails the stdlib-only grader).
