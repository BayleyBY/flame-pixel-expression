# matte_falloff_ramp

**What it does:** Feathers a matte by remapping its own values — `smoothstep(lo, hi, m1)` shaped by `gamma`. NOT a blur (no gather): reshapes existing soft coverage only.

**Use case:** Tighten/spread an existing soft edge, or gamma a matte's falloff, without a blur node.

**Inputs:** Matte 1

**Expects:** any (data / value op)

**Variables:** `lo` (0 %), `hi` (100 %), `gamma` (100 %)

_**%** = drag-friendly percentage (UI 100 = 1.0 internally)._

## Notes

Feathers a matte by **remapping its own coverage values** — `smoothstep(lo, hi, m1)` shaped by
`gamma`. Pull `lo`/`hi` together to harden the edge, apart to spread it; `gamma` biases the
falloff.

### The honest limit
This is **not a blur** — the node can't gather neighbours, so it cannot create edge width where
none exists. It can only *reshape* the soft transition a matte already has (an anti-aliased or
keyed edge). For a true grow/shrink/blur, use a real blur node downstream. Result on RGB + Matte.

### Quick test
Loads neutral (`lo` 0 / `hi` 100). Wire a SOFT matte into **Matte 1**, then pull `lo` 30 /
`hi` 70 → the soft edge visibly **hardens/tightens**. It reshapes existing softness only —
on a hard-edged matte nothing changes (it cannot blur; that needs a real blur node).
