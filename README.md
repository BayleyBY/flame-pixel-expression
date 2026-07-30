# Pixel Expression Setup Library

**162 ready-to-load `.pixel_expression_node` setups** translating the best Nuke expression
examples to Flame GLSL, plus **unconventional / experimental / utility** setups (fractals,
ST-map generators, painted control surfaces, stylization, optics/physics, diagnostics).
Load via the node's setup browser. **Connect inputs in Batch** — wiring isn't stored in these
files.

**Requires Autodesk Flame 2027.1+** — the release that introduced the Pixel Expression node.

**The library is split by publication status (2026-07-22):**
- **`setups/Uploaded to Logik-Portal/` — 112 setups, all verified to work in Flame 2027.1 and published to
  the Logik Portal.**
- **`setups/WORK IN PROGRESS/` — 45 setups held back from the Portal** (set-op mattes,
  simple grades, log-curve conversions, basic noise/patterns). They pass the offline
  checkers; most just don't show anything until wired/dialled correctly — **each of these
  `.md`s ends with a "Quick test" block** giving exact wiring, values, and what a working
  result looks like.

The per-folder tables below note where each setup lives.

Tooling (in `tools/`):
- `tools/generate_setups.py` — single source of truth; edit a dict + the `CATEGORY` map and
  re-run to regenerate every file. Handles XML-escaping, slot padding, and folders — and
  regenerates each setup **in place** at its current on-disk location, so the hand-managed
  `Uploaded to Logik-Portal`/`WORK IN PROGRESS` layout survives a regenerate.
- `tools/validate_setups.py` — sanity sweep: XML well-formedness, slot counts, balanced parens,
  reserved-name collisions, and undefined-identifier checks (catches variable typos).
  Run after any edit; current status: **162 setups, 0 errors, 0 warnings**.
- `tools/glsl_compile_check.py` — optional pre-Flame gate: compiles every setup's GLSL with
  `glslangValidator` (`brew install glslang`) to catch real compile errors the static checker
  can't. Current status: **all 162 compile, 0 errors**. A proxy for — not a replacement for — a
  real in-Flame load.

**Live-Flame status:** ✅ **done for everything uploaded.** A Pixel Expression node update
(PR245, 2026-07-07) changed the save-file format, so the whole library was regenerated to the
new format and re-verified from scratch; that pass concluded with the **2026-07-22 Logik Portal
upload — all 112 setups in `Uploaded to Logik-Portal/` are verified to work in Flame 2027.1** (111 in the
original upload, plus `despill_blue`, built and verified by the user in Flame on 2026-07-23). The 45 in
`WORK IN PROGRESS/` pass the validator and offline GLSL compile-check (as do all 162) but weren't
uploaded, and two of them (`radial_ramp`, `palette_quantize`) carry 2026-07-21 bug-fixes that
were never re-verified in Flame. Eval history: `documentation/live_flame_eval_progress.md`.
Four setups added 2026-07-29 (`voronoi_crystallize_map`, `voronoi_shuffle_map`,
`texture_bomb_map`, `stamp_scatter_map` — see the ST-map table) live in the
`setups/stmap_generators/` fallback — **all four verified in Flame 2026-07-29**, not on
the Portal yet.

Every setup also has a companion `<name>.md` next to it with **What it does / Use case /
Inputs / Expects (colour space) / Variables** — generated from the same script, so the
docs can't drift from the setups. Setups whose result isn't self-evident on load (all of
`WORK IN PROGRESS/`) additionally end with a **"Quick test"** block: exact wiring, exact
values, and what a working result looks like.

**Variable units (since 2026-07-28):** Flame's value fields click-drag in whole-number
steps, so variables no longer operate in 0..1. Anything that was a 0..1 fraction (mix
amounts, thresholds, colour channels, neutral-1.0 gains/gammas) is now a **percentage —
0–100, 100 = the old 1.0**; hue positions and widths are **degrees of the hue wheel**
(120° = green); rotations are **degrees**; a few tiny frequencies use a larger factor.
Each setup's `.md` marks these with `%`, `°`, or `÷N` next to the default. The math is
unchanged — the node divides back internally, so old and new setups render identically
at their defaults.

See `documentation/flame_pixel_expression_file_format.md` for the file format and
`documentation/flame_pixel_expression_translations.md` for the Nuke→Flame GLSL mapping.
**Setups that need another node** (ST-map→STMap, CoC→Defocus, depth/P/normal/AOV/crypto
consumers, the pack/unpack pair, colour-management adjacency) are documented with exact Batch
wiring in `documentation/node_dependencies.md`.

Repo layout — the loadable library is under `setups/`, the generator/checker under `tools/`,
and reference docs under `documentation/`:

```
setups/
  _READY_FOR_LOGIK/ # 1 — verified, staged for the next Portal upload: hsv_color/hsv_grade
  Uploaded to Logik-Portal/     # 112 — verified in Flame 2027.1, on the Logik Portal
    3d_position_tools/  animated_generators/  aov_tools/         color_grade/
    depth_tools/        diagnostics/          experimental/      hsv_color/
    just_for_fun/       matte_tools/          noise/             pattern_generator/
    shapes/             stmap_generators/     stylize/           utility/
  WORK IN PROGRESS/ # 45 — held back; each .md has a "Quick test" block
    color_grade/        depth_tools/          hsv_color/         matte_combine/
    noise/              optics_physics/       pattern_generators/ stylization/
    uv_distortion/      + 4 loose files (box_matte, id_isolate,
                          normal_renormalize, position_range_remap)
  stmap_generators/ # 4 — NEW 2026-07-29 fallback, all Flame-verified, awaiting sort:
                    #     voronoi_crystallize/shuffle, texture_bomb, stamp_scatter
tools/         generate_setups.py  validate_setups.py  glsl_compile_check.py
documentation/ file-format, Nuke→Flame translations, cheatsheet, node docs,
               pixelexpression1.pixel_expression_node (OLD pre-PR245 format example)
```

