# contrast

**What it does:** Scales values around a `pivot`; `contrast` >100 increases.

**Use case:** Add/reduce contrast about a chosen mid grey (`pivot` 18 = 0.18 scene-linear, the default).

**Inputs:** Front 1

**Expects:** scene-linear (pivot 18; use ~50 in display/log)

**Variables:** `contrast` (100 %), `pivot` (18 %)

_**%** = drag-friendly percentage (UI 100 = 1.0 internally)._

## Notes

Scales values around a `pivot`: `pivot + (value - pivot) * contrast`. Tones above the pivot
go up, tones below go down, and the pivot itself stays put — so it stretches or compresses
the range without shifting the midpoint.

### The pivot is the whole game
The pivot is the tone that doesn't move. Everything hinges on putting it where your "middle"
actually is **in the current encoding**:
- **scene-linear** → `pivot` `18` (= 0.18, 18% middle grey), the default.
- **display / log / sRGB** → roughly `50`.

Pick the wrong pivot and contrast also shifts overall brightness (the image gets darker or
lighter as you add contrast), which usually isn't what you want.

### Practical notes
- `contrast` > 100 increases, < 100 flattens, 100 is unchanged.
- **No clamp** — strong contrast can drive values negative or super-white. Follow with
  `aov_clamp_negative` or a clamp if a downstream op can't take it.
- Do contrast *after* exposure/white-balance so the pivot sits at the right level.

### Quick test
Loads neutral (`contrast` 100) — **no change on load is correct**. Set `contrast` 200 →
shadows crush and highlights lift around the untouched `pivot` (18); 50 flattens. On
display/sRGB material set `pivot` 50 first, or the whole image also brightens/darkens.
