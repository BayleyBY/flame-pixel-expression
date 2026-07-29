# demo_images — test assets for the Pixel Expression library

Untracked working assets (2026-07-23). The EXR is 87 MB — do **not** commit it.

| File | What it is |
|------|------------|
| `aov_demo_render.exr` | Synthetic CG render, 1920×1080, 18 layers / 38 channels (all float32, ZIP). Exercises every data-consuming setup in the library. |
| `aov_demo_manifest.txt` | Cryptomatte float32 ids + full scene ground truth (camera, sphere centres/radii — the values to type into `pmatte_sphere` etc.). |
| `render_aov_exr.py` | The generator — analytic numpy ray-tracer, reproducible/tweakable. Needs `pip install OpenEXR`. |
| `aov_contact_sheet.png` | All layers visualised for eyeballing. |
| `screen_merge_demo.png` | `screen_merge` vs plain add on the emission glow (zoom inset on the halo edge). |
| `neon_base.png` / `hue_preserving_clip_demo.png` | Nano Banana neon night scene + naive-clip vs `hue_preserving_clip` comparison. |

## EXR layers → which setups they feed

| Layer | Feeds |
|---|---|
| `RGBA` beauty | reference for rebuilds; alpha is 16×-supersampled |
| `albedo`, `AO` | `albedo_divide`/`albedo_multiply`, `ao_multiply` |
| `diffuse` (AO baked in) | legacy/compat two-node rebuild below |
| `diffuse_direct` | sun × traced shadows — AO plays no part, by construction |
| `diffuse_indirect` | **unoccluded** ambient ("diffuse without AO") — multiply AO in comp |
| `specular`, `emission` | `aov_add`, `aov_grade_add`, `screen_merge` (emission peaks at 5.6 — over-range on purpose) |
| `N.X/Y/Z` (−1..1, unit) | `normal_relight`, `fresnel_facing`, `normal_to_facing`, `normal_renormalize` |
| `P.X/Y/Z` world position | `pmatte_*`, `box_matte`, `position_range_remap` |
| `depth.Z` (sky = 1e6) | all depth tools + `coc_from_depth`/`thin_lens_coc`/`depth_dof_mask` |
| `velocity.X/Y` (screen px, ~213 px max) | `motion_vector_visualize`/`normalize` |
| `CryptoObject00` (2 ranks) | `crypto_pick_2rank` — real MurmurHash3 ids + subsample coverage + manifest metadata |

**Read the EXR Raw / no colour management, no filtering** — critical for crypto, P, N.
Data passes (P/N/Z/velocity) are unfiltered centre-samples, as real renderers deliver them.

## Beauty rebuild #1 — baked diffuse (exact everywhere)

```
diffuse ──► Front 1 ┐
                    ├ aov_add ──► Front 1 ┐
specular ─► Front 2 ┘                     ├ aov_add ──► rebuilt beauty
                          emission ─► F2  ┘
```
All defaults. Max error 4.3e-7 wherever alpha = 1 (addition commutes with pixel
filtering). The sky gradient lives only in beauty — comp the rebuild over a background
via alpha; verify with `difference_matte` (rebuild F1, beauty F2, gain 5) → black.

## Beauty rebuild #2 — three-way split (the *correct* AO placement)

```
diffuse_indirect ─► Front 1 ┐
                            ├ ao_multiply ──► F1 ┐
AO ──────────────► Matte 1 ┘  (defaults:         ├ aov_add ─► +specular ─► aov_add ─► +emission ─► aov_add ─► beauty
                               amount 1,          │
                               aoGamma 1          │
                               = straight ×)      │
                        diffuse_direct ──────► F2 ┘
```
Only the indirect branch passes through AO; `diffuse_direct` joins untouched.

**Accuracy (the lesson):** exact to 2e-5 on 99.88 % of the frame; up to 2e-2 on the
0.12 % of pixels that straddle object edges — verified to be 100 % of the error. Two
*filtered* passes multiplied (`indirect × AO`) can't equal the filtered *product* where
both vary inside a pixel. This is why path tracers ship `diffuse_indirect`
already-occluded and treat AO as a utility pass. `difference_matte` at gain 5 reads
black; at gain ~50 thin object outlines appear — the artifact to know about when
grading AO in comp on production renders.

