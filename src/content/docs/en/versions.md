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
| D136 | One prefix byte (checked value 1; other values remain undetermined), ULEB128 compressed bytes C, ULEB128 decoded bytes U, C bytes of Zstandard data |
| F13B | ULEB128 valid bit count N, then `ceil(N / 8)` bytes. Consume only the first N bits |
| D137 | Read C and U from offset zero, followed by C bytes of Zstandard data |

Check that C equals the remaining byte count, the frame starts with `28 B5 2F FD`, and decoding produces exactly U bytes. Bound the output size before decompression. Decode D136 as a [reflection batch](../framing/). The checked 101431 sequence also follows the [typed unit list and delta history](../mpi/members/#d137) and the [F13B damage snapshot](../mpi/members/#f13b). D137 starts with the unit count. Its trailing slot count is independent. Packet proximity does not establish shared object identity. See the [MPI index](../reference/mpi-index/).

For F13B, only the first N bits are payload. The remaining bits in the final byte are padding and do not carry fields. In checked 101431 records, the same F13B payload occurs with different D137 decompressed lengths and contents, so the F13B payload alone does not determine the D137 length or content. The leading `u16` of D137 is not a monotonically increasing counter: checked records include decreases. The first MSB of D137 is bit 7 of that little-endian `u16`, not an independent flag.

## D137 local periodicity and its limits

The type 3 and 8 weapon entries use **65 bits** each. A u8 count precedes the entries. Including the u16 type, the record spans `24 + 65 × count` bits. This does not imply a 65-byte record stride.

The local 65-byte periodicity applies only to protocol version 101431 after a D137 envelope has passed the checks above and decompressed to exactly U bytes. It describes repetition inside a decompressed body. The checked evidence comes from one replay and covers neither compressed frames nor F13B payloads, other opcodes or other versions. It gives no evidence that a 65-byte record exists.

**Reproducible check.** Within each decompressed body, compare byte values separated by a fixed distance `s`. Search only `s` from 16 through 128 bytes and choose `s` on one temporal half of the messages. Apply that distance unchanged to the other half, then reverse the halves and repeat. Both directions select 65 bytes. A local equality peak appears at the selected distance, while adjacent distances 64 and 66 bytes do not show it. This procedure reproduces the local repeat in the same replay. It does not establish cross-replay generalization or field semantics.

**Whole-message cutting fails.** Checked decompressed lengths leave different trailing fragments modulo 65, and none is divisible by 65. Anchoring a 65-byte grid at each final byte also loses the shared phase. The trailing fragment therefore remains unclassified and cannot be padded into a complete block. The local repeat can coexist with this failure because it concerns matching positions inside a body, while cutting into complete records would require a body made of adjacent full blocks.

**Synthetic counterexample.** A 128-byte buffer containing zero bytes, with four EID-shaped values written only at bits 16, 308, 600 and 892, is reported by an arbitrary-bit pattern scanner as a chain with start 16, gap 292 and length 4, although the buffer contains no records. A fixed-spacing bit pattern is therefore insufficient evidence of records or a record stride, and chain spacing does not decide the D137 layout. The whole-message 65-byte stride is rejected independently by the length residues.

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

## FlightModel differences in 101431 and the second-group boundary

In the current 101431 FlightModel layout, one extra bit is read after the seven-byte tail and before the engine-count byte. That bit was zero in every checked record, and its exact meaning is undetermined; it is not part of the engine count. If the bit is not read, later fields lose alignment, and the resulting failure cannot be used to infer that an entry or second group is absent. Other versions keep their existing layout.

The first group ends when the decoded UID equals `0x7FF`; an explicit UID is masked with `& 0x7FF` before this test. First verify that at least 96 bits remain, then skip 96 bits. If fewer than 96 bits remain, the packet is not treated as a complete second group. After the 96-bit skip, a tail shorter than 16 bits cannot hold even the 16-bit terminator. If fewer than 8 bits remain, there is no second group; 0–7 bits are tail padding. If 8–15 bits remain, the tail is truncated relative to the second-group format: it is not a successfully parsed second group, and whether it is a truncated second group or an unknown tail remains undetermined. Only when at least 16 bits remain are second-group records read until the terminator:

| Part | Width | Meaning |
| --- | ---: | --- |
| ID | 16-bit little-endian | `0x7FFF` terminates the group and has no payload |
| Non-terminal payload | 72 bits | Read after the ID, making each non-terminal record 88 bits |
| Tail padding | 0–7 bits | Remaining bits after the terminator; observed as zero in checked records |

A second-group ID may match a position, `noData`, or `skip` entry in the same packet's first group, or it may match none. A packet may contain multiple records. The second group is not a simple repeat of first-group UIDs, and a first-group parse failure is not evidence that the second group is absent.
