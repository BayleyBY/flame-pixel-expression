# marble

**What it does:** Turbulence-distorted vein bands (`freq` spacing, `turb` distortion) — Perlin's classic marble. Default colours pale-stone/dark-vein; two-colour.

**Use case:** Marble/stone texture, veined organic looks, paint-swirl bases.

**Inputs:** none

**Expects:** any — generates data/values

**Variables:** `freq` (5 %), `turb` (6.0), `aR` (85 %), `aG` (85 %), `aB` (83 %), `bR` (15 %), `bG` (15 %), `bB` (18 %)

_**%** = drag-friendly percentage (UI 100 = 1.0 internally)._

## Notes

Procedural **marble** (Perlin's classic recipe): straight vein bands along X, displaced by
value-noise **turbulence** so they swirl and fold like stone.

- `freq` — vein spacing. `turb` — swirl amount (this is what makes it marble rather than stripes).
- Default colours are pale-stone → dark-vein; two-colour, so dial any stone palette. Rotate the
  whole look by feeding it through a transform upstream, or pair with `cosine_palette`.

### Quick test
Any clip on **Front 1** → **veined pale-stone marble immediately**. Set `turb` 0 → straight
bands (proves the turbulence is what makes it marble); crank `turb` 10 for heavy swirl.