## Naming note ("diffuse without AO")

Most pipelines just call the unoccluded pass `diffuse` — AO isn't supposed to be baked
into a lighting AOV. Explicit names in the wild: *unoccluded diffuse*, `diffuse_raw`,
`diffuse_noAO`. V-Ray's "Raw Diffuse" means the **albedo** is divided out — a different
"raw". Path tracers mostly don't have the concept: occlusion emerges inside
`diffuse_indirect`.

## stmap_demos/ — the ST-map generator category

`stmap_demos.py` builds, for **every** `stmap_generators` setup (plus `stmap` and
`uv_test_chart` from `utility/`), the UV map with the setup's exact GLSL math
(bottom-up y, centre = image middle) and then applies it the way Flame's **STMap node**
would (bilinear resample at `(U·W, V·H)`). Each tool gets `<name>_map.png` +
`<name>_result.png`, summarised in `stmap_contact_sheet_1/2.png`. (2026-07-29: includes
the new `voronoi_crystallize_map` / `voronoi_shuffle_map` pairs — bit-identical hash math,
crystallize at defaults, shuffle at `corruption` 60.)

- **Sources:** `arch_base.png` (Nano Banana; rectilinear facade — straight lines make
  warps legible) and `uv_test_chart.png` (built from that setup's own GLSL; used for
  `lens_distort_map` so the grid curvature is obvious).
- **Wiring being simulated:** generator → STMap **map/UV input**; plate → STMap
  **front/source**. Maps are data — tag Raw/Data, no filtering.
- **`chromatic_aberration_map`** uses its documented 3-instance workflow: `+amount`,
  `0`, `−amount` maps, one STMap per colour channel, recombine (R sampled wide, B tight).
- **`anamorphic_unsqueeze`**: `anamorphic_squeezed_source.png` is the 2:1-squeezed
  input; the map restores it full-width (a 2× horizontal zoom about centre at fixed
  resolution).
- **CoC tools** use the AOV EXR's real `depth.Z` on Matte 1 (focus 6.5 = sphere
  distance) and a 6-level variable-blur preview standing in for Flame's Defocus/blur.
  The pair's difference is the lesson: `coc_from_depth` is an artistic ramp (dramatic),
  `thin_lens_coc` at f/2.8 · 50 mm · `blurScale` 1000 is physically calibrated (subtle —
  raise `blurScale` for drama).
- **Caveat:** `heat_haze_map`/`glitch_block_map` use an equivalent (not bit-identical)
  value-noise/hash — GLSL hash constants differ; lattice, octaves and ranges match, so
  Flame's result will differ in pattern detail but not in character.

## Other demos from this EXR

- **`screen_merge`** (`screen_merge_demo.png`): base = `diffuse` + `specular`, glow =
  `emission` + blur (Flame: Glow/Blur node — the Pixel Expression node can't sample
  neighbours). Plain add clips 12.1 % of the frame; screen (`1−(1−base)(1−glow)`) clips
  nothing and keeps checker/shadow detail near the halo. Screen is display-referred
  0..1 math — a look operator, never for exact rebuilds.
- **Deeper diffuse split:** `albedo_divide` (diffuse F1, albedo F2) → grade the pure
  lighting (removes the floor checker) → `albedo_multiply` (albedo F1, lighting F2).
  Divide→multiply with no grade is another exact no-op.
- **Delivery clamp:** the rebuilt beauty carries the over-range emission core (5.6) —
  `hue_preserving_clip` last in the chain brings it into range without hue twist.

## mv_garbage_demo.exr — motion-vector QC test (`motion_vector_visualize`)

Generated by `render_mv_garbage_exr.py` (gitignored like the main EXR — regenerate any
time; deterministic seed). 1920×1080 float32: a dim checker beauty plus `velocity.X/Y`
in **pixels/frame** containing a clean, readable flow field with **deliberate garbage**:

