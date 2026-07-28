#!/usr/bin/env python3
"""Render mv_garbage_demo.exr — a motion-vector QC test asset for
`motion_vector_visualize`: a clean, readable flow field with deliberate GARBAGE
injected, so the confetti-noise failure mode can be seen and demoed in Flame.

Layers (1920x1080, float32, scanline ZIP — same conventions as render_aov_exr.py):
  R/G/B/A       — a dim checker beauty for context
  velocity.X/Y  — screen-space motion vectors in PIXELS/frame:
                    * background: uniform pan (+6, +2)  -> one flat hue
                    * left disc:  rotation (vortex)     -> full hue wheel
                    * right disc: zoom (radial)         -> radial rainbow
                    * GARBAGE: ~1.2% random pixels + a few 8x8 blocks with random
                      +/-40 px vectors -> confetti noise in the visualizer

Wire velocity.X/Y into Front 1 (X->red, Y->green, Raw/Data, 32f) of
`motion_vector_visualize`. The clean zones read as flat colour / wheel / radial
rainbow; the injected garbage sparkles as confetti — that sparkle is what a broken
renderer MV pass looks like, and the reason to QC before a retime/warp consumes it.
Deterministic (seeded) so the file is reproducible.
"""
import os
import numpy as np
import OpenEXR

W, H = 1920, 1080
OUT_DIR = os.path.dirname(os.path.abspath(__file__))
rng = np.random.default_rng(20260728)

yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)

# ---------------------------------------------------------------- beauty (context)
checker = ((np.floor(xx / 120) + np.floor(yy / 120)) % 2).astype(np.float32)
beauty = 0.06 + 0.05 * checker
A = np.ones((H, W), np.float32)

# ---------------------------------------------------------------- clean flow field
u = np.full((H, W), 6.0, np.float32)   # background pan, pixels/frame
v = np.full((H, W), 2.0, np.float32)

def disc(cx, cy, r):
    return (xx - cx) ** 2 + (yy - cy) ** 2 < r * r

# left disc: solid-body rotation (vortex) — visualizer shows the full hue wheel
cx, cy, r = W * 0.28, H * 0.5, 320.0
m = disc(cx, cy, r)
u[m] = (-(yy - cy) * 0.03)[m]
v[m] = ((xx - cx) * 0.03)[m]

# right disc: radial zoom — visualizer shows a radial rainbow
cx, cy, r = W * 0.72, H * 0.5, 320.0
m = disc(cx, cy, r)
u[m] = ((xx - cx) * 0.03)[m]
v[m] = ((yy - cy) * 0.03)[m]

# ---------------------------------------------------------------- inject garbage
# 1) scattered corrupt pixels (~1.2%) — the classic confetti
n_bad = int(W * H * 0.012)
bad = rng.choice(W * H, n_bad, replace=False)
u.ravel()[bad] = rng.uniform(-40, 40, n_bad).astype(np.float32)
v.ravel()[bad] = rng.uniform(-40, 40, n_bad).astype(np.float32)

# 2) a few corrupt 8x8 blocks — bad tiles read as confetti patches
for _ in range(24):
    bx = rng.integers(0, W - 8)
    by = rng.integers(0, H - 8)
    u[by:by + 8, bx:bx + 8] = rng.uniform(-40, 40, (8, 8)).astype(np.float32)
    v[by:by + 8, bx:bx + 8] = rng.uniform(-40, 40, (8, 8)).astype(np.float32)

# ---------------------------------------------------------------- write EXR
def ch(x):
    return np.ascontiguousarray(x.astype(np.float32))

channels = {
    "R": ch(beauty), "G": ch(beauty), "B": ch(beauty), "A": ch(A),
    "velocity.X": ch(u), "velocity.Y": ch(v),
}
header = {
    "compression": OpenEXR.ZIP_COMPRESSION,
    "type": OpenEXR.scanlineimage,
}
OpenEXR.File(header, channels).write(f"{OUT_DIR}/mv_garbage_demo.exr")
print(f"wrote {OUT_DIR}/mv_garbage_demo.exr "
      f"({n_bad} confetti pixels + 24 corrupt 8x8 blocks)")
