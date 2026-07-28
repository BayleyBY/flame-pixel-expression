# uv_transform

**What it does:** Zoom/pan ST map; `zoom` >100 zooms in, `panX/panY` shift in percent of frame.

**Use case:** Reposition/scale a source through an STMap without a Transform.

**Inputs:** none (generator → STMap)

**Expects:** any input; outputs an ST/UV map — tag output Raw/Data

**Variables:** `zoom` (100 %), `panX` (0 %), `panY` (0 %)

_**%** = drag-friendly percentage (UI 100 = 1.0 internally)._

## Node dependencies
**Pipeline:** **this node** → **STMap**

Outputs a 0..1 **ST/UV map** (`red`=U, `green`=V) — *coordinates*, not a warped image. On its own it looks like a red/green gradient and changes nothing. Wire its output into a downstream **STMap** node's map/UV input, and the plate you want warped into the STMap's source — the STMap does the re-sample (the pixel gather this node can't do). **Tag the map Raw/Data**; colour-managing a coordinate map corrupts the warp. Zoom/pan a source through the STMap (`zoom`, `panX`, `panY`).

See `documentation/node_dependencies.md` for the full wiring guide.

## Notes

A zoom / pan **ST map** — repositions a source through an STMap node instead of a Transform.
Outputs `red = U, green = V`.

### Why do it as an ST map
When your pipeline is already STMap-based (lens work, warps), folding a reposition into the
same map keeps everything to a **single resample** and a single coordinate space, rather than
stacking a separate Transform.

### Practical notes
- **`zoom` > 100 zooms in**, < 100 out (centred). `panX`/`panY` shift in **percent of frame**
  (100 = the full width/height), so 10 = a tenth of the width/height.
- **Tag the output Raw/Data** and STMap it onto the source.

### ST-map precision (live-Flame lesson, 2026-07-23)
- **Keep the map 32-bit float end-to-end.** UV coordinates need sub-pixel precision: at
  1920 wide, adjacent pixels differ by ~0.0005 in U — the entire resolution of a 16-bit
  half float near 0.5. A 16f (or integer) map costs up to a full pixel of positional error
  and the warp comes back "correct but soft". No resize/filter/colour management on the map.
- **The STMap's sampler is generic** (typically bilinear) — visibly softer than a Transform
  node's high-quality filters on plain scaling. Prefer Transform/Resize for pure affine
  moves; an ST map earns its keep for non-uniform warps, or when several UV operations are
  composed into ONE map so the footage is resampled only once.
