# saturation

**What it does:** Scales saturation around luminance; `sat` 0=greyscale, 100=normal, >100=boosted.

**Use case:** Quick saturation tweak or full desaturate.

**Inputs:** Front 1

**Expects:** scene-linear (Rec.709 luma weights)

**Variables:** `sat` (100 %)

_**%** = drag-friendly percentage (UI 100 = 1.0 internally)._

## Notes

**Saturation grade** — `mix(luma, colour, sat)` per channel using Rec.709 luma. `sat` 0 =
greyscale, 100 = unchanged, > 100 = boosted (can clip), < 100 desaturates toward grey.

### Practical notes
- **Luma weights are Rec.709** — correct in scene-linear, approximate elsewhere.
- This is a flat, global push. For saturation that **protects already-vivid colours and
  skin**, use `vibrance`; for a single hue, `hsl_targeted`.

### Quick test
Loads neutral (`sat` 100). Fastest check: `sat` 0 → **full greyscale**; 200 →
cartoon-vivid.