| Zone | Vectors | What `motion_vector_visualize` shows |
|------|---------|--------------------------------------|
| background | uniform pan (+6, +2) | one flat hue |
| left disc | solid-body rotation | the full hue wheel around the pivot |
| right disc | radial zoom | radial rainbow |
| ~1.2 % random pixels + 24 random 8×8 blocks | random ±40 px | **confetti noise** — the broken-pass signature |

Wiring: shuffle `velocity.X→red`, `velocity.Y→green` into **Front 1**, keep it
**Raw/Data, 32f**. Set `gain` ≈ **10–15 %** (UI percent; 10 = full white at 10 px/frame)
so the clean zones read mid-bright — the garbage then sparkles as clipped confetti on
top. This is the QC pass you run *before* an MV pass drives a retime/warp: confetti =
corrupt vectors; a flat field where motion obviously varies = a dead pass; mirrored hues
vs the obvious motion = a flipped axis.

## coc_demo.exr — inspect-and-edit CoC workflow (`coc_from_depth`)

Generated by `render_coc_demo_exr.py` (gitignored, deterministic). Three spheres at
staggered depths over a receding floor — **near/warm 4 m, HERO/green 10 m, far/blue
24 m**, floor 2→40 m, wall 40 m — plus `heroMatte.A` (the green sphere) and a planted
defect: **six 12×12 patches of Z = 0**, four *on the hero*, two on the floor. The
defect is invisible in beauty and effectively invisible viewing raw Z (0 vs 2–40 m
both read as flat tones on a display).

The four-step demo (depth on **Matte 1**, Raw/Data, 32f throughout):

1. **Inspect.** `coc_from_depth`: `focusDepth` 10, `focusRange` 8, `maxBlur` 100.
   View the Result: hero black (sharp), near sphere ~0.75, wall clipped white — and
   **four full-blur blotches sitting inside the sharp hero**: the Z=0 holes, caught
   *before* any blur ran. A black-box depth-defocus would have silently blurred those
   patches of an in-focus face.
2. **Edit.** `holdout_matte`: Matte 1 = the CoC map, Matte 2 = `heroMatte.A`,
   `amount` 100 → the hero's blur (defect blotches included) is held out to zero.
   The map is just an image, so any matte tool works — that's the point.
3. **Blur.** Feed the edited map into the Logik Matchbox **`y_blurs`** strength input
   (the verified consumer — true per-pixel variable blur), beauty as the source. Hero
   stays sharp wherever focus sits.
4. **Rack focus.** Keyframe `focusDepth` 4 → 24: focus walks near sphere → hero →
   far sphere. (Physical version: `thin_lens_coc` with `focalLen` 0.05, `fStop` 2.8,
   `focusDist` 10 — depths here are metres, so the thin-lens units work as-is.)

Repair path for the planted defect (instead of the protect-matte): fix Z *upstream*
of the CoC with `id_isolate`-style logic or clamp via `depth_normalize`, then compare.

## mv_garbage_sphere_demo.exr — the "invisible garbage" MV demo

Generated by `render_mv_garbage_sphere_exr.py` (gitignored, deterministic seed). The
punchline asset: **the garbage cannot be seen in the raw velocity pass, only in
`motion_vector_visualize`.** One shaded sphere moving left→right (velocity **(+8, 0)**
px/frame) over a still (0, 0) background — plus ~1 % of background pixels and sixteen
8×8 blocks carrying random **all-negative** vectors in (−40, −2).

Why the raw view hides them: a monitor shows negative channel values as black, and the
still background is also black — identical display. View `velocity.X/Y` raw and you see
a clean black frame with a red-ish sphere, nothing else. Wire it into the visualizer
(X→red, Y→green, Front 1, Raw/Data 32f, `gain` ~10) and brightness = |vector|: the
sphere reads as one flat hue and the "clean" background erupts in confetti. The gap
between the two views is the tool's entire reason to exist — signed data can hide half
its content from a display, and only a magnitude/direction visualization is trustworthy
for QC.
