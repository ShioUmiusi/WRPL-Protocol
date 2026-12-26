---
title: Version differences and snapshot decoding
---

## Container and event dispatch in 101431

Read the little-endian version at file offset `+4`. The settings size S is at `+748`, the Zstandard frame starts at `1234 + S`, and the u32 at `+684` locates the results. See [file layout](../wire/).

| Version | Raw header | Dispatch condition |
| --- | --- | --- |
| 101404, 101421 | `0x82` | Nested script event |
| 101404, 101421 | `0x88` | Candidate 14-byte tank repair layout |
| 101431 | `0x88` | Verify nested bit length, little-endian event ID and final field boundary |

Verified events in 101431 include proximity visuals `0xB99F9703`, overheating `0xC3125684`, fire `0x589C510A` and extinguishing `0xCC8B46CA`. Remove message compression before bounding the nested stream. Preserve unknown headers and check other classes individually.

## Periodic MPI sequence

In 101431, consecutive packets at a shared timestamp follow the order `D136 → F13B → D137` at roughly 60-second intervals. Read each object reference and opcode independently. Offsets begin after the opcode.

| Opcode | Decode in order |
| --- | --- |
| D136 | One prefix byte (observed value 1), ULEB128 compressed bytes C, ULEB128 decoded bytes U, C bytes of Zstandard data |
| F13B | ULEB128 valid bit count N, then `ceil(N / 8)` bytes. Consume only the first N bits |
| D137 | Read C and U from offset zero, followed by C bytes of Zstandard data |

Check that C equals the remaining byte count, the frame starts with `28 B5 2F FD`, and decoding produces exactly U bytes. Bound the output size before decompression. Decode D136 as a [reflection batch](../framing/). The D137 body and the relationship remain open. See the [MPI index](../reference/mpi-index/).

## Compare headers by recipient

Candidate matches use the live recipient template and decoded length including the header. Verify fields before assigning semantics.

| Recipient | Bytes | 101404 | 101421 | 101431 |
|---|---:|---|---|---|
| tank | 2 | 0x84 | 0x84 | 0x8E |
| tank | 7 | 0xA0 | 0xA6 | 0xB2 |
| tank | 9 | 0xAA | 0xAC | 0xB8 |
| tank | 14 | 0x88 | 0x88 | 0x90 |
| tank | 33 | 0x8E | 0x8E | 0x96 |
| msg_sink | 34–35 | 0xA6 | 0xAA | 0xB4 |
| bomb | 125 | — | 0x14 | 0x14 |
| bomb | 78 | — | 0x30 | 0x36 |
