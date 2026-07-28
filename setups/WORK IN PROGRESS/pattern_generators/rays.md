# rays

**What it does:** Radial rays around Centre; `rays` sets the count, `rot` the rotation.

**Use case:** Sunbursts, star/optical flares, radial wipes.

**Inputs:** none (uses Centre)

**Expects:** any — generates data/values

**Variables:** `rays` (8), `rot` (0°), `aR` (0 %), `aG` (0 %), `aB` (0 %), `bR` (100 %), `bG` (100 %), `bB` (100 %)

_**%** = drag-friendly percentage (UI 100 = 1.0 internally); **°** = degrees._

## Notes

A **radial sunburst** — `rays` spokes via `atan` around the node's **Centre**.

### Practical notes
- `rays` = number of spokes; `rot` = rotation in **degrees**.
- Two colours `aR/aG/aB`→`bR/bG/bB` (default black→white), raw pattern on OutMatte.
- `rot` is a **static** angle — for a spinning version use `spin_rays`.

### Quick test
Any clip on **Front 1** → **8-spoke black/white sunburst from Centre immediately**. `rays`
sets the count; `rot` is degrees (static — `spin_rays` is the animated one).
