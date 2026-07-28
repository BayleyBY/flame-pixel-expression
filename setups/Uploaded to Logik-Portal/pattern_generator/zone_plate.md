# zone_plate

**What it does:** `sin(r²)` Fresnel-ring test target around Centre (rings densen outward); `freq` sets ring density. Two-colour; matte = pattern.

**Use case:** Resolution/aliasing test chart, moiré reference, op-art texture.

**Inputs:** none (uses Centre)

**Expects:** any — generates data/values

**Variables:** `freq` (10, ÷10000), `aR` (0 %), `aG` (0 %), `aB` (0 %), `bR` (100 %), `bG` (100 %), `bB` (100 %)

_**%** = drag-friendly percentage (UI 100 = 1.0 internally); **÷N** = UI value divided by N internally._

## Notes

A **`sin(r²)` zone plate** (Fresnel/Newton's-rings target): rings that get **denser the further
out** you go — the classic resolution and aliasing test pattern, and excellent moiré bait.

### Why r² (not r)
`rings` uses `sin(dist)` — evenly spaced. Here the phase is `r²`, so ring frequency rises with
radius, sweeping through the whole frequency range in one image. That's what makes it reveal
sampling/aliasing artefacts (and beat into moiré against other grids or a screen).

### Controls
- `freq` — ring density (default 10; small moves change the pattern a lot because `r²` is
  large).
- Centred on the node **Centre**; two-colour A→B like the other pattern generators, `matte` =
  raw pattern.
