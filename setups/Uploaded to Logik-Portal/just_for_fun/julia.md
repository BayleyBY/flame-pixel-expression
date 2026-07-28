# julia

**What it does:** Escape-time Julia set; constant `cRe`/`cIm` picks the shape (keyframe to morph), `gain`/`gamma` shape the bands. Grayscale.

**Use case:** Animated organic fractal element; morphing background or matte.

**Inputs:** none

**Expects:** any — generates data/values

**Variables:** `zoom` (400.0), `cRe` (-80 %), `cIm` (15.6 %), `gain` (100 %), `gamma` (100 %)

_**%** = drag-friendly percentage (UI 100 = 1.0 internally)._

## Notes

The **Julia** companion to `mandelbrot`: same 8-iteration escape-time engine, but `z`
**starts at the pixel** and `c` is a **constant** you control with `cRe`/`cIm`. Sweeping
that constant morphs the whole shape — which is the fun part.

### The morph (keyframe `cRe`/`cIm`)
`cRe`/`cIm` is a point in the complex plane; each value gives a different Julia set.
**Keyframe them** to animate a continuously-morphing fractal. Good values to try:
| `cRe` | `cIm` | Look |
|-------|-------|------|
| -80 | 15.6 | default — connected, dragon-ish |
| -40 | 60 | spiral arms |
| 28.5 | 1 | dense, near-circular |
| -70.176 | -38.42 | classic "rabbit" |
| -83.5 | -23.21 | lightning / dendrite |

Animate a small loop (e.g. `cRe` -80→-70→-80 over 100 frames) for a breathing morph.

### Same shallow caveat
Like `mandelbrot`, this is **8 total iterations** (the 4-formula chain expands ~8x per
inlined step, so deeper is impractical). Interiors read solid; edges band. It's a
texture/animation tool, not a deep renderer.

### Output (`gain` / `gamma`)
**Grayscale** — the escape value written to RGB **and** Matte (via `_solid`). As in
`mandelbrot`, `gamma` curves the bands (`>100` darkens mids / crisper, `<100` lifts / more
glow) and `gain` scales brightness after; both default `100`, order `clamp(pow(escape, gamma)
* gain, 0, 1)`. Tint downstream or mask off the Matte. Pan/zoom via node **Centre** + `zoom`.
