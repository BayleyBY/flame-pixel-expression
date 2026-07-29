# texture_bomb_map

**What it does:** ST map for seamless-texture synthesis: each voronoi cell shows a random window from the `swatch` square around Centre, seams melted by `soft`.

**Use case:** Grow a full-frame organic texture from a small clean region of any plate — no tiling grid, no visible clones; move Centre to choose the swatch.

**Inputs:** none (generator → STMap)

**Expects:** any input; outputs an ST/UV map — tag output Raw/Data

**Variables:** `scale` (130.0), `seed` (0.0), `jitter` (100 %), `swatch` (20 %), `soft` (35 %)

_**%** = drag-friendly percentage (UI 100 = 1.0 internally)._

## Node dependencies
**Pipeline:** **this node** → **STMap**

Outputs a 0..1 **ST/UV map** (`red`=U, `green`=V) — *coordinates*, not a warped image. On its own it looks like a red/green gradient and changes nothing. Wire its output into a downstream **STMap** node's map/UV input, and the plate you want warped into the STMap's source — the STMap does the re-sample (the pixel gather this node can't do). **Tag the map Raw/Data**; colour-managing a coordinate map corrupts the warp. Texture bombing — grows a seamless texture from the `swatch` square around Centre; `soft` melts the seams.

See `documentation/node_dependencies.md` for the full wiring guide.

## Notes

A **texture-bombing ST map** for growing a seamless full-frame texture out of a small
clean swatch — `red = U, green = V` feeding a downstream **STMap node** (this node →
STMap **map/UV input**, texture → STMap **source input**). Output tagged **Raw/Data**.

### What it does
Covers the frame in jittered voronoi cells; each cell copies the source **translated so
the cell shows a random window from the swatch square** (side = `swatch` % of frame
height, anchored on the node's **Centre** — image middle by default, drag the Centre
manipulator to sit it over the cleanest patch of your plate). `soft` blends neighbouring
cells' translations in UV space, so seams become smooth organic warps instead of cuts.
Because every cell shows a *different* sub-window, there is no tiling grid and no obvious
cloning — the classic texture-bomb answer to "make more of this texture".

### Controls
- **`swatch`** 0–100 — the source square's side as % of frame height (default 20). Window
  centres roam inside it; cells sample up to ~a cell radius beyond its edge.
- **`scale`** = cell size in px (default 130). Smaller = finer scramble and more variety
  but features chop smaller; keep it well under the swatch size in px or neighbouring
  cells start showing near-identical windows.
- **`soft`** 0–100 (default 35) — seam melt. 0 = hard patch edges; ~35 = organic blends;
  higher smears more (fine detail stretches in the transition zones).
- **`jitter`** (cell shape), **`seed`** (re-roll — keyframe for an evolving texture).

### Workflow notes
- Pick the swatch from a **feature-free, evenly-lit region** (grass, gravel, skin, wall):
  bombing hides repetition, not lighting gradients — a gradient in the swatch becomes
  visible blotching.
- For a rock-solid render, park `seed` and render the STMap output once, then treat it
  as a texture.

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
Wire Result → **STMap map/UV input** (32-bit float pipe), any texture/plate → STMap
**source**. On load (`swatch` 20, `scale` 130, `soft` 35) the STMap output is the centre
region of the source repeated across the whole frame in organic, soft-blended patches —
no tiling grid, no hard seams. Drag the node's **Centre** to move the source square onto
a cleaner patch; `soft` 0 shows the raw cell cuts; keyframe `seed` to re-roll per frame.
