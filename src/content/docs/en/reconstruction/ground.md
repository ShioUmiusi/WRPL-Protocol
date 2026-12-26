---
title: F073/F074 ground-sync records and position reconstruction
---

Type 4 payloads with the four-byte prefix `02 58 73 F0` or `02 58 74 F0` are handled as F073 and F074 ground-sync records. Both tags use the same bitstream reader. This decoder selects payloads of at least eight bytes. This page separates rules that can be reproduced directly from bytes from fields that are only consumed structurally and whose meaning remains open.

## Reproducibility scope

| Level | Reproducible content | Limit |
| --- | --- | --- |
| Bitstream | Signature, varints, unit header, history patch, position formulas, branch widths and alignment | Requires the exact bit order and float32 rounding shown here |
| Structural | `recHead`, `bodyFlag`, `tbyte`, `t1`, `t2`, `ammo` and the post-position payload | Fields are read or retained, but their physical meaning is not established |
| Open | Uncompressed body, seeker bits and tail payload | The decoder rejects uncompressed bodies, skips a bit-counted seeker area and does not interpret the tail |

## Decoder guards

The numeric limits below are implementation guards or consistency checks. They are not protocol maxima unless a field width independently establishes the bound.

| Guard | Decoder behavior | Classification |
| --- | --- | --- |
| Varint length | Reject a varint that continues beyond ten groups | Parser guard |
| Outer body length | Require `1 <= ceil(bodyBits / 8) <= 1048576` and enough bytes in the packet | `1048576` is a parser guard, not a protocol maximum |
| UID range | Require `lower < upper <= 2048` | Decoder validation guard, not an established protocol maximum |
| Packed delta size | Require `1 <= size <= 16384` and enough bytes in the body | `16384` is a parser guard, not a protocol maximum |
| RLE output | Require a final byte of `111` or `222`, reject overflow and cap output at 65536 bytes | Accepted sentinel values and the `65536` cap are decoder checks, not protocol maxima |
| History reference | Require `pnd < 32`, a populated base slot and a matching tag | Consistency checks |
| Compression flag | Require `compressed == 1` | Unsupported branch in this decoder |
| Seeker bit count | Require `seeker <= 1048576` and enough bits in the packet | `1048576` is a parser guard, not a protocol maximum |
| Stream bounds | Reject any read or skip beyond the packet or nested body | Container bounds |
| Position validity | Emit a sample only when `x`, `y` and `z` are finite; playback also discards components whose magnitude exceeds `1000000` | Validation filters, not protocol limits |

## Packet and unit framing

Start a bit reader after the four-byte prefix. Bits are consumed most-significant first. Read `bodyBits` as a ULEB128 varint with seven payload bits per byte, least-significant group first, and the high bit as continuation. This decoder stops a varint after ten groups. Align to the next byte, then read `ceil(bodyBits / 8)` bytes as a nested bitstream. This decoder guards the byte length with `1..1048576` and requires the bytes to fit the packet. The `1048576` cap is a parser guard, not a protocol maximum. Only the first `bodyBits` bits are nested content. The unused low bits of the final byte can be nonzero and must not be read as fields or payload.

The nested stream begins with four little-endian scalars.

| Field | Width |
| --- | --- |
| `lower` | u16 |
| `upper` | u16 |
| `syncTime` | u32 |
| `reliability` | u16 |

This decoder requires `lower < upper <= 2048`. The `2048` bound is a decoder validation guard, not an established protocol maximum. For each UID from `lower` through `upper - 1`, read the following fields in order.

1. `hasUnit` (1 bit). If zero, continue with the next UID.
2. `opaque1` (1 bit), `hasExtra` (1 bit), and `extra4` (4 bits) only when `hasExtra` is one.
3. `val2` (1 bit) and `val3` (1 bit). If both are one, skip the rest of this unit.
4. `opaque2` (1 bit), `hasDir` (1 bit), `turretCount` (u8) and `compressed` (1 bit). This decoder requires `compressed` to be one. That is an unsupported-branch guard, not proof that a zero flag is invalid.
5. `full` (1 bit), `pnd` (5 bits), `npn` (13 bits, low eight bits first), `size` as a varint, byte alignment, then `size` packed bytes. This decoder guards `1 <= size <= 16384` and enough bytes remaining. The `16384` cap is a parser guard, not a protocol maximum.

## History patch and position differencing

Each UID owns a 32-slot history. A slot stores a sequence tag and a reconstructed body. Sequence numbers are reduced modulo 32 for the slot and masked with `0x1fff` for the tag.

```text
if full == 1:
    body = packed
else:
    require pnd < 32
    baseNo = (npn - pnd) >>> 0
    require history[baseNo % 32].tag == (baseNo & 0x1fff)
    body = xorZeroExtended(history[baseNo % 32].body, rle0ki(packed))
history[npn % 32] = { tag: npn & 0x1fff, body: body }
```

