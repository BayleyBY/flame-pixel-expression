# stamp_scatter_map

**What it does:** ST map that stamps the WHOLE source image once per voronoi cell, each stamp randomly rotated (`rotVar`) and sized (`sizeVar`); matte = the voronoi cell-edge lines (`edgeW` width).

**Use case:** Scatter a decal/logo/element (leaf, blob, texture tile) into a full-frame pattern with no clone look — every stamp lands at its own angle and scale.

**Inputs:** none (generator → STMap; + Matte 1 to render OutMatte)

**Expects:** any input; outputs an ST/UV map — tag output Raw/Data

**Variables:** `scale` (190.0), `seed` (0.0), `jitter` (100 %), `stampSize` (150.0), `sizeVar` (50 %), `rotVar` (360°), `edgeW` (8 %)

_**%** = drag-friendly percentage (UI 100 = 1.0 internally); **°** = degrees._

## Node dependencies
**Pipeline:** **this node** → **STMap**

Outputs a 0..1 **ST/UV map** (`red`=U, `green`=V) — *coordinates*, not a warped image. On its own it looks like a red/green gradient and changes nothing. Wire its output into a downstream **STMap** node's map/UV input, and the plate you want warped into the STMap's source — the STMap does the re-sample (the pixel gather this node can't do). **Tag the map Raw/Data**; colour-managing a coordinate map corrupts the warp. Stamp scatter — the source IS the stamp (full-frame, alpha or clean padding); each cell renders one randomly rotated/sized copy; comp through the stamp's own alpha. OutMatte = the voronoi cell-edge lines (`edgeW` width; wire Matte 1).

See `documentation/node_dependencies.md` for the full wiring guide.

## Notes

A **stamp-scatter ST map** — rubber-stamps the **entire source frame** once per voronoi
cell, each copy at its own random rotation and size, so a single element becomes a
full-frame scatter with no clone-stamp look. `red = U, green = V` feeding a downstream
**STMap node** (this node → STMap **map/UV input**, the stamp image → STMap **source
input**). Output tagged **Raw/Data**.

### The stamp image
Prepare the stamp as a **full-frame image of the element with generous clean padding**:
ideally **with alpha** (the STMap resamples RGBA, so transparent padding comps cleanly
over any background — **the stamp's own alpha is the comp matte**), or at least a uniform
border colour — pixels outside a stamp sample the source's clamped edge, so a dirty
border smears streaks into the gaps.

### Controls
- **`scale`** = cell size in px (spacing between stamps; default 190).
- **`stampSize`** = stamp size in px (default 150). **Keep it under ~0.8 × `scale`** —
  stamps cannot overlap (one STMap sample per pixel), so where a stamp crosses its cell
  boundary it gets cut by the neighbouring cell.
- **`rotVar`** 0–360° — per-stamp random rotation range (360 = fully random orientation,
  0 = all upright).
- **`sizeVar`** 0–100 — per-stamp random size range (100 ≈ ±50%; 0 = all equal).
- **`edgeW`** 0–100 (default 8) — width of the OutMatte cell-edge lines, as a fraction
  of the cell (100 = a full cell wide).
- **`jitter`** (placement randomness), **`seed`** (re-roll — keyframe to re-scatter).

### OutMatte = the voronoi cell-wall lines
OutMatte draws the **F2−F1 crack network** (`voronoi_edges`' look) computed from the
**same four candidate points the stamps use**, so the lines trace the exact boundaries
between stamps — at any `jitter`, any `seed`. Use it to grout the gaps (borders/leading
between stamps), stroke the cells, or invert it for a cell-interior mask; wire
**Matte 1** to render it, as always. Comp the stamps themselves through the stamp
image's own alpha (the matte is the lines, not a coverage matte).

Known limit (shared with the whole `_vcell_*` family's 2×2 candidate window): at
`jitter` 100 roughly 1–2% of pixels can bloom or briefly thin a line — the same spots
where the stamp pick itself can glitch; at `jitter` ≤ 70 the lines are essentially
exact. A 3×3 window would fix it but ~3× the expression, past the length ceiling.

### Why the cell pick is hard (no `soft` UV blend)
Each pixel belongs to exactly ONE stamp, so the cell is selected with a hard argmin —
blending two stamps' coordinate frames (the `soft` UV blend of the sibling setups) sweeps
colour streaks across the gaps between stamps. The picture stays rigid; cell-boundary
cuts on oversized stamps are visible, so keep `stampSize` under ~0.8 × `scale`.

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
Wire Result → **STMap map/UV input** (32-bit float pipe) and a stamp image (one element,
centred, with alpha or clean padding) → STMap **source**. On load (`scale` 190,
`stampSize` 150, `rotVar` 360°, `sizeVar` 50) the STMap output is the element scattered
across the frame, every copy at a different angle and size, no two alike. `rotVar` 0 +
`sizeVar` 0 → identical clones (the look this setup exists to avoid); keyframe `seed` to
re-scatter; comp the stamps through the stamp's own alpha. Wire Matte 1 — **OutMatte**
draws the voronoi **cell-wall lines** (`edgeW` 8) tracing the exact boundaries between
stamps; view OutMatte alone to check: a crack network like `voronoi_edges`.