### `Uploaded to Logik-Portal/matte_tools/` (was `alpha_matte_tools/`)
| File | Nuke origin | Inputs needed | Variables (defaults) |
|------|-------------|---------------|----------------------|
| `alpha_crunch` | crunch alpha | Matte 1 | `thresh` 10 |
| `fill_alpha` | fill alpha (>0 → 1) | Matte 1 | — |
| `alpha_fringe` | isolate matte edges | Matte 1 | — |
| `luma_key` | soft luminance key (Result + OutMatte) | Front 1 | `lo` 30, `hi` 70 |
| `difference_matte` | clip vs clean-plate diff key | Front 1 + Front 2 | `gain` 5.0 |
| `garbage_gradient_matte` | rotated linear-gradient garbage matte | none (uses Centre) | `angle` 0, `offset` 0.0, `feather` 100 |

### `Uploaded to Logik-Portal/pattern_generator/` + `WORK IN PROGRESS/pattern_generators/`
Split by upload status — **in `WORK IN PROGRESS/pattern_generators/`:** `radial_ramp`, `rings`,
`rays`, `noise_random`, `wood_grain`, `marble`. The rest are uploaded, and
`Uploaded to Logik-Portal/pattern_generator/` also gained `moire` (from `optics_physics/`) and `sdf_lattice`
(from `sdf_shapes/`) — their rows stay in their original tables below.

| File | Nuke origin | Inputs needed | Variables (defaults) |
|------|-------------|---------------|----------------------|
| `radial_ramp` | radial gradient / vignette | none (uses Centre) | `radius` 600, `softness` 100, + colours |
| `rings` | concentric rings `sin(dist)` | none (uses Centre) | `freq` 5, + colours |
| `rays` | radial rays via `atan` | none (uses Centre) | `rays` 8, `rot` 0, + colours |
| `checkerboard` | checker generator | none | `size` 64, + colours |
| `bricks` | offset brick generator | none | `bw` 128, `bh` 64, + colours |
| `noise_random` | per-pixel hash noise | none | — |
| `point_grid` | dot lattice generator | none | `spacing` 64, `dotR` 6, + colours |
| `zone_plate` | `sin(r²)` Fresnel-ring test target | none (uses Centre) | `freq` 10, + colours |
| `hex_grid` | hexagonal honeycomb tiling | none | `hexSize` 60, `lineW` 6, + colours |
| `triangle_tiling` | triangular / rhombille op-art grid | none | `triSize` 60, `lineW` 8, + colours |
| `wood_grain` | noise-warped tree rings (brown/tan default) | none (uses Centre) | `freq` 2, `turb` 4.0, + colours |
| `marble` | turbulence-veined marble (stone default) | none | `freq` 5, `turb` 6.0, + colours |
| `log_polar_spiral` | self-similar log spiral (grayscale) | none (uses Centre) | `freq` 8.0, `arms` 5.0, `twist` 0° |
| `starfield` | procedural stars, per-cell hash (twinkles) | none | `cellSize` 40, `twinkle` (anim, 0→100), `threshold` 92, `brightness` 100 |
| `truchet` | Truchet arc-tiles → connected maze/circuit weave | none (procedural) | `tile` 40, `lineW` 4.0, + colours |
| `wave_interference` | Ripple-tank interference of two point sources (Centre + `srcX`) | none (uses Centre) | `srcX` 300, `phase` (anim, degrees), + colours |

**Two colours** (all except `noise_random`, the grayscale `log_polar_spiral`, and `starfield`): the pattern
blends colour **A** `aR/aG/aB`
(default black, where the pattern = 0) to colour **B** `bR/bG/bB` (default white, where it
= 1). Most defaults reproduce the original grayscale (set all three of a colour equal for a
luminance-only result); the exceptions are `wood_grain` (brown/tan) and `marble` (pale-stone/dark-vein),
which ship with thematic colour defaults. OutMatte still carries the raw 0..1 pattern mask.
(Colour channels are 0–100 per channel, so they click-drag comfortably.)

### `Uploaded to Logik-Portal/animated_generators/`
Keyframed `t` variable drives motion — **scrub frames 1–100** to see it. `t` is animated
as a 2-key channel (frame 1 → 0, frame 100 → end); edit those keys to change speed/length.

| File | Nuke origin | Inputs needed | Variables (defaults) |
|------|-------------|---------------|----------------------|
| `wave_sine` | scrolling sine bands | none | `wavelength` 200, `t` 0→200 (anim), + colours |
| `wave_triangle` | scrolling triangle wave | none | `wavelength` 200, `t` 0→200 (anim), + colours |
| `wave_square` | scrolling square stripes | none | `wavelength` 200, `t` 0→200 (anim), + colours |
| `wave_sawtooth` | scrolling sawtooth ramp | none | `wavelength` 200, `t` 0→200 (anim), + colours |
| `pulse_rings` | rings expanding from Centre | none (uses Centre) | `wavelength` 100, `t` 0→200 (anim), + colours |
| `spin_rays` | rays rotating around Centre | none (uses Centre) | `rays` 8, `t` 0→100 = one turn (anim), + colours |
| `wave_bounce` | rectified-sine bounce wave | none | `wavelength` 200, `t` 0→200 (anim), + colours |
| `wave_blip` | narrow spike once per period | none | `wavelength` 200, `t` 0→200 (anim), + colours |
| `wave_parabolic` | eased (squared) sawtooth ramp | none | `wavelength` 200, `t` 0→200 (anim), + colours |

