---
title: Ship flooding and breach reconstruction
---

Resolve the full recipient EID in replay packet order and verify a live `ship` at that point. In the decompressed `0x82` bitstream read little-endian `eventType:u32`, then `unitVersion:u8`. Preserve the version and track the two snapshot types independently within each lifetime. Packet order breaks timestamp ties.

Read a separate compressed integer count for each list using its actual encoded width. Check counts against available bits, require finite floats and verify the exact valid-bit endpoint before replacing the corresponding snapshot.

## Water components

`0x93A6EC2C` · `EventShipWaterNetSync`

The count gives an even number `2N` of little-endian `f32` elements. All x components precede all y components. Derive N for each snapshot and read section i as `(values[i], values[N+i])`. For example, the first pair in `[x0,x1,y0,y1]` is `(x0,y0)`.

## Breaches

`0xBA3383C0` · `EventShipBreachesNetSync`

Read each entire list in sequence, then join by index i. The first count measures vectors and the other two measure scalars.

|Count|Element|Fields for breach i in wire order|
|---|---|---|
|N|4 × f32|Position x, y, z and size|
|3N|i32|From 3i read breach ID, packed part ID and coverage area ID|
|3N|f32|From 3i read remaining repair amount, amount leaked in and depth coefficient|

Compare adjacent snapshots by breach ID within the ship lifetime. Establish a baseline on first observation, update recurring IDs and clear the breach set on three zero counts. Leave gaps unknown. Counting messages overcounts new breaches even when the list is empty.

With one byte per count, valid lengths including the event type are `48 + 64N` bits for water and `64 + 320N` for breaches. Adjust for the actual count widths otherwise.

## Python reader

The dependency-free reader accepts one complete, decompressed naval event valid-bit payload. The payload starts with `eventType:u32` and includes `unitVersion:u8` and every encoded list. From `examples/python`, import the decoder:

```python
import struct
from naval import decode_naval_event

# Synthetic flooding snapshot: two parts, unit version 7.
payload = (
    struct.pack("<IB", 0x93A6EC2C, 7)
    + b"\x04"
    + struct.pack("<4f", 1.5, -2.25, 3.5, 4.0)
)
snapshot = decode_naval_event(payload)
print(snapshot["parts"])       # [[1.5, 3.5], [-2.25, 4.0]]
print(snapshot["valid_bits"])  # 176
```

Malformed payloads raise `NavalDecodeError`, whose `code` identifies the failed structural check. The reader preserves `unitVersion` and reports the exact valid-bit length.

Run the synthetic tests from `examples/python`:

```text
python -m unittest test_naval
```

Files: [naval reader](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/examples/python/naval.py) · [synthetic tests](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/examples/python/test_naval.py).
