#!/usr/bin/env python3
"""Render coc_demo.exr — a depth/CoC test asset for `coc_from_depth` (and
`thin_lens_coc`), built to showcase why an EXTERNAL, editable CoC map beats a
black-box defocus: you can INSPECT it (catch depth defects before they blur the
comp) and EDIT it (protect a hero object with a matte) before any blur runs.

Scene (1920x1080, float32, scanline ZIP — conventions of render_aov_exr.py):
  back wall   depth 40 m, dim grid
  floor       depth ramps 2 m (bottom) -> 40 m (horizon)
  3 spheres   near/left 4 m (warm), HERO/mid 10 m (green), far/right 24 m (blue)
  DEFECT      six patches of Z = 0 — four on the HERO sphere, two on the floor.
              Invisible in beauty; near-invisible in a raw Z view (0 vs 4..40 on a
              display that shows tens-of-metres values as solid white); they
              explode to full blur in the CoC map the moment focus is anywhere
              behind them. The inspect story.

Layers:
  R/G/B/A       — shaded beauty (context; also what you defocus downstream)
  depth.Z       — metres (Z=0 in the defect holes; no sky — wall closes the frame)
  heroMatte.A   — solid matte of the mid sphere, for the EDIT story:
                  holdout_matte (Matte 1 = CoC map, Matte 2 = heroMatte) zeroes
                  the hero's blur so it stays sharp wherever focus sits.

Suggested values (depth on MATTE 1, Raw/Data, 32f): focusDepth 10, focusRange 8,
maxBlur 100 -> hero sharp, near sphere ~75% blur, wall clipped to max — and four
max-blur blotches INSIDE the sharp hero = the caught defect. Keyframe focusDepth
4 -> 24 for a rack focus. thin_lens_coc equivalents: focalLen 0.05, fStop 2.8,
focusDist 10. Deterministic (fixed geometry, no RNG) so the file is reproducible.
"""
import os
import numpy as np
import OpenEXR

W, H = 1920, 1080
OUT_DIR = os.path.dirname(os.path.abspath(__file__))

yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)

beauty = np.zeros((H, W, 3), np.float32)
depth = np.zeros((H, W), np.float32)

# ---------------------------------------------------------------- wall + floor
HORIZON = int(H * 0.50)
grid = ((np.floor(xx / 160) + np.floor(yy / 160)) % 2) * 0.02
beauty[:] = (0.05 + grid)[..., None]                     # wall
depth[:] = 40.0

floor_m = yy > HORIZON
t = np.clip((yy - HORIZON) / (H - 1 - HORIZON), 0.0, 1.0)  # 0 at horizon, 1 at bottom
checker = ((np.floor(xx / 120) + np.floor(yy / 60)) % 2) * 0.04
fb = 0.07 + checker
for i, g in enumerate((1.0, 0.95, 0.85)):                 # slightly warm floor
    beauty[..., i] = np.where(floor_m, fb * g, beauty[..., i])
depth = np.where(floor_m, 40.0 + t * (2.0 - 40.0), depth)  # 40 m at horizon -> 2 m

# ---------------------------------------------------------------- spheres
def sphere(cx, cy, r, z, tint):
    d2 = (xx - cx) ** 2 + (yy - cy) ** 2
    m = d2 < r * r
    nz = np.sqrt(np.clip(1.0 - d2 / (r * r), 0.0, 1.0))
    lam = np.clip(-0.45 * (xx - cx) / r - 0.45 * (yy - cy) / r + 0.65 * nz, 0.0, 1.0)
    for i in range(3):
        beauty[..., i] = np.where(m, 0.05 + lam * tint[i], beauty[..., i])
    np.copyto(depth, np.float32(z), where=m)
    return m

sphere(W * 0.26, H * 0.66, 250.0, 4.0, (0.85, 0.45, 0.20))        # near, warm
far_m = sphere(W * 0.74, H * 0.40, 95.0, 24.0, (0.25, 0.45, 0.90))  # far, blue
hero_m = sphere(W * 0.51, H * 0.52, 155.0, 10.0, (0.25, 0.80, 0.35))  # HERO, green

# ---------------------------------------------------------------- depth defects
# Z = 0 holes: invisible in beauty, catastrophic for any depth consumer.
HOLES = [  # (x, y) top-left of 12x12 patches — four on the hero, two on the floor
    (int(W * 0.49), int(H * 0.47)), (int(W * 0.545), int(H * 0.50)),
    (int(W * 0.50), int(H * 0.565)), (int(W * 0.53), int(H * 0.44)),
    (int(W * 0.18), int(H * 0.86)), (int(W * 0.62), int(H * 0.78)),
]
for (hx, hy) in HOLES:
    depth[hy:hy + 12, hx:hx + 12] = 0.0

# ---------------------------------------------------------------- write EXR
def ch(x):
    return np.ascontiguousarray(x.astype(np.float32))

channels = {
    "R": ch(beauty[..., 0]), "G": ch(beauty[..., 1]), "B": ch(beauty[..., 2]),
    "A": ch(np.ones((H, W), np.float32)),
    "depth.Z": ch(depth),
    "heroMatte.A": ch(hero_m.astype(np.float32)),
}
header = {
    "compression": OpenEXR.ZIP_COMPRESSION,
    "type": OpenEXR.scanlineimage,
}
OpenEXR.File(header, channels).write(f"{OUT_DIR}/coc_demo.exr")
print(f"wrote {OUT_DIR}/coc_demo.exr (depth 2-40 m, {len(HOLES)} Z=0 defect holes, "
      f"heroMatte for the protect edit)")