Two colours work exactly as in `pattern_generators/`: `aR/aG/aB` → `bR/bG/bB` (default
black→white). Defaults reproduce the original grayscale.

### `color_grade/` (split across `Uploaded to Logik-Portal/` and `WORK IN PROGRESS/`)
**Uploaded:** `despill_green`, `despill_blue`, `voxelize`, `white_balance`, `lens_vignette`,
`saturation_by_luma`, `highlight_desaturate`, `hue_preserving_clip`. **In
`WORK IN PROGRESS/color_grade/`:** the basic grades (`saturation`, `exposure`, `contrast`,
`lift_gamma_gain`), all the log-curve conversion pairs (sRGB / Cineon / LogC / ACEScct), and
`cosine_palette`.

| File | Nuke origin | Inputs needed | Variables (defaults) |
|------|-------------|---------------|----------------------|
| `despill_green` | green despill | Front 1 | `spill` 100 (0=off) |
| `despill_blue` | blue despill | Front 1 | `spill` 100 (0=off) |
| `saturation` | saturation grade | Front 1 | `sat` 100 |
| `voxelize` | posterize / quantize colour | Front 1 | `scale` 10.0 |
| `exposure` | exposure in stops (×2^stops) | Front 1 | `stops` 0.0 |
| `contrast` | contrast around a pivot | Front 1 | `contrast` 100, `pivot` 18 |
| `lift_gamma_gain` | master tonal grade | Front 1 | `lift` 0, `gamma` 100, `gain` 100 |
| `white_balance` | per-channel gain (cast removal) | Front 1 | `gainR/G/B` 100 |
| `srgb_to_linear` | sRGB → linear decode (exact) | Front 1 | — |
| `linear_to_srgb` | linear → sRGB encode (exact) | Front 1 | — |
| `cosine_palette` | IQ cosine-palette scalar→colour mapper | Front 1 (any scalar) | `tScale` 100, `tOffset` 0 |
| `lens_vignette` | physical cos⁴ lens vignette | Front 1 (uses Centre) | `falloff` 800, `amount` 100 |
| `cineon_to_linear` | Kodak Cineon/DPX log → linear | Front 1 (Cineon log) | `blackPt` 95, `whitePt` 685, `gammaC` 0.6 |
| `linear_to_cineon` | linear → Kodak Cineon/DPX log | Front 1 (scene-linear) | `blackPt` 95, `whitePt` 685, `gammaC` 0.6 |
| `logc_to_linear` | ARRI LogC3 (EI 800) → linear | Front 1 (LogC) | — |
| `linear_to_logc` | linear → ARRI LogC3 (EI 800) | Front 1 (scene-linear) | — |
| `acescct_to_linear` | ACEScct → linear | Front 1 (ACEScct) | — |
| `linear_to_acescct` | linear → ACEScct | Front 1 (scene-linear) | — |
| `saturation_by_luma` | saturation varying by luma (shadows vs highlights) | Front 1 | `satLow` 100, `satHigh` 100, `loThr` 20, `hiThr` 80 |
| `highlight_desaturate` | roll over-sat highlights toward white | Front 1 | `thr` 100, `soft` 100, `amount` 100 |
| `hue_preserving_clip` | clamp to ceiling without hue twist | Front 1 | `ceiling` 100 |

### `Uploaded to Logik-Portal/3d_position_tools/`
**In `WORK IN PROGRESS/` (loose at its root):** `box_matte`, `normal_renormalize`,
`position_range_remap`. The other six are uploaded.

| File | Nuke origin | Inputs needed | Variables (defaults) |
|------|-------------|---------------|----------------------|
| `pmatte_sphere` | 3D position matte | Front 1 = P-world pass | `cenX/cenY/cenZ` 0, `prad` 500 |
| `pmatte_rings` | 3D concentric rings | Front 1 = P-world pass | `cenX/cenY/cenZ` 0, `ringScale` 10 |
| `pmatte_rays` | 3D rays (X-Z plane) | Front 1 = P-world pass | `cenX/cenZ` 0, `rays` 8 |
| `box_matte` | axis-aligned cube matte | Front 1 = P-world pass | `cenR/cenG/cenB` 0, `boxSize` 100, `soft` 50 |
| `normal_relight` | relight from a normal pass | Front 1 = normal pass | `lx` 0, `ly` 0, `lz` 100 |
| `fresnel_facing` | rim/edge matte from a normal pass | Front 1 = normal pass (camera-space) | `power` 2.0 |
| `normal_renormalize` | unit-length a normal pass + flip handedness | Front 1 = normal pass (−1..1) | `flipG` 0.0 |
| `normal_to_facing` | facing/rim ratio from a view-space normal | Front 1 = view-space normal | `rim` 0, `falloff` 100 |
| `position_range_remap` | remap a P pass into 0..1 per-axis bbox | Front 1 = P pass | `minX/maxX/minY/maxY/minZ/maxZ` ±1 |

### `Uploaded to Logik-Portal/depth_tools/`
**In `WORK IN PROGRESS/depth_tools/`:** `depth_contours`, `depth_dof_mask`. The other seven are
uploaded.

**Convention: depth always arrives on Matte 1 (`m1`).** Defaults assume depth normalised
to 0..1 (`near` 0, `far` 1); for raw world-unit depth, set `near`/`far`/thresholds to your
scene range. If *closer = larger* in your pass, swap `near`/`far`. OutMatte needs Matte 1
connected (it is — depth lives there).

