# rings

**What it does:** Concentric sine rings around Centre, spacing set by `freq`.

**Use case:** Test/alignment patterns, ripple textures, radial guides.

**Inputs:** none (uses Centre)

**Expects:** any — generates data/values

**Variables:** `freq` (5 %), `aR` (0 %), `aG` (0 %), `aB` (0 %), `bR` (100 %), `bG` (100 %), `bB` (100 %)

_**%** = drag-friendly percentage (UI 100 = 1.0 internally)._

## Notes

**Concentric rings** (`sin` of distance) around the node's **Centre**.

### Practical notes
- `freq` sets ring spacing (default 5; higher = tighter rings).
- Two colours: `aR/aG/aB` (pattern 0) → `bR/bG/bB` (pattern 1), default black→white; OutMatte
  carries the raw pattern. (See `radial_ramp` notes.)
- For rings that **expand over time**, use `pulse_rings` instead.

### Quick test
Any clip on **Front 1** → **concentric rings from Centre immediately**. Drag `freq`
(default 5) to tune the ring spacing.
