# voronoi_shuffle_map

**What it does:** ST map offsetting each voronoi cell's UV by a per-cell random amount — `glitch_block_map`'s shuffle with organic cells.

**Use case:** Shatter/collage a texture into randomly displaced organic chunks; `jitter` 0 reduces to the square-block glitch look.

**Inputs:** none (generator → STMap)

**Expects:** any input; outputs an ST/UV map — tag output Raw/Data

**Variables:** `scale` (48.0), `seed` (0.0), `jitter` (100 %), `corruption` (0 %), `soft` (0 %)

_**%** = drag-friendly percentage (UI 100 = 1.0 internally)._

## Node dependencies
**Pipeline:** **this node** → **STMap**

Outputs a 0..1 **ST/UV map** (`red`=U, `green`=V) — *coordinates*, not a warped image. On its own it looks like a red/green gradient and changes nothing. Wire its output into a downstream **STMap** node's map/UV input, and the plate you want warped into the STMap's source — the STMap does the re-sample (the pixel gather this node can't do). **Tag the map Raw/Data**; colour-managing a coordinate map corrupts the warp. Organic block-shuffle — **keyframe `corruption`** (0→100) to trigger; identity at 0; `jitter` 0 = square blocks.

See `documentation/node_dependencies.md` for the full wiring guide.

## Notes

An **organic block-shuffle ST map** — `red = U, green = V` feeding a downstream **STMap node**
(this node → STMap **map/UV input**, texture → STMap **source input**). Output tagged
**Raw/Data**.

### What it does
`glitch_block_map`'s trick with **voronoi cells instead of square blocks**: each cell's whole
UV region is displaced by a per-cell random offset scaled by **`corruption`** (up to ±10% of
the frame at 100, symmetric in X/Y — no scanline bias). The STMap tears the texture into
displaced organic chunks: shatter, collage, biological glitch.

### Controls
- **`corruption`** 0–100 — the trigger. **At 0 the map is identity (nothing happens on
  load — expected).** Keyframe 0 → 80 → 0 for a glitch hit.
- **`scale`** = cell size in pixels; **`seed`** re-rolls cell shapes and jump directions.
- **`jitter`** 0–100: 100 = organic cells, **0 = square blocks** (the `glitch_block_map`
  look, minus its scanline-biased Y scaling).
- **`soft`** 0–100 — blends the per-cell offsets into a smooth displacement field: 0 =
  hard tearing, higher = organic warp (approaching a cellular `heat_haze_map`).

### Limitation (accepted)
Same 2×2 centre-jittered neighbourhood as `voronoi_crystallize_map` — rare wrong-cell
pixels at `jitter` 100, invisible in the shuffle.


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
Wire Result → **STMap map/UV input** (32-bit float pipe), a texture → STMap **source**. On
load nothing changes (`corruption` 0 = identity — that's the neutral default). Set
`corruption` **20** → the texture tears into displaced organic chunks; `jitter` 0 → square
blocks; keyframe `corruption` 0→80→0 for a glitch hit.