| File | Use | Inputs needed | Variables (defaults) |
|------|-----|---------------|----------------------|
| `depth_normalize` | remap raw depth to viewable 0..1 | Matte 1 = depth | `near` 0, `far` 1 |
| `depth_matte` | isolate a depth band → matte | Matte 1 = depth | `zMin` 0.2, `zMax` 0.6, `soft` 0.05 |
| `depth_fog` | blend beauty toward fog colour by distance | Front 1 = beauty, Matte 1 = depth | `near` 0, `far` 1, `fogR/G/B` 70/80/90 |
| `depth_fade` | fade colour + alpha to nothing by distance | Front 1 = beauty, Matte 1 = depth | `near` 0, `far` 1 |
| `depth_mix` | composite Front 1 (near) over Front 2 (far) | Front 1 + Front 2 + Matte 1 = depth | `zThresh` 0.5, `soft` 0.05 |
| `depth_dof_mask` | focus/defocus mask to drive a blur amount | Matte 1 = depth | `focus` 0.5, `range` 0.2 |
| `depth_contours` | topographic iso-depth lines | Matte 1 = depth | `spacing` 0.1, `lineWidth` 5 |
| `depth_posterize` | quantize depth into flat bands | Matte 1 = depth | `steps` 8 |
| `depth_grade` | gain ramps with distance (near→far) | Front 1 = beauty, Matte 1 = depth | `near` 0, `far` 1, `gainNear` 100, `gainFar` 30 |

### `Uploaded to Logik-Portal/aov_tools/`
**In `WORK IN PROGRESS/` (loose at its root):** `id_isolate`. The rest are uploaded.

Pairwise render-pass math. With only 2 RGB inputs, **chain nodes** to rebuild a full
beauty: each node's Result becomes the next node's Front 1 (the running sum). Light-pass
math keeps Front 1's alpha (`matte = m1`).

