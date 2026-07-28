# matte_grade

**What it does:** Lift / gamma / gain on the matte (clamped) — same convention as `lift_gamma_gain`.

**Use case:** Tighten or spread a matte's edge/density.

**Inputs:** Matte 1

**Expects:** any (data / value op)

**Variables:** `lift` (0 %), `gamma` (100 %), `gain` (100 %)

_**%** = drag-friendly percentage (UI 100 = 1.0 internally)._

## Notes

**Lift / gamma / gain** on the matte, clamped — the same convention as `lift_gamma_gain`
(`pow(max(m1 * gain + lift, 0), 1/gamma)`), so it behaves consistently with the RGB grade.
- `lift` — raises the black floor of the matte (offset; lifts empty areas).
- `gamma` — shifts the midpoint: `>100` spreads/opens the edge (brighter mids), `<100` chokes it.
- `gain` — scales density (multiply).

Tightens or opens a matte's edge; defaults (`lift 0 / gamma 100 / gain 100`) are neutral (pass-through).

### Quick test
Loads neutral (0 / 100 / 100) — no change on load is correct. Wire a SOFT matte (`radial_ramp`
render) into **Matte 1**: `gamma` 200 visibly opens/spreads the soft edge, 50 chokes it,
`lift` 20 greys the black surround.
