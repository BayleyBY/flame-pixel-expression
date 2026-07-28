# aov_grade_add

**What it does:** Tints/exposes Front 2 (one pass) and adds it to Front 1 (the running sum).

**Use case:** Isolate a single AOV, grade it, and merge it back.

**Inputs:** Front 1 = sum, Front 2 = pass

**Expects:** scene-linear

**Variables:** `exposure` (100 %), `tintR` (100 %), `tintG` (100 %), `tintB` (100 %)

_**%** = drag-friendly percentage (UI 100 = 1.0 internally)._

## Node dependencies
**Pipeline:** running sum (Front 1) + next pass (Front 2) → **this node**

Consumes specific **render AOVs/passes** delivered by your renderer or extracted from EXR layers upstream (a Read/MUX/Channel node). The passes are data/light — keep them in the right space (linear for light math) and wire each to the input named below. Grade one pass and add it back to the sum (scene-linear).

See `documentation/node_dependencies.md` for the full wiring guide.

## Notes

The core **"isolate a pass, art-direct it, put it back"** move: `running_beauty + pass *
tint * exposure`. This is why you render in passes at all.

### How to wire it
- **Front 1 = the running beauty** (or another pass total), **Front 2 = the single pass** you
  want to tweak. Tint and expose Front 2, then add it back into Front 1.
- Chain one node per pass you want to touch; passes you don't touch can stay in the
  `aov_add` running sum.

### Practical notes
- **Scene-linear.** `exposure` scales the pass's intensity, `tintR/G/B` recolours it — e.g.
  warm just the bounce light, or knock the spec down a stop, with no re-render.
- Keeps Front 1's alpha.
