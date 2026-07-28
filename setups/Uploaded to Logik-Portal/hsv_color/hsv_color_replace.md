# hsv_color_replace

**What it does:** Shifts hues near `srcHue` toward `dstHue`, leaving the rest.

**Use case:** Recolour one object/colour while protecting everything else.

**Inputs:** Front 1

**Expects:** your working/display space (hue-based)

**Variables:** `srcHue` (118.8°), `dstHue` (0°), `tol` (21.6°), `soft` (18°)

_**°** = degrees._

## Notes

**Recolour one hue, protect the rest.** It rotates only the hue band near `srcHue` toward
`dstHue` (luma-preserving), passing everything outside the band through untouched.

### Controls
- `srcHue` = the colour to change, `dstHue` = what to change it to (hue angles in degrees,
  0–360°); `tol` = band half-width, `soft` = edge feather (both also in degrees).

### Practical notes
- This is the **`dHue`-only special case** of `hsl_targeted` (which also gives saturation and
  value). Reach for it when you just need a clean hue swap on one object.
