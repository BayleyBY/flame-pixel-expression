# Project status

*Hand-maintained dashboard — update alongside CLAUDE.md/README on library changes
(`/sync-docs` does not manage this file). Last updated: **2026-07-30**.*

## Library

| Bucket | Count | State |
|---|---|---|
| `setups/Uploaded to Logik-Portal/` | 112 | Verified in Flame 2027.1, published to the Logik Portal |
| `setups/WORK IN PROGRESS/` | 45 | Held back; every `.md` has a "### Quick test" recipe |
| `setups/_READY_FOR_LOGIK/` | 1 | `hsv_color/hsv_grade` — Flame-verified 2026-07-23, staged for next Portal upload |
| `setups/stmap_generators/` (fallback) | 4 | Voronoi cell family (2026-07-29) — crystallize/shuffle/texture_bomb/stamp_scatter ✅ ALL VERIFIED in Flame (stamp_scatter's cell-edge matte rework re-verified 2026-07-30); awaiting user sort |
| **Total** | **162** | Validator: 0 errors / 0 warnings · glslangValidator: all compile |

## Pending verification / attention

- **The four voronoi-cell maps** (`voronoi_crystallize_map` / `voronoi_shuffle_map` /
  `texture_bomb_map` / `stamp_scatter_map`, in the `setups/stmap_generators/` fallback) —
  ✅ **all verified in Flame** (2026-07-29; stamp_scatter's reworked cell-edge matte
  re-verified 2026-07-30). Only remaining action: the user
  sorts them into the layout / next Portal batch. Pairs in `demo_images/stmap_demos/`.
- ⚠ **UI drag-range rescale (2026-07-28) — the whole library changed; NOTHING re-verified
  in Flame yet.** 368 variables across 106 setups were rescaled to drag-friendly UI units
  (0–100 %, degrees, ÷N — see the "UI drag-range rescale" block in `tools/generate_setups.py`).
  Rendered output at defaults is mathematically unchanged (UI value ÷ factor = old value),
  and the whole library passes the validator + glslangValidator, but **every Portal copy is now stale**
  and the "verified in Flame 2027.1" status strictly re-opens until a spot re-check.
  Priority spot-checks: `julia` (longest expression, 6.7k chars — 6% past the previously
  proven ceiling), one voronoi, one hue tool (`hue_rotate`), one animated (`wave_sine`),
  one degrees angle (`rays`/`sdf_polygon`).
- ⚠ **`channel_pack` / `channel_unpack`** — widened to 4 channels 2026-07-23 (ch4 = Front 2
  luma on OutMatte; unpack `pick` 3 = m1). **Not yet re-verified in Flame**; Quick tests in
  their `.md`s. Portal still has the 3-wide versions until the user re-uploads.
- ⚠ **`radial_ramp`, `palette_quantize`** (WORK IN PROGRESS) — 2026-07-21 bug-fixes never
  eyeballed in Flame; their Quick tests flag exactly what to confirm.
- **Next Portal batch** (user's call): now effectively the whole library (rescale), plus
  the 4-wide pack pair, `hsv_grade`, and the four verified voronoi-cell maps.

## 2026-07-30 session log

- **`stamp_scatter_map` matte reworked (user request): soft-disc coverage → voronoi
  cell-edge lines. ✅ VERIFIED in Flame 2026-07-30.** OutMatte is now the F2−F1 crack network (`voronoi_edges`' look)
  computed from the SAME four candidate points as the stamps, so the lines trace the
  exact boundaries between stamps at any `jitter`/`seed`. `soft` (obsolete with the
  coverage gone) replaced by `edgeW` (line width, % of a cell, default 8); comp stamps
  through their own alpha now. Second-min of 4 done with pairwise min/max algebra
  (`F2 = min(max(minA, minB), min(maxA, maxB))`, verified ≡ sort) — matte expr 3653
  chars, no formula changes. Known limit documented: the 2×2 window makes ~1.6% of
  line pixels bloom/thin at `jitter` 100 (measured vs a ground-truth window; exact at
  ≤ 70) — same accepted class as the stamp pick itself. `_stamp_cov()` → `_stamp_dist()`
  in the generator; demo pair + contact sheet 2 regenerated (offline sim eyeballed:
  clean crack network). The user confirmed it works in Flame the same day.

## 2026-07-29 session log

- **`stamp_scatter_map` (✅ VERIFIED in Flame 2026-07-29, both builds)** — the user's
  "stamp tool" idea: whole-source stamps scattered one per voronoi cell, per-cell random
  rotation 0–360° (`rotVar`, via `mat2` — first matrix op in the library, now
  Flame-proven) and size (`sizeVar`, ±50% at 100). Weighted `soft` UV blending proved
  WRONG for discrete stamps (sweeps colour streaks across the gaps — caught in the
  offline sim), so RGB uses the hard argmin (`_vcell_argmin_*`, back from retirement,
  winner feeding a single `uvS` formula) and **softness lives in the MATTE**: OutMatte =
  summed soft-disc coverage (`soft` 0–100 feather, default 25; fades hide cell-boundary
  cuts; comp = OutMatte × stamp alpha) — *coverage matte since replaced by the cell-edge
  lines, see the 2026-07-30 log*. Stamps can't overlap (one sample per pixel —
  keep `stampSize` ≲ 0.8×`scale`); stamp image needs alpha or clean padding. Demo pair +
  synthetic `stamp_source.png` in `stmap_demos/` (15 tools).

- **`soft` cell-edge melting + `texture_bomb_map`.** The argmin core was replaced by an
  inverse-power **weighted UV blend** (`w = 1/(d²ᵉ + ε)`, `e = mix(12, 1.5, soft)`) —
  simpler AND shorter than the compare-select chain; `soft` 0 ≈ hard cells (thin AA
  boundary), 100 = smooth warp field. Softness must live in UV space because the
  downstream STMap samples only once. `voronoi_crystallize_map`/`voronoi_shuffle_map`
  gained `soft` (default 0); NEW **`texture_bomb_map`** grows a seamless full-frame
  texture from the `swatch` square around Centre (each cell = a random source window,
  translations blended by `soft`; defaults swatch 20 / scale 130 / soft 35). The user
  verified both voronoi maps in Flame BEFORE the rework (proving the argmin chain, now
  retired) and then **verified all three weighted-build setups in Flame the same day**. `stmap_demos.py` updated (14 tools).

- **Two new ST-map setups: `voronoi_crystallize_map` + `voronoi_shuffle_map`** — the
  user's "glitch_block_map × voronoi on a texture" idea. Shared voronoi cell-ARGMIN
  machinery (`_vcell_*` builders): 2×2 CENTRE-JITTERED neighbourhood with a vec3
  compare-select chain in the formula slots (a 3×3 argmin would ~16× the expression,
  past the proven length ceiling; rare wrong-cell pixels at jitter 100 — accepted).
  Crystallize = stained-glass mosaic of any texture (STMap downstream); shuffle =
  organic-cell block displacement (`corruption` 0 = identity on load, `jitter` 0 =
  square blocks). Landed in the `setups/<category>/` fallback; `stmap_demos.py` gained
  both (exact GLSL math; stale scratchpad path for `arch_base.png` also fixed) and
  regenerated everything byte-identical except the two contact sheets.

## 2026-07-28 session log

- **CoC workflow verified end-to-end in Flame**: `coc_demo.exr` added (`demo_images/`,
  gitignored, seeded script — 3 spheres at 4/10/24 m, Z=0 defect holes on the hero,
  `heroMatte` for the protect edit). **Verified downstream consumer: Logik Matchbox
  `y_blurs` (strength input = the CoC map, true per-pixel variable blur) — confirmed
  with BOTH `coc_from_depth` and `thin_lens_coc`** — named in
  `node_dependencies.md` §2 and the shared `_DEP_DEFOCUS` text (coc_from_depth /
  thin_lens_coc / depth_dof_mask `.md`s).
- **Two MV-QC demo EXRs added** (`demo_images/`, gitignored, seeded scripts):
  `mv_garbage_demo.exr` (pan/vortex/zoom + confetti garbage) and
  `mv_garbage_sphere_demo.exr` (sphere moving L→R; all-negative garbage vectors —
  invisible in a raw view, confetti in `motion_vector_visualize`). Both verified
  working in Flame by the user; recipes in `demo_images/README.md`.
- **Crypto pickers reworked for byte-entry ids (✅ VERIFIED in Flame 2026-07-28 — user
  pulled a working matte from the demo EXR, proving `uint` + `uintBitsToFloat` integer
  ops work in Flame's dialect, first use in the library):** the user discovered Flame's
  variable fields **hard-clamp typed entry to ±5000**, making raw float32 Cryptomatte ids
  untypeable. `crypto_pick_2rank`/`4rank` now take `idByte1-4` (the hash's four hex pairs
  as decimal 0–255) and rebuild the exact float32 in a formula. Manifest +
  `render_aov_exr.py` now print the byte values. Clamp fact recorded in CLAUDE.md gotchas.
- **`pmatte_sphere` prad default 1.0 → 500; `pmatte_rings` ringScale → pct with retuned
  default** (UI 10 = math 0.1, ~63-world-unit ring spacing) — both were calibrated for
  normalized 0..1 P data, useless at real world scale. Note: ringScale's default changes
  LOOK (not just units), unlike the blanket rescale. User verified `pmatte_sphere` works
  in Flame with the renamed vars (below).
- **`pmatte_sphere`/`pmatte_rings`/`pmatte_rays` variable rename**: `cenR/cenG/cenB` →
  `cenX/cenY/cenZ` (`pmatte_rays`: `cenX`/`cenZ`) — they are world-space coordinates, not
  colours, and the R/G/B names invited exactly the "why is it black" confusion. Bare
  `x`/`y`/`z` are impossible (reserved built-ins). `box_matte` keeps `cenR/G/B` (genuinely
  RGB colour values). Shared `DIST3` formula updated; docs/README/translations synced.
  These three setups now also differ from their Portal copies.
- **UI drag-range rescale**: Flame value fields drag in whole-number steps, so 0..1-range
  variables (mix amounts, thresholds, hue fractions, tiny frequencies, radian angles) were
  unusable to click-drag. A build-time rescale layer in the generator (`RESCALE_BY_NAME` +
  `RESCALE` tables) now emits them in UI units — percent (÷100), degrees (`radians()` or
  ÷360 for hue/turn fractions), or ÷N for tiny frequencies — while `SETUPS` keeps natural
  math units. Defaults/keyframes scale up so on-load output is identical. `.md` variable
  tables auto-annotate units (%/°/÷N). Deliberately NOT rescaled: pixel sizes/counts,
  depth/P-world values (pass units), seeds, integer selectors, physical lens units, stops,
  crypto ids, `difference_matte` gain.

## 2026-07-23 session log

- `despill_blue` — user built in Flame from `despill_green`; integrated into the generator,
  regenerated in place in `Uploaded to Logik-Portal/color_grade/` (verified, published).
- `hsv_grade` — new HSV-sandwich grade (`rgb_to_hsv` → it → `hsv_to_rgb`): wrapping
  `hueShift`, `satGain`/`satGamma`, `valGain`/`valGamma`. Verified in Flame; staged.
- `channel_pack`/`channel_unpack` widened to 4 channels (see above).
- `demo_images/` added — test assets (see below). EXR gitignored (87 MB, regenerable).
- Doc lessons from the user's live STMap tests: **32-bit-float maps end-to-end** (16f
  quantizes UV → soft results), **prefer Transform for affine moves** (STMap sampler is
  bilinear), **CA needs the per-channel workflow** (one map = uniform zoom). Shared
  `_STMAP_NOTE` on all 11 UV-map emitters + `node_dependencies.md` checklist points 5/6.

## Demo assets (`demo_images/`)

- `aov_demo_render.exr` — synthetic CG render, 18 layers/38 channels: beauty, albedo,
  diffuse + **direct/indirect(unoccluded) split**, specular, over-range emission, AO, N, P,
  depth.Z, screen-space velocity, real 2-rank Cryptomatte (MurmurHash3 ids + manifest).
  Feeds every data-consuming setup; ids + scene ground truth in `aov_demo_manifest.txt`.
- Beauty rebuilds proven: baked path exact (4.3e-7); three-way split w/ `ao_multiply` exact
  off edges (comp-side AO's filtered-product limitation — 0.12% edge pixels, max 2e-2).
- `stmap_demos/` — map + expected-result reference pairs for all 10 ST-map generators
  (exact GLSL math, bilinear STMap simulation), `arch_base.png` + `uv_test_chart` sources,
  squeezed anamorphic source, CoC previews from the EXR's real depth.
- Comparisons: `hue_preserving_clip_demo.png`, `screen_merge_demo.png`, contact sheets.

## Standing facts

- Repo public: `github.com/BayleyBY/flame-pixel-expression` — push to `origin main` normally.
- Golden rule: `tools/generate_setups.py` is the single source of truth; never hand-edit
  generated files. Routine loop: edit generator → regenerate → validate → compile-check →
  doc sync (`/sync-docs`) → commit/push.
- Layout is the user's hand-managed publication state; generator regenerates in place.
- The node cannot gather (no neighbour sampling, no warping/blur in-node) — map generators
  always pair with a downstream STMap/Defocus.
