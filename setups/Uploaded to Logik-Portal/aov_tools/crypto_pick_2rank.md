# crypto_pick_2rank

**What it does:** Extracts a matte for one object from one Cryptomatte layer (2 ranks); the id hash is typed as four decimal bytes `idByte1-4`.

**Use case:** Pull a Cryptomatte selection on simpler/harder edges.

**Inputs:** Front 1 + Matte 1 (one crypto layer)

**Expects:** raw / data (no colour management)

**Variables:** `idByte1` (0.0), `idByte2` (0.0), `idByte3` (0.0), `idByte4` (0.0), `tol` (1e-05)

## Node dependencies
**Pipeline:** crypto value (Front 1) + crypto coverage (Matte 1) → **this node**

Needs **Cryptomatte rank layers** extracted upstream (a Cryptomatte/Channel node): the rank's value on Front 1, its coverage on Matte 1. It picks the object hash `id` from those ranks — no extracted ranks, no matte.

See `documentation/node_dependencies.md` for the full wiring guide.

## Notes

Extracts a coverage **matte for one object** from a single Cryptomatte layer (2 ranks), by
matching its id hash. The no-roto way to pull any object the renderer tagged.

### Setup (important)
- **Shuffle the crypto layer** so Front 1 = `(hash0, coverage0, hash1)` and Matte 1 =
  `coverage1`. The expression reads those exact slots.
- **The id is entered as four bytes.** Take the object's 8-hex-digit hash from the
  Cryptomatte **manifest** (the metadata list of name→hash, e.g. `c5b51ede`), split it
  into its four hex pairs, and type each pair as DECIMAL 0–255: `idByte1` = `c5` = 197,
  `idByte2` = `b5` = 181, `idByte3` = `1e` = 30, `idByte4` = `de` = 222. A formula
  rebuilds the exact float32 id from the bytes (`uintBitsToFloat`), bit-for-bit.
  (Why bytes: Flame's variable fields hard-clamp typed values to ±5000, and raw float32
  ids run to ±1e38 — they can't be typed directly.) `tol` = relative match tolerance
  (leave tiny).
- **The crypto pass MUST be read raw** — no resize, no filtering, no colour management.
  Cryptomatte stores object hashes *as pixel values*; any resample or grade corrupts them and
  the matte falls apart. This is the #1 cause of a broken crypto pull.

### Practical notes
- 2 ranks is enough for solid objects; switch to **`crypto_pick_4rank`** when edges fringe
  (hair, motion blur, semi-transparency need more coverage ranks).
- Feed the result into `id_isolate` (or any matte input) to grade that object.
