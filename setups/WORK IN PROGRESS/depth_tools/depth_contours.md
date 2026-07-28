# depth_contours

**What it does:** Topographic iso-depth lines every `spacing`.

**Use case:** Visualise depth structure; tech/HUD look; holdout lines.

**Inputs:** Matte 1 = depth

**Expects:** raw / data (no colour management)

**Variables:** `spacing` (0.1), `lineWidth` (5 %)

_**%** = drag-friendly percentage (UI 100 = 1.0 internally)._

## Node dependencies
**Pipeline:** depth pass (Matte 1) → **this node**

Reads the **Z/depth pass on Matte 1** (the library convention — `m1`). Raw Z is in scene units, so set the normalising range to your near/far. No depth on Matte 1 = no useful result (input wiring is never saved in the setup file — re-wire it in Batch every time).

See `documentation/node_dependencies.md` for the full wiring guide.

## Notes

Draws **topographic iso-depth lines** — a bright line every `spacing` in depth — over the
pass. Mostly a **diagnostic / look** tool: it makes the shape of a depth pass legible at a
glance, and doubles as a stylised contour effect.

### Practical notes
- **Depth on Matte 1.** `spacing` is in **depth units** and `lineWidth` in **percent of a
  depth unit** (100 = one unit), so normalise first (`depth_normalize`) or the lines bunch
  up / vanish at world-unit scales.
- Reduce `lineWidth` for fine lines; increase `spacing` for fewer of them.

### Quick test
No depth pass needed: render `radial_ramp` (defaults) and wire it into **Matte 1** as fake
depth → **concentric contour rings appear immediately**. Any greyscale ramp works. On real
raw Z, run `depth_normalize` first — at world-unit scales the default `spacing` 0.1 makes
the lines bunch up or vanish.
