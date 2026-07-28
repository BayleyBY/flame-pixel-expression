# checkerboard

**What it does:** Checker pattern with `size`-pixel squares.

**Use case:** UV/distortion checks, placeholder textures, alignment grids.

**Inputs:** none

**Expects:** any — generates data/values

**Variables:** `size` (64), `aR` (0 %), `aG` (0 %), `aB` (0 %), `bR` (100 %), `bG` (100 %), `bB` (100 %)

_**%** = drag-friendly percentage (UI 100 = 1.0 internally)._

## Notes

A **checkerboard** test pattern — `size`-pixel squares.

### Screen-space, not Centre-based
Unlike `radial_ramp`/`rings`/`rays`, this is anchored to the **image origin** (`x`/`y`), not
the Centre control — so it tiles the frame and doesn't move with Centre.

### Practical notes
- `size` = square size in pixels.
- Two colours `aR/aG/aB`→`bR/bG/bB` (default black→white); raw pattern on OutMatte. Classic
  uses: alignment/UV checks, transparency-style backgrounds, test patterns.