| File | Use | Inputs needed | Variables (defaults) |
|------|-----|---------------|----------------------|
| `aov_add` | sum two passes with per-pass gain | Front 1 + Front 2 | `gainA` 100, `gainB` 100 |
| `aov_grade_add` | tint/expose Front 2, add to Front 1 sum | Front 1 = sum, Front 2 = pass | `exposure` 100, `tintR/G/B` 100 |
| `ao_multiply` | multiply beauty by AO pass | Front 1 = beauty, Matte 1 = AO | `amount` 100, `aoGamma` 100 |
| `albedo_divide` | beauty ÷ albedo → lighting | Front 1 = beauty, Front 2 = albedo | — |
| `albedo_multiply` | albedo × lighting → beauty (relight) | Front 1 = albedo, Front 2 = lighting | — |
| `aov_clamp_negative` | remove sub-zero pixels | Front 1 | — |
| `screen_merge` | screen a glow/bloom pass onto Front 1 | Front 1 + Front 2 | `gain` 100 |
| `id_isolate` | grade only the region picked by an ID/mask | Front 1 = beauty, Matte 1 = mask | `gain` 100, `tintR/G/B` 100 |
| `crypto_pick_2rank` | Cryptomatte ID → matte (2 ranks) | Front 1 + Matte 1 (one crypto layer) | `idByte1-4` 0 (the id hash's hex pairs, in decimal), `tol` 0.00001 |
| `crypto_pick_4rank` | Cryptomatte ID → matte (4 ranks, cleaner AA) | Front 1 + Matte 1 + Front 2 + Matte 2 | `idByte1-4` 0, `tol` 0.00001 |
| `motion_vector_visualize` | MV pass → hue=direction, value=speed | Front 1 = motion-vector pass | `gain` 100 |
| `motion_vector_normalize` | rescale MV pass (px ↔ normalized ↔ packed) | Front 1 = motion-vector pass | `scale` 100, `pack` 0.0 |

#### Cryptomatte pickers — setup & caveats
These are *helpers*, not a full Cryptomatte node. A crypto **layer** is RGBA =
`(idHash0, coverage0, idHash1, coverage1)`. Shuffle it across this node's inputs:
- `crypto_pick_2rank`: **Front 1** = `(hash0, cov0, hash1)`, **Matte 1** = `cov1`.
- `crypto_pick_4rank`: also **Front 2** = `(hash2, cov2, hash3)`, **Matte 2** = `cov3`.

Then set `id` to the object's **float32 hash** from the Cryptomatte manifest. The picker
sums coverage across ranks whose hash matches `id` within a *relative* tolerance `tol`.

Hard requirements / limits:
- **Read the crypto pass raw** — no resize, no filtering, no colour management — or the
  hashes corrupt and nothing matches.
- **Manual hash entry.** You need the manifest value; there's no in-node eyedropper. The
  numeric field's float precision is the weak point — if a matte comes up empty, raise
  `tol` slightly; if it grabs the wrong object, lower it.
- **Rank limit.** 2 or 4 ranks only; very soft/AA edges that spill into more ranks won't be
  fully captured. For multiple objects, chain pickers and add the results.
- If your Flame has a native Cryptomatte node, prefer it; use these when it's unavailable
  or for learning.

**Beauty-rebuild example:** `aov_add` (diffuse + specular) → feed Result into `aov_grade_add`
as Front 1, with reflection as Front 2 (tint/expose it) → chain again for GI, emission, etc.
Grade any single pass in isolation by adjusting that node's variables.

### `uv_distortion/` (folder dissolved)
Generators that output a 0..1 **ST/UV map** (red = U, green = V) to feed an **STMap node** —
they don't warp the image themselves. `nx`/`ny` normalise by half-width so radial distortion
stays isotropic at any aspect ratio. **`uv_transform` and `anamorphic_unsqueeze` moved to
`Uploaded to Logik-Portal/stmap_generators/`; `lens_distort` and `lens_undistort` are in
`WORK IN PROGRESS/uv_distortion/`** (the uploaded `lens_distort_map` covers the distort case and
adds `squeeze`).

| File | Use | Inputs needed | Variables (defaults) |
|------|-----|---------------|----------------------|
| `lens_distort` | add radial barrel/pincushion | none (→ STMap) | `k1` 10, `k2` 0 |
| `lens_undistort` | remove radial distortion (approx. inverse) | none (→ STMap) | `k1` 10, `k2` 0 |
| `anamorphic_unsqueeze` | horizontal unsqueeze | none (→ STMap) | `squeeze` 200 |
| `uv_transform` | zoom/pan a source | none (→ STMap) | `zoom` 100, `panX/panY` 0 |

### `noise/` (split across `Uploaded to Logik-Portal/` and `WORK IN PROGRESS/`)
**Uploaded:** the four `voronoi*` setups. **In `WORK IN PROGRESS/noise/`:** `noise_cells`,
`noise_value`, `noise_fbm`.

Procedural noise driven by x/y (the node has no user functions, so noise is inlined).
Every generator has a **`seed`** — change it for a different pattern, or **keyframe it to
drift/evolve** the noise over time (they're no longer fixed frames).

| File | Use | Inputs needed | Variables (defaults) |
|------|-----|---------------|----------------------|
| `noise_cells` | flat random per cell | none | `cellSize` 64, `seed` 0 |
| `noise_value` | smooth value noise | none | `scale` 80, `seed` 0, `gain` 100 |
| `noise_fbm` | 3-octave fractal noise (clouds) | none | `scale` 80, `seed` 0, `lacunarity` 2.0, `persistence` 50 |
| `voronoi` | cellular / nearest-point distance | none | `scale` 80, `seed` 0, `jitter` 100 |
| `voronoi_edges` | cell-wall crack network (F2−F1) | none | `scale` 80, `seed` 0, `jitter` 100, `edgeW` 8 |
| `voronoi_manhattan` | diamond/blocky cells (taxicab metric) | none | `scale` 80, `seed` 0, `jitter` 100 |
| `voronoi_chebyshev` | square cells (chessboard metric) | none | `scale` 80, `seed` 0, `jitter` 100 |

### `Uploaded to Logik-Portal/shapes/` (was `sdf_shapes/`)
All uploaded; `sdf_lattice` now lives in `Uploaded to Logik-Portal/pattern_generator/`.

Anti-aliased shape mattes around Centre (size in px, `soft` = edge width). Centre defaults
to the **image middle** (PR245); use **Show Icon** to drag it elsewhere.

| File | Use | Inputs needed | Variables (defaults) |
|------|-----|---------------|----------------------|
| `sdf_circle` | circle matte | none (uses Centre) | `radius` 200, `soft` 2 |
| `sdf_box` | rectangle matte | none (uses Centre) | `bx` 200, `by` 120, `hollow` 0, `soft` 2 |
| `sdf_rounded_box` | rounded rectangle | none (uses Centre) | `bx` 200, `by` 120, `corner` 40, `hollow` 0, `soft` 2 |
| `sdf_ring` | annulus / ring | none (uses Centre) | `radius` 200, `thickness` 20, `soft` 2 |
| `sdf_polygon` | regular n-gon | none (uses Centre) | `radius` 200, `sides` 6, `rot` 0, `hollow` 0, `soft` 2 |
| `sdf_lattice` | tiled rounded-square lattice (perforation) | none | `spacing` 80, `boxSize` 22, `corner` 8, `soft` 2 |
| `smin_metaballs` | 3 hand-placed blobs welded with smooth-min | none (uses Centre) | `c1x..c3y` offsets, `radius` 120, `k` 90 |
| `metaball_ring` | 6 blobs on a ring, smooth-min welded (rotate via `spin`) | none (uses Centre) | `ringRadius` 200, `blobRadius` 90, `k` 80, `spin` (anim, degrees) |

`hollow` (box / rounded box / polygon): 0 = solid, increase toward 100 to cut out the middle
(outer edge stays fixed). `sdf_circle` → use `sdf_ring` for the hollow version.

### `hsv_color/` (split across `Uploaded to Logik-Portal/` and `WORK IN PROGRESS/`)
**In `WORK IN PROGRESS/hsv_color/`:** `chroma_key`, `sat_matte`. **New, verified in Flame
2027.1 and staged in `setups/_READY_FOR_LOGIK/hsv_color/` for the next Portal upload:**
`hsv_grade` — grades the HSV-encoded data *between* `rgb_to_hsv` and `hsv_to_rgb` (its Quick
test says how to wire the sandwich). The rest are uploaded. Note **`color_replace` was
renamed `hsv_color_replace`** for the Portal upload.

| File | Use | Inputs needed | Variables (defaults) |
|------|-----|---------------|----------------------|
| `rgb_to_hsv` | RGB → HSV (H,S,V on R,G,B) | Front 1 | — |
| `hsv_to_rgb` | HSV → RGB | Front 1 = HSV | — |
| `hsv_grade` | hue/sat/value grade on HSV data (mid-sandwich) | Front 1 = HSV (from `rgb_to_hsv`) | `hueShift` 0, `satGain` 100, `satGamma` 100, `valGain` 100, `valGamma` 100 |
| `hue_rotate` | luma-preserving hue shift | Front 1 | `hue` 0 |
| `chroma_key` | matte by hue + min saturation | Front 1 | `keyHue` 118.8°, `tol` 18°, `soft` 18°, `satMin` 15 |
| `hsv_color_replace` | recolour one hue range | Front 1 | `srcHue` 118.8°, `dstHue` 0, `tol` 21.6°, `soft` 18° |
| `vibrance` | smart saturation (protects vivid + skin) | Front 1 | `vibrance` 0, `saturation` 100, `skinProtect` 0 |
| `hsl_targeted` | dHue/dSat/dVal inside one hue band | Front 1 | `centerHue` 118.8°, `bandWidth` 28.8°, `soft` 18°, `dHue` 0, `dSat` 0, `dVal` 0 |
| `split_tone` | tint shadows vs highlights by luma | Front 1 | `shadowHue` 208.8°, `highHue` 28.8°, `shadowAmt` 10, `highAmt` 10, `balance` 0 |
| `sat_matte` | matte from a saturation window | Front 1 | `satLow` 15, `satHigh` 100, `soft` 5, `valMin` 0 |

### `WORK IN PROGRESS/matte_combine/`
All 11 held back from the Portal. The set-ops need BOTH matte inputs wired (with only Matte 1, `matte_and` reads black and the rest pass through) — each `.md` has a Quick test showing this.

| File | Use | Inputs needed | Variables (defaults) |
|------|-----|---------------|----------------------|
| `premult` | multiply RGB by matte | Front 1 + Matte 1 | — |
| `unpremult` | divide RGB by matte (guards 0) | Front 1 + Matte 1 | — |
| `matte_and` | intersection (`m1*m2`) | Matte 1 + Matte 2 | — |
| `matte_or` | union (`max`) | Matte 1 + Matte 2 | — |
| `matte_subtract` | `m1 − m2` (clamped) | Matte 1 + Matte 2 | — |
| `matte_xor` | non-overlap only | Matte 1 + Matte 2 | — |
| `matte_invert` | `1 − m1` | Matte 1 | — |
| `matte_grade` | lift / gamma / gain on matte | Matte 1 | `lift` 0, `gamma` 100, `gain` 100 |
| `holdout_matte` | A held out by B (`m1 − m1·m2`) | Matte 1 + Matte 2 | `amount` 100 |
| `matte_screen_multiply` | soft screen/multiply combine | Matte 1 + Matte 2 | `mode` 100 (100=screen, 0=multiply) |
| `matte_falloff_ramp` | feather a matte by remapping (no blur) | Matte 1 | `lo` 0, `hi` 100, `gamma` 100 |

### `Uploaded to Logik-Portal/utility/`
| File | Nuke origin | Inputs needed | Variables (defaults) |
|------|-------------|---------------|----------------------|
| `stmap` | ST/UV map `(x+0.5)/width` | none (generator) | — |
| `nan_cleanup` | NaN/Inf pixel fix | Front 1 (opt. Front 2) | — |
| `uv_test_chart` | UV/lens calibration chart (ramp + grid + crosshair) | none (generator) | `gridN` 10, `lineW` 2 |

## Unconventional / experimental setups
The categories below push Pixel Expression past the usual Nuke-derived toolkit: per-pixel **fractals**, **map-generators** that feed a downstream node, painted **control surfaces**, **stylization**, analytic **optics/physics**, and in-comp **diagnostics**. Everything here that sits in `Uploaded to Logik-Portal/` is **verified to work in Flame 2027.1** and on the Logik Portal (2026-07-22); the folder names changed in the upload — `fractals` (+ `radar_sweep` + `digital_counter`) → `just_for_fun/`, `control_surfaces` → `experimental/`, `stylization` → `stylize/`, and `optics_physics` was dissolved (only `thin_film` remains under that name, in `WORK IN PROGRESS/`).

### `Uploaded to Logik-Portal/just_for_fun/` (was `fractals/` + strays)
Escape-time fractals — **architecture-limited to 8 iterations** (shallow; texture, not
deep-zoom) — plus `radar_sweep` (ex-`optics_physics/`) and `digital_counter`
(ex-`stylization/`).

| File | What it does | Inputs needed | Variables (defaults) |
|------|--------------|---------------|----------------------|
| `burning_ship` | Burning Ship fractal (abs-folded squaring) | none | `zoom` (400.0), `cRe` (0), `cIm` (0), `gain` (100), `gamma` (100) |
| `julia` | Escape-time Julia set | none | `zoom` (400.0), `cRe` (-80), `cIm` (15.6), `gain` (100), `gamma` (100) |
| `mandelbrot` | Escape-time Mandelbrot set | none | `zoom` (400.0), `cRe` (0), `cIm` (0), `gain` (100), `gamma` (100) |
| `radar_sweep` | Rotating radar/oscilloscope sweep around Centre with an exponential afterglow trailing behind the line, plus faint range rings | none (uses Centre) | `sweep` (animated, degrees), `decay` (3.0), `ringFreq` (2), `glowR` (10), `glowG` (100), `glowB` (30) |
| `digital_counter` | Burns one SDF 7-segment digit (value `digit` 0..9) into the frame at Centre — no text node | none (generator; composite over your plate) | `digit` (0.0), `digScale` (150), `thick` (10), `hw` (42), `hh` (42), `lit` (100) |

### `Uploaded to Logik-Portal/stmap_generators/`
Each OUTPUTS a map for a **downstream node** (STMap, or a variable-blur/Defocus for `coc_from_depth`/`thin_lens_coc`) — see each `.md` Notes. The folder also gained `uv_transform` and `anamorphic_unsqueeze` (rows in the `uv_distortion` section above).

| File | What it does | Inputs needed | Variables (defaults) |
|------|--------------|---------------|----------------------|
| `chromatic_aberration_map` | Radial per-channel ST map (red channel's UV) + blue = offset magnitude | none (generator → STMap) | `amount` (2) |
| `coc_from_depth` | Per-pixel circle-of-confusion radius (0..1) from depth on Matte 1 | Matte 1 (depth) | `focusDepth` (5.0), `focusRange` (5.0), `maxBlur` (100) |
| `thin_lens_coc` | **Physical** thin-lens CoC from depth (asymmetric near/far, far ceiling) → Defocus | Matte 1 (depth) | `focalLen` (0.05), `fStop` (2.8), `focusDist` (5.0), `blurScale` (1000.0), `maxBlur` (100) |
| `glitch_block_map` | Block-shuffle ST map | none (generator → STMap) | `blockSize` (64.0), `corruption` (0), `seed` (0.0) |
| `heat_haze_map` | fbm-driven UV-offset ST map | none (generator → STMap) | `scale` (120.0), `seed` (0.0), `lacunarity` (2.0), `persistence` (50), `amp` (3) |
| `kaleidoscope_map` | Mirror-folds angular space into `segments` wedges around Centre | none (generator → STMap) | `segments` (6.0), `rot` (0) |
| `lens_distort_map` | Radial barrel/pincushion ST map (`k1`,`k2`) with anamorphic `squeeze` around Centre. | none (generator → STMap) | `k1` (10), `k2` (0), `squeeze` (100) |
| `polar_to_cartesian` | Polar/rectangular ST map around Centre | none (generator → STMap) | `twist` (0), `zoom` (100) |
| `voronoi_crystallize_map` | Stained-glass/crystallize mosaic — every voronoi cell samples ONE source point; `soft` melts the edges | none (generator → STMap) | `scale` (48), `seed` (0), `jitter` (100), `soft` (0) |
| `voronoi_shuffle_map` | Organic voronoi-cell block-shuffle (`glitch_block_map` with organic cells; `jitter` 0 = square blocks) | none (generator → STMap) | `scale` (48), `seed` (0), `jitter` (100), `corruption` (0), `soft` (0) |
| `texture_bomb_map` | Seamless-texture synthesis: cells show random windows from the `swatch` square around Centre, seams melted by `soft` | none (generator → STMap) | `scale` (130), `seed` (0), `jitter` (100), `swatch` (20), `soft` (35) |
| `stamp_scatter_map` | Stamps the whole source once per cell, each randomly rotated/sized — decal scatter with no clone look; OutMatte = the voronoi cell-edge lines (comp stamps via their own alpha) | none (generator → STMap; + Matte 1 for OutMatte) | `scale` (190), `stampSize` (150), `rotVar` (360°), `sizeVar` (50), `edgeW` (8), `jitter` (100), `seed` (0) |

*The four voronoi-cell setups (added 2026-07-29) are in the `setups/stmap_generators/`
fallback folder — **all four verified in Flame** (2026-07-29; `stamp_scatter_map`'s
OutMatte changed to the cell-edge lines and re-verified 2026-07-30), none on the Portal
yet. Reference pairs: `demo_images/stmap_demos/`.*

### `Uploaded to Logik-Portal/experimental/` (was `control_surfaces/`)
Front 2 / Matte 2 as a painted control surface; plus the two-outputs-at-once trick.

| File | What it does | Inputs needed | Variables (defaults) |
|------|--------------|---------------|----------------------|
| `channel_pack` | Packs FOUR single-channel signals (RGB on Result + ch4 on OutMatte) | Matte 1 + Matte 2 + Front 1 + Front 2 | — |
| `channel_unpack` | Passes the packed RGB through and routes one of the four to the Matte | Front 1 (packed RGB) + Matte 1 (ferried ch4) | `pick` (0; 0–3 = r/g/b/m1) |
| `dual_output_depth` | ONE node, TWO products | Front 1 (beauty) + Matte 1 (depth) | `near` (0.0), `far` (1.0), `strength` (100), `tintR` (60), `tintG` (80), `tintB` (140) |
| `painted_grade` | Grades Front 1 using a PAINTED Front 2 control map | Front 1 (image) + Front 2 (control map); Matte 1 optional (passes through) | `expRange` (200), `hueRange` (100), `satRange` (100) |

### `Uploaded to Logik-Portal/stylize/` (was `stylization/`)
Per-pixel looks on Front 1 (no neighbour gather). `digital_counter` moved to
`just_for_fun/` (row above); **`palette_quantize` is in `WORK IN PROGRESS/stylization/`**.

| File | What it does | Inputs needed | Variables (defaults) |
|------|--------------|---------------|----------------------|
| `bayer_dither` | Ordered 4x4 Bayer dithering | Front 1 | `levels` (5.0), + colours |
| `crosshatch` | Pen crosshatch | Front 1 | `spacing` (8), `lineW` (50), + colours |
| `crt` | CRT/VHS look | Front 1 (+ Matte 1 to pass alpha) | `scanDepth` (30), `maskDepth` (30), `vignette` (40), `scanFreq` (150), `scale` (3.0), `roll` (animated, 0→100) |
| `halftone` | Newspaper halftone | Front 1 | `cell` (12), `angle` (22.9°), + colours |
| `palette_quantize` | Snaps Front 1 to `levels` tonal steps and tints the result between two palette anchor colours (default 4-tone | Front 1 | `levels` (4.0), + colours |

### `optics_physics/` (folder dissolved)
Analytic physics/optics generators; animate the keyframed var noted in each `.md`.
`moire` is now in `Uploaded to Logik-Portal/pattern_generator/`, `radar_sweep` in `Uploaded to Logik-Portal/just_for_fun/`
(row above), and `thin_film` in `WORK IN PROGRESS/optics_physics/`.

| File | What it does | Inputs needed | Variables (defaults) |
|------|--------------|---------------|----------------------|
| `moire` | Beat pattern of two near-identical line gratings (`freqA` vs `freqB`) — an intentional moiré. | none | `freqA` (8), `freqB` (8.5), + colours |
| `thin_film` | Thin-film interference iridescence | none (uses Centre) | `thickness` (100), `scale` (40), `shift` (animated, 0→100) |

### `Uploaded to Logik-Portal/diagnostics/`
In-comp inspection tools on Front 1.

| File | What it does | Inputs needed | Variables (defaults) |
|------|--------------|---------------|----------------------|
| `color_blindness` | Simulates colour-vision deficiency on Front 1 (Machado 2009 severity-1.0 matrix) | Front 1 (+ Matte 1 to pass alpha) | `type` (0), `amount` (100) |
| `exposure_zebra` | Overlays animated diagonal stripes on clipped pixels | Front 1 (+ Matte 1 to render OutMatte) | `hi` (100), `lo` (0), `freq` (15), `phase` (0) |
| `gamut_clip` | Flags illegal pixels | Front 1 (+ Matte 1 to render OutMatte) | `ceiling` (100), `tint` (100) |
| `false_color_exposure` | ARRI/RED-style exposure false-colour (luma → stop bands) | Front 1 | `exposure` (0.0) |
| `contour_lines` | Topographic iso-lines from Front 1 luminance, over the plate | Front 1 (wire depth/height to band it) | `levels` (10.0), `w` (20), `lineVal` (100) |
| `st_uv_map_inspector` | Inspector for an ST/UV map (checker + out-of-0..1 tint) | Front 1 (an ST/UV map) | `checkN` (20.0) |
| `negative_pixel_highlighter` | Flags any-channel-negative pixels green (finds, vs `aov_clamp_negative` fixes) | Front 1 | `eps` (0), `tint` (100) |
| `clip_highlighter` | Solid over-`ceiling` (red) / under-`floorVal` (blue) clip markers | Front 1 | `ceiling` (100), `floorVal` (0), `tint` (100) |
| `zone_system_posterize` | Quantise luma into N greyscale exposure zones | Front 1 | `zones` (11.0) |

## Colour management
The node does **no colour management** — it runs GLSL math on whatever float values arrive
at `r1/g1/b1/m1`, which depend on your project colour policy and upstream nodes. Each
setup's `.md` has an **Expects:** line; the buckets:

- **scene-linear** — physically-based light math: `exposure`, `white_balance`, AOV
  recombination (`aov_*`, `albedo_*`, `ao_multiply`, `screen_merge`), `depth_fog/fade/mix/grade`,
  `normal_relight`. Multiply/add/divide are only correct on linear light.
- **raw / data (no colour management)** — values that aren't colour: P-world, normal, and
  depth passes (`3d_position_tools`, `depth_tools`) and Cryptomatte (`crypto_pick_*`). A
  colour transform corrupts them.
- **ST/UV map output** — the ST/UV-map generators (`stmap_generators/`, the ex-`uv_distortion`
  setups) + `stmap`: input is irrelevant but the 0..1 output is data — tag it Raw/Data so no
  curve is applied.
- **any** — alpha math, pattern generators, cleanup ops: space-agnostic.
- **conversions** — `srgb_to_linear` / `linear_to_srgb` define their own required input.

If you work in **log or Rec.709/sRGB**, the scene-linear tools are wrong as-is: convert to
linear before them and back after (transform nodes, or the sRGB setups), and use a contrast
pivot ~50 instead of 18.

## Notes
- **Centre-based setups** (`radial_ramp`, `rings`, `rays`, `pulse_rings`, `spin_rays`)
  use `centre.x` / `centre.y`. Setups load with Centre at its default — the **image
  middle** since PR245 — and **no keyframe**; turn on **Show Icon** and drag the
  on-screen manipulator to reposition the effect.
- **`nan_cleanup`**: replaces bad pixels with `0.0`. To patch from a clean plate
  instead, connect it to Front 2 and change `0.0` → `r2`/`g2`/`b2` per channel.
- **`pmatte_sphere`**: outputs the matte on both Result and OutMatte. Adjust
  `cenX/cenY/cenZ` to the world-space point and `prad` to size.
- **Static values carry no keyframes** (Centre and static variables load as plain
  constants, Size 0); only the animated generators' `t` has keyframes. **Unused slots**
  (of the 8 variables / 4 formulas) are emitted empty (empties clear correctly on load).
- **XML-escaping (important):** comparison operators in expressions (`<`, `>`, `<=`,
  `>=`) must be written as `&lt;` / `&gt;` in the file, or it silently fails to load
  with no error. The generator handles this automatically.

- **Keyers output on Result AND OutMatte.** Confirmed: the Matte expression *can* read
  Front inputs (`r1`…). So `luma_key`, `difference_matte`, the `pmatte_*` and `box_matte`
  setups write the key to RGB **and** the Matte field — use Result or OutMatte as you like.
- **OutMatte needs Matte 1 connected.** Per Flame's docs, the OutMatte output only renders
  when a clip is on the **Matte 1** input — even when the matte expression only uses Front.
  If OutMatte is black, wire any clip into Matte 1. (Result needs only Front 1.)
- **Normal-pass setups** (`normal_relight`, `fresnel_facing`) assume a −1..1 normal pass.
  If yours is 0..1 encoded, remap first: `vec3(r1, g1, b1) * 2.0 - 1.0` (or for
  `fresnel_facing`, replace `b1` with `b1 * 2.0 - 1.0`). `fresnel_facing` also expects a
  **camera-space** normal pass (so `.z` faces the lens); world-space normals need a
  camera transform it can't do alone.

## Testing `pmatte_sphere`
A P-matte needs a position pass where RGB encode 3D coordinates. To sanity-check it
without a render: feed the **`stmap`** node into its **Front 1** (so r=0..1 across X,
g=0..1 up Y, b=0), then set `cenX` 0.5, `cenY` 0.5, `cenZ` 0, `prad` 0.5 — you should
get a soft disc centred in frame. With a real P-world pass, set `cenX/cenY/cenZ` to the
world point you want to isolate and `prad` to the sphere radius in world units.
