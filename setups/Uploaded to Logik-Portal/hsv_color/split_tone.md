# split_tone

**What it does:** Tints shadows toward `shadowHue` and highlights toward `highHue`, weighted by luma; `balance` slides the pivot.

**Use case:** Classic teal-shadow / warm-highlight (and similar) colour looks.

**Inputs:** Front 1

**Expects:** your working/display space (tonal + hue-based)

**Variables:** `shadowHue` (208.8°), `highHue` (28.8°), `shadowAmt` (10 %), `highAmt` (10 %), `balance` (0 %)

_**%** = drag-friendly percentage (UI 100 = 1.0 internally); **°** = degrees._

## Notes

Tints the **shadows** toward one colour and the **highlights** toward another — the
backbone of a graded "look" (the ubiquitous teal-shadow / warm-highlight being the obvious
one). It's a colour move keyed off *brightness*, which is exactly what RGB makes awkward
and tonal/HSV thinking makes easy.

### How it works
Pixel luma drives two weights: a shadow weight that's strong in the darks and a highlight
weight that's strong in the brights. Each region is nudged toward its tint colour — derived
from `shadowHue` / `highHue` at full saturation — *centred* so a neutral tint does nothing
and a hue pushes some channels up and others down (a tint, not a brightness change).
`balance` slides the luma pivot between the two regions.

### Controls
- `shadowHue` / `highHue` — hue of each tint in degrees of the wheel (red 0°, orange ~25°,
  yellow ~54°, green ~120°, cyan 180°, blue ~240°, magenta ~300°).
- `shadowAmt` / `highAmt` — strength of each tint (start small, ~10).
- `balance` — -50..50, shifts the shadow/highlight split point. Negative throws more of
  the image into "highlight", positive into "shadow".

### Why use it
It's the fastest way to put a cohesive colour personality on a plate: cool the shadows and
warm the highlights for the modern blockbuster look, or push complementary hues for a
stylised grade. Defaults are a gentle teal-blue shadow (`208.8°`) / warm-orange highlight
(`28.8°`).

### Practical notes
- **Keep amounts low.** 5–15 reads as a grade; higher reads as a colour cast.
- **Complementary hues** (≈180° apart on the wheel) give the strongest, most filmic
  separation — teal/orange is 208.8°↔28.8°, roughly opposite.
- **`balance` is your midtone protector** — slide it to keep the tint off the faces/midtones
  and concentrated in the deep shadows or bright highlights.
- Works in your working/display space; the look depends on where your blacks and whites
  sit, so set exposure/contrast first, tint second.
