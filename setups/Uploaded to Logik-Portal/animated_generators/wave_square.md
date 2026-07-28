# wave_square

**What it does:** Scrolling hard on/off stripes; `wavelength` period, animated `t`.

**Use case:** Strobe/blink patterns, hard barcode-style wipes.

**Inputs:** none

**Expects:** any — generates data/values

**Variables:** `wavelength` (200), `t` (animated %), `aR` (0 %), `aG` (0 %), `aB` (0 %), `bR` (100 %), `bG` (100 %), `bB` (100 %)

_**%** = drag-friendly percentage (UI 100 = 1.0 internally)._

## Notes

**Scrolling square stripes** — a hard on/off step at the half-cycle, so it's binary (no
gradient).

### Practical notes
- `wavelength` = stripe period (px); `t` is the keyframed clock (0 → 200 over frames 1–100;
  edit keys for speed/length — see `wave_sine`).
- Two colours `aR/aG/aB`→`bR/bG/bB`; raw pattern on OutMatte. Uses: shutters, barcodes,
  hard-edged wipes, blink patterns.
