# sdf_polygon

**What it does:** Regular n-gon (`sides`, `radius`, `rot`); `hollow` 0–100 cuts out the middle.

**Use case:** Polygonal masks/outlines (hexagons, triangles), stylised shapes.

**Inputs:** none (uses Centre)

**Expects:** any — generates data/values

**Variables:** `radius` (200), `sides` (6), `rot` (0°), `hollow` (0 %), `soft` (2.0)

_**%** = drag-friendly percentage (UI 100 = 1.0 internally); **°** = degrees._

## Notes

A **regular n-gon matte** (SDF) — triangles, hexagons, etc. — centred on **Centre**, with the
shared hollow control.

### Controls
- `sides` = number of sides (3 = triangle, 5 = pentagon, 6 = hexagon…).
- `radius` = circumradius (centre to vertex), in pixels.
- `rot` = rotation in **degrees** (so a full turn is 360).
- `hollow` 0 = solid → cuts an inward hole (frame/outline); `soft` = edge feather.

### Practical notes
- Built from a true-Euclidean regular-polygon SDF (fold the angle into one wedge — formula
  `a` — then measure distance to the edge segment via `q`/`d`), so edges stay crisp at any
  size and `hollow` grows evenly from the first nudge.
- Uses: polygonal masks and outlines, stylised shapes, aperture/iris mattes.