`xorZeroExtended` XORs the common prefix and copies the unmatched tail from the longer operand. The patch is first expanded by `rle0ki`. This decoder accepts final bytes `111` or `222`. Earlier bytes are visited low nibble first, then high nibble. When the final byte is `111`, only the low nibble of the preceding byte is used. Each nibble supplies `val0 = bits 0..1` and `val1 = bits 2..3`.

The state `code` persists across nibbles and starts at `-1`. If `code != 4`, set `code = val0`. Then apply one case.

| `code` | Output and next state |
| --- | --- |
| `0` | Emit `val1 + 3` zero symbols |
| `3` | Emit `val1 + 7` zero symbols |
| `1` | Set `code = 4` and `sup = val1`, emit one symbol equal to `val1` |
| `2` | Emit one symbol equal to `val1` |
| `4` | Reset `code = -1`, emit two symbols `val0, val1`, or 39 zero symbols when `sup == 0` and both symbols are zero |

Symbols are two bits wide and are packed into output bytes from the least-significant bit upward. This decoder caps output at 65536 bytes. The cap is a parser guard, not a protocol maximum.

## Record body and coordinates

Read `recHead` as a byte, then read `hasPosition`. Only when `hasPosition` is one, consume the orientation area before the position.

| Condition | Bits consumed before position |
| --- | --- |
| `hasDir == 0` | Skip 48 bits |
| `hasDir == 1` | Skip 128 bits, read `histFlag`, then skip 672 more bits when `histFlag == 1` |

Still within the `hasPosition == 1` branch, read `bodyFlag` and `posFull`. If `posFull` is one, read three little-endian float32 values `x, y, z`. Otherwise read two little-endian u32 values `tv1` and `tv2` and unpack them with float32 rounding at each `fround` call.

```text
clamp(v) = min(1, max(-1, v))
x = clamp(fround(tv1 >>> 10) * fround(4.7683727e-7) - 1) * 36000
y = fround(((tv1 & 0x3ff) << 10) | (tv2 >>> 22)) * fround(0.007629402) - 100
z = clamp(fround(tv2 & 0x3fffff) * fround(4.7683727e-7) - 1) * 36000
```

The sample tuple is `(packet.ms * 256, x, z, y)`. When `hasPosition` is zero, emit no position sample. Only finite decoded coordinates produce a sample; playback additionally rejects components with magnitude above `1000000`. These are validation filters, not protocol limits. After the record header and any position fields have been consumed, align to the next byte. This alignment also applies when `hasPosition` is zero. All remaining bytes are retained as an opaque payload. `recHead` and, when present, `bodyFlag` are read without assigning them a meaning.

## Turret and sensor branches

After retaining the body payload, return to the nested unit stream and continue.

1. Read `hasPoint4`. If it is one, skip 128 bits.
2. Read `hasTurretData`. If it is one, repeat `turretCount` times. Each entry starts with `hasData`. A zero skips that entry. Otherwise read `tbyte` (u8), `t1` (u32 little-endian), `t2` (u32 little-endian), `ammo` (u8), then skip `ammo * 16` bits.
3. Read `hasSensor`. If it is one, read `hasSeeker`. When `hasSeeker` is also one, read `seeker` as a little-endian u32, guard `seeker <= 1048576`, and skip that many bits. The `1048576` bound is a parser guard, not a protocol maximum. The skipped bits must also fit the packet.
4. Align to the next byte and continue with the next UID.

`turretCount` is read in the unit header, while `hasTurretData` and each `hasData` are separate gates. The decoder uses `ammo` as a count of 16-bit words. The meanings of `tbyte`, `t1`, `t2`, `hasPoint4` and the seeker bits are not established.

## Counterexamples and limits

- A record with `hasPosition == 0` can still have `turretCount == 1` and a non-empty payload. Ground sync is not a position-only stream, and such a record must not create a point.
- A positive `turretCount` does not imply `hasTurretData == 1`. Even when the outer gate is open, an entry can have `hasData == 0`. Both gates must be read before any turret fields.
- F073 and F074 can coexist in one replay, and F073 can occur alone. No F074-only match appeared in the checked set. That absence is an observation about that set and does not establish a protocol rule. The tag alone cannot identify an origin or a replacement relationship.
- The two turret u32 fields can be nonzero, and `ammo` is not fixed to one. Treating these fields as reserved zeros or assuming one 16-bit word per entry loses data.
- The aligned payload after a position can contain nonzero, varying bytes. It cannot be discarded as zero padding. The same caution applies to the non-empty payload of a no-position record.
- Missing standalone messages do not prove that source material is missing. The tail and several structural fields remain undecoded.
