#!/usr/bin/env python3
"""Render mv_garbage_sphere_demo.exr — the "invisible garbage" motion-vector QC demo
for `motion_vector_visualize`.

One sphere moving left→right over a still background. The velocity pass contains
scattered garbage that is INVISIBLE when you view the raw pass, but unmistakable in
the visualizer. The trick: the garbage vectors are all NEGATIVE (down-left quadrant)
on a zero-motion background — a monitor shows negative channel values as black,
identical to the still background, so the raw view hides them. The visualizer maps
MAGNITUDE to brightness, so the same pixels light up as confetti.

Layers (1920x1080, float32, scanline ZIP — same conventions as render_aov_exr.py):
  R/G/B/A       — shaded sphere over a dark background (context)
  velocity.X/Y  — pixels/frame: sphere = (+8, 0) (left→right), background = (0, 0),
                  plus ~1% of background pixels and a few 8x8 blocks with random
                  NEGATIVE vectors in (-40, -2)

In Flame: view velocity.X/Y raw -> black background + red-ish sphere, NO visible noise.
Then wire X->red, Y->green into `motion_vector_visualize` Front 1 (Raw/Data, 32f),
gain ~10 -> the sphere reads as one flat hue and the "clean-looking" background
erupts in confetti. That gap between the two views is the whole argument for the tool.
Deterministic (seeded) so the file is reproducible.
"""
import os
import numpy as np
import OpenEXR

W, H = 1920, 1080
OUT_DIR = os.path.dirname(os.path.abspath(__file__))
rng = np.random.default_rng(20260729)

yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)

# ---------------------------------------------------------------- sphere + beauty
cx, cy, r = W * 0.5, H * 0.5, 260.0
d2 = (xx - cx) ** 2 + (yy - cy) ** 2
sphere = d2 < r * r

# fake lambert shading for context: light from upper-left
nz = np.sqrt(np.clip(1.0 - d2 / (r * r), 0.0, 1.0))
nxs = (xx - cx) / r
nys = (yy - cy) / r
lam = np.clip(-0.5 * nxs - 0.5 * nys + 0.7 * nz, 0.0, 1.0)
beauty_r = np.where(sphere, 0.08 + 0.7 * lam, 0.03).astype(np.float32)
beauty_g = np.where(sphere, 0.06 + 0.55 * lam, 0.03).astype(np.float32)
beauty_b = np.where(sphere, 0.05 + 0.4 * lam, 0.035).astype(np.float32)
A = np.ones((H, W), np.float32)

# ---------------------------------------------------------------- velocity
u = np.zeros((H, W), np.float32)
v = np.zeros((H, W), np.float32)
u[sphere] = 8.0                       # left -> right, 8 px/frame

# garbage: NEGATIVE-only vectors on the zero background — black in a raw view
bg = ~sphere
bg_idx = np.flatnonzero(bg.ravel())
n_bad = int(bg_idx.size * 0.01)
bad = rng.choice(bg_idx, n_bad, replace=False)
u.ravel()[bad] = rng.uniform(-40, -2, n_bad).astype(np.float32)
v.ravel()[bad] = rng.uniform(-40, -2, n_bad).astype(np.float32)

blocks = 0
while blocks < 16:                    # corrupt 8x8 tiles, background only
    bx = int(rng.integers(0, W - 8))
    by = int(rng.integers(0, H - 8))
    if sphere[by:by + 8, bx:bx + 8].any():
        continue
    u[by:by + 8, bx:bx + 8] = rng.uniform(-40, -2, (8, 8)).astype(np.float32)
    v[by:by + 8, bx:bx + 8] = rng.uniform(-40, -2, (8, 8)).astype(np.float32)
    blocks += 1

# ---------------------------------------------------------------- write EXR
def ch(x):
    return np.ascontiguousarray(x.astype(np.float32))

channels = {
    "R": ch(beauty_r), "G": ch(beauty_g), "B": ch(beauty_b), "A": ch(A),
    "velocity.X": ch(u), "velocity.Y": ch(v),
}
header = {
    "compression": OpenEXR.ZIP_COMPRESSION,
    "type": OpenEXR.scanlineimage,
}
OpenEXR.File(header, channels).write(f"{OUT_DIR}/mv_garbage_sphere_demo.exr")
print(f"wrote {OUT_DIR}/mv_garbage_sphere_demo.exr "
      f"({n_bad} negative-vector confetti pixels + {blocks} corrupt 8x8 blocks, "
      f"all invisible in a raw view)")
