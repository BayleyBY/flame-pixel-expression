# chroma_key

**What it does:** Matte from hue distance to `keyHue` with a `satMin` floor.

**Use case:** Quick chroma key by colour (greens, blues, skin).

**Inputs:** Front 1

**Expects:** your working/display space (hue-based)

**Variables:** `keyHue` (118.8°), `tol` (18°), `soft` (18°), `satMin` (15 %)

_**%** = drag-friendly percentage (UI 100 = 1.0 internally); **°** = degrees._

## Notes

The **hue qualifier**: a matte that's white where a pixel's hue is near `keyHue` and its
saturation clears `satMin`, black elsewhere. Written to RGB **and** the Matte.

### Controls
- `keyHue` = target hue in degrees (0–360°: red 0°, green 120°, blue 240°…); `tol` = band
  half-width and `soft` = edge feather (both also in degrees); `satMin` = saturation floor
  that **rejects greys** (whose hue is meaningless/unstable).

### Practical notes
- Quick key by colour (greens, skies, skin). Its saturation-axis sibling is `sat_matte`;
  `matte_and` the two for a tighter "this hue *and* this vividness" selection.

### Quick test
Point it at something **green** (defaults key green): matte goes white on the green, black
elsewhere — on RGB (view Result) and on OutMatte (only once **Matte 1 is wired**). A frame
with nothing green/saturated is correctly ALL BLACK: sample your target and set `keyHue`
in degrees (0° = red, 120° = green, 240° = blue; red wraps safely), then widen `tol` until
the matte fills.
