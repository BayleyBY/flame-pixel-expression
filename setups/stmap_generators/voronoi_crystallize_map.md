# voronoi_crystallize_map

**What it does:** ST map sending every pixel to its voronoi cell's point — a downstream STMap crystallizes any texture into a stained-glass mosaic of itself.

**Use case:** Generate a random organic pattern from any texture/plate (mosaic, stained glass, camouflage from a palette image); `jitter` 0 gives a square pixel-mosaic.

**Inputs:** none (generator → STMap)

**Expects:** any input; outputs an ST/UV map — tag output Raw/Data

**Variables:** `scale` (48.0), `seed` (0.0), `jitter` (100 %), `soft` (0 %)

_**%** = drag-friendly percentage (UI 100 = 1.0 internally)._

## Node dependencies
**Pipeline:** **this node** → **STMap**

Outputs a 0..1 **ST/UV map** (`red`=U, `green`=V) — *coordinates*, not a warped image. On its own it looks like a red/green gradient and changes nothing. Wire its output into a downstream **STMap** node's map/UV input, and the plate you want warped into the STMap's source — the STMap does the re-sample (the pixel gather this node can't do). **Tag the map Raw/Data**; colour-managing a coordinate map corrupts the warp. Crystallize — every voronoi cell samples ONE point of the source (stained-glass mosaic); `seed` re-rolls.

See `documentation/node_dependencies.md` for the full wiring guide.

## Notes

A **crystallize / stained-glass ST map** — `red = U, green = V` feeding a downstream **STMap
node** (this node → STMap **map/UV input**, texture → STMap **source input**). Output tagged
**Raw/Data**.

### What it does
Builds a jittered voronoi cell field and sends **every pixel in a cell to the same source
position — the cell's point**. The STMap then paints each cell with one flat sample of the
texture: any image becomes a random organic mosaic of its own palette (stained glass,
crystallize, camouflage-from-a-photo).

### Controls
- **`scale`** = cell size in pixels.
- **`seed`** — re-rolls the whole pattern; **keyframe it** for a re-randomising mosaic.
- **`jitter`** 0–100: 100 = fully organic cells, **0 = a perfect square grid** (a clean
  pixel-mosaic of the texture).
- **`soft`** 0–100 — melts the cell edges: the blend happens in **UV space** (the STMap
  only samples once, so neighbouring cells' targets are blended into a smooth warp, not
  cross-faded). 0 = hard cells with a thin antialiased boundary; 30–50 = melted
  stained-glass; 100 = a fully smooth gradient field.

### Limitation (accepted)
Cells come from a **2×2 centre-jittered neighbourhood** (a 3×3 would blow the expression
past the proven in-Flame length ceiling): at `jitter` 100 a small fraction of pixels near
cell boundaries can land in the wrong cell — in practice invisible (same class of accepted
error as `voronoi_manhattan`'s 3×3 gather).


### ST-map precision (live-Flame lesson, 2026-07-23)
- **Keep the map 32-bit float end-to-end.** UV coordinates need sub-pixel precision: at
  1920 wide, adjacent pixels differ by ~0.0005 in U — the entire resolution of a 16-bit
  half float near 0.5. A 16f (or integer) map costs up to a full pixel of positional error
  and the warp comes back "correct but soft". No resize/filter/colour management on the map.
- **The STMap's sampler is generic** (typically bilinear) — visibly softer than a Transform
  node's high-quality filters on plain scaling. Prefer Transform/Resize for pure affine
  moves; an ST map earns its keep for non-uniform warps, or when several UV operations are
  composed into ONE map so the footage is resampled only once.

### Quick test
Wire Result → **STMap map/UV input** (keep the pipe **32-bit float**) and any colourful
image → the STMap's **source**. On load (`scale` 48, `jitter` 100) the STMap output is a
stained-glass mosaic of the source in ~48 px organic cells. `jitter` 0 → square mosaic;
keyframe `seed` to re-roll per frame.
