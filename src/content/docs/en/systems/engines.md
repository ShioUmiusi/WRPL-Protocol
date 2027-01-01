---
title: Engines and RPM telemetry
---

## D047 engine RPM slots

`0xD047` is an entity-scoped MPI record. Resolve the entity reference that precedes the identifier to the aircraft ECS entity. The reference identifies the aircraft, not an individual engine or cylinder.

Read the ULEB128 bit length `N` after the ID.

1. Require `N % 16 == 0`. The slot count is `N / 16`.
2. Total bytes equal the prefix length plus `N / 8`. For example, `80 01` introduces 128 bits or eight slots. The legacy one-byte reader covers only whole-slot prefixes below 128.
3. Read little-endian u16 slots in configuration order, including zeros.

`n` matches the number of top-level `EngineN` entries in the referenced aircraft's flight-model configuration. Resolve a slot's limits through `EngineN.Main`, or through `EngineTypeK.Main` when `EngineN.Type` selects a shared engine type. The count describes the allocated propulsion slots. A slot may report zero while another slot is nonzero, and an all-zero array still belongs to an aircraft with the full slot count. Do not count nonzero fields as engines running.

The array ordinal is treated as the configuration order `Engine0` through `EngineN-1`. This is a working positional mapping. The protocol does not add a separate engine serial number or a physical mount identifier inside the array.

## Python reader

The repository includes a dependency-free reader for the slot-array body that starts immediately after the `0xD047` identifier. From `examples/python`, import the decoder:

```python
from d047 import decode_d047_stream

# Synthetic bytes: two slots containing 1337 and 0.
decoded = decode_d047_stream(bytes.fromhex("20 39 05 00 00"))
print(decoded["slot_count"])       # 2
print(decoded["slot_raw_values"])  # (1337, 0)
print(decoded["bit_length"])       # 32
```

Malformed bodies raise `D047DecodeError`. From the repository root, the same synthetic input can be read on the command line:

```text
python examples/python/d047.py "20 39 05 00 00"
```

Run the synthetic tests from `examples/python`:

```text
python -m unittest discover
```

Files: [D047 reader](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/examples/python/d047.py) · [synthetic tests](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/examples/python/test_d047.py).

## Quantity and limits

The stored values are raw unsigned integers. Their scale is consistent with engine revolutions per minute, and the aircraft-level interpretation is supported, but the record carries no unit tag, scale denominator, or conversion rule. A frequency dimension is compatible with the values; hertz, radians per second, and per-second normalized values are not interchangeable with the raw integers.

Treat `RPMMax` as a nominal model value, not a hard packet boundary. Values may exceed it while remaining at or below the configured `RPMMaxAllowed`. Do not reject a value solely for exceeding `RPMMax`, and do not invent an `RPMMaxAllowed` when a model does not provide one. Zero is a valid reading rather than a missing slot or an absent message.

Engine state is not equivalent to airspeed or occupancy. The same referenced aircraft can report zeros while moving and nonzero or high values while nearly stationary. A single snapshot cannot establish shutdown, damage, afterburner state, propeller state, or the number of engines providing thrust. Use repeated records for the same aircraft reference and lifetime when tracking change, and deduplicate identical records at the same timestamp.

## D041 is not established engine telemetry

`0xD041` has a verified 20-byte container layout with a 16-bit field, a one-bit presence flag, and a 96-bit field. The flag is set exactly when the 96-bit field is nonzero. The 96-bit field does not behave like three stable single-precision floats, an attitude vector, or a continuous RPM array, and nonzero payloads can occur during flight while zero payloads also occur during flight. Its producer and meaning remain unknown. Do not decode D041 as engine RPM, throttle, or engine health.
