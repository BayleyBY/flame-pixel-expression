# radial_ramp

**What it does:** Radial gradient from Centre: white in the middle to black at `radius`, edge shaped by `softness`.

**Use case:** Vignettes, falloff masks, soft round mattes, light pools.

**Inputs:** none (uses Centre)

**Expects:** any — generates data/values

**Variables:** `radius` (600), `softness` (100 %), `aR` (0 %), `aG` (0 %), `aB` (0 %), `bR` (100 %), `bG` (100 %), `bB` (100 %)

_**%** = drag-friendly percentage (UI 100 = 1.0 internally)._

## Notes

A **radial gradient / vignette** centred on the node's **Centre** control — white at the
centre falling to black at `radius`.

### Two colours (shared across the tonal generators)
The pattern is a 0..1 mask blended `mix(A, B, pattern)` per channel: **colour A** `aR/aG/aB`
(default black, where the pattern = 0) → **colour B** `bR/bG/bB` (default white, where it = 1).
Defaults reproduce the original greyscale; set all three of a colour equal for a
luminance-only look. **OutMatte carries the raw 0..1 pattern**, regardless of the colours.
(Colour values run 0–100 per channel.)

### Practical notes
- `radius` = falloff radius in px; `softness` 0 = hard-edged circle, 100 = smooth falloff all
  the way from centre. **Centre** positions it.
- The go-to for vignettes, spotlight masks, and soft radial holdouts.

### Quick test
⚠ **Re-verify the 2026-07-21 fix:** set `softness` 0 → a **clean hard-edged circle with
no speckle/sparkle on the rim** (the old bug). Normal load: soft white glow centred at the
image middle, radius 600 px, raw ramp on OutMatte (Matte 1 wired).
