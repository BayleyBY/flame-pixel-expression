# pmatte_rings

**What it does:** Concentric 3D shells around the centre point, spacing `ringScale`.

**Use case:** Position-based ring patterns or masks on CG geometry.

**Inputs:** Front 1 = P-world pass

**Expects:** raw / data (no colour management)

**Variables:** `cenX` (0), `cenY` (0), `cenZ` (0), `ringScale` (10 %)

_**%** = drag-friendly percentage (UI 100 = 1.0 internally)._

## Node dependencies
**Pipeline:** P-world pass (Front 1) → **this node** → (matte to comp)

Reads a **world-position (P) pass on Front 1** (RGB encode XYZ). Set the centre/extent variables to the world point/size you want to isolate; without a P pass it produces nothing meaningful. Tip: test without a render by feeding the `stmap` node into Front 1.

See `documentation/node_dependencies.md` for the full wiring guide.

## Notes

Concentric **3D rings** (a sine of world distance) radiating from a world point — like
`pmatte_sphere`, but a repeating ripple instead of a single falloff.

### Practical notes
- **Front 1 = P-world pass; `cenX/cenY/cenZ` = centre in world XYZ** (read from the P pass).
- `ringScale` sets the ring frequency (higher = tighter rings). At the default 10, one ring
  every ~63 world units — drag 1–100 to tune for your scene scale. For a **normalized 0..1
  P input** (e.g. the synthetic `stmap` test) the distances are tiny, so type ~1000.
- World-anchored, so the rings cling to the geometry — handy for **shockwaves / ripples /
  energy pulses** emanating from a point. Keyframe `cenX/Y/Z` or `ringScale` to animate.
- Read the P pass raw.
