# saturation_by_luma

**What it does:** Saturation that varies with luma: ramps from `satLow` (shadows) to `satHigh` (highlights) across [`loThr`..`hiThr`], mixing each channel toward grey.

**Use case:** Desaturate only shadows (or only highlights) — tame noisy blacks or electric speculars without a global pull.

**Inputs:** Front 1

**Expects:** scene-linear (Rec.709 luma weights)

**Variables:** `satLow` (100 %), `satHigh` (100 %), `loThr` (20 %), `hiThr` (80 %)

_**%** = drag-friendly percentage (UI 100 = 1.0 internally)._

## Notes

Saturation that **depends on brightness** — the single most common "advanced" saturation move.
Instead of one global pull, the amount ramps from `satLow` (in shadows) to `satHigh` (in
highlights) across luma `loThr`..`hiThr`, then each channel mixes toward grey (`L`) by that amount.

### Recipes
| Goal | Move |
|------|------|
| Kill noisy chroma in the blacks | `satLow` ~30, leave `satHigh` 100 |
| Tame electric highlights | `satHigh` ~50 (or use `highlight_desaturate`) |
| Boost only midtones | raise both thresholds inward, `satLow`/`satHigh` 100, mid >100 |

Defaults (`satLow`=`satHigh`=100) are identity. **Expects scene-linear** (Rec.709 luma weights).
