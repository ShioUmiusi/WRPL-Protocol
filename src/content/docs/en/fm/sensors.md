---
title: Sensor records
---

[Type 2 · FM](../) / First group, step 12

Read a count byte `c`. The checked reader's code accepts zero through four and rejects larger values. Rejection above four has no observed valid case and rests only on that reader code path. Then read `c` sensor records back to back with no alignment between them. When `c` is nonzero, read one extra trailing byte after the last sensor record.

Every sensor record starts with a one-bit `first` value and a status byte `st`. In the paired writer and reader implementations of `2.63.0.50`, `first` is an independent boolean, the high nibble of `st` is `kind`, and the low nibble is `slot`. The writer fills the low nibble from a separate slot field, while the reader branches only on the high nibble. The table below keeps the reader notation `type = st >> 4`. For `kind = 1`, the next bit `A` is a serialization gate derived from optional state fields. This bit alone does not establish tracking or lock.

| `type` | Condition | Remaining reads |
| ---: | --- | --- |
| 1 | Next bit `A = 0` | Return from this sensor immediately. The common tail is absent for this record. |
| 1 | `A = 1` | Read `q = u16()`, `u32()`, three `u16()` values, one `byte()` if `q >= 0x8000`, then `B = bit()` and one `byte()` if `B` is one. Continue to the common tail. |
| 2 | `first = 0` | Return from this sensor immediately. The common tail is absent for this record. |
| 2 | `first = 1` | Read one bit without a branch, `u16()`, 12 bytes, 12 bytes and `u32()`. Continue to the common tail. |
| 3 | `first` | In 101431, return immediately for zero. For one, read a flag and its optional 96 bits, then 96, 128, 32 and 32 bits. Continue to the common tail. |
| 4 | `D = bit()` | Read 96 bits if D is set. In 101431 read a second flag that gates a bit and a 16-bit value. Continue to the common tail. |
| 0 or 5–15 | Any | No type-specific body. Continue to the common tail. No valid checked record has these types, so this row rests only on reader implementation. |

For kind 1, A is zero when the first flag is clear and both signed optional fields are negative. For kind 4 in 101431, encode the final 16-bit value as `trunc(clamp(x,0,10) × 6553.5)`.

## Common tail

For records that reach the common tail, read `C = bit()`. If `C` is zero, the sensor record ends. If `C` is one, read a six-bit count `n`, then `n` values of `u32()`, then six more bits. The final six bits are consumed without a value check.

The writer uses the full byte as the common tail's array count while storing six count bits on the wire. The count therefore needs an upstream bound of 63 for an exact round trip; that bound has not been established at this writer.

On early return, resume at the next record without consuming the common tail. After the list and its conditional byte, read the [byte pairs](../byte-pairs/).

## Track serials, selection and target references

This radar path in client 2.63.0.54 uses three identifiers. The sensor slot comes separately from the low four bits of the status byte.

| Identifier | Producer | Lifetime |
| --- | --- | --- |
| Track serial v14 | On creation the sensor increments `serial = (serial + 1) & 255` and stores it in the record. Radar designations copy that byte | Local and wrapping. Insufficient for entity identity |
| Target reference v15 | Full u32 from the same record, also copied into the contact list | Preserve repeated references and order |
| Selection position | Final six bits of the common tail, zero based. 32 means no valid selection | Can change on list updates. Absent on an empty list |

**Writing.** This producer checks at most 32 records and emits references other than 0xffffffff in order. It preserves i when `0 ≤ i < min(count,32)` and writes 32 otherwise. Filtering does not renumber i. Preserve an out-of-list index as unresolved. Even an in-range lookup only describes the receiver's interpretation if earlier entries were filtered.

**Receiving and updating.** Without a list the reader initializes count to zero and position to 32. The update takes the selected reference, then matches local records by full reference, consuming one incoming occurrence per match. It removes missing records, compacts survivors and appends unmatched entries up to capacity. Newly appended receiver records start with a zero serial here. Selection is rebuilt by reference, so duplicates can be ambiguous. A separate update searches backwards by cached reference when the index is invalid and clears selection on failure. Removal only establishes loss from this sensor list.

**Designation output.** For a valid local selection index, v13 compares the current and selected indices. A negative selection index switches the comparison to the full target reference and the cached reference. Multiple records can share a reference. Validity filters and an eight-entry limit also apply, so the designation table cannot reconstruct the full TWS list.

**Object lookup.** Reject 0xffffffff first. When the upper 16 bits are all ones, the lower 16 index a unit table subject to bounds, presence and state checks. Otherwise use `index = raw >> 10` and `tag = raw & 1023`. The entry must exist and `(metadata >> 8) & 1023` must equal the tag. Component and validity checks follow. Keep unresolved references intact. Scope continuity checks to replay, carrier lifetime, sensor slot, serial and full reference. Revalidate after gaps.

### TWS, selection and lock

Resolve scanPattern and signal independently in the slot configuration. A scan definition with `tws=true` marks TWS mode. Its list may be empty, contain multiple contacts or have no selection. Keep the tail selection and designation v13 separate. A signal with `track=true` marks sensor tracking mode. A single contact alone cannot establish lock. Report a tracked object only with an explicit reference. [Seeker TRACKING](../seeker/) is a separate state.

## Weapon target marking and multiple designations

In the 2.63.0.54 radar path, a local track flag can admit an unselected record to designation output alongside selected records. “Weapon target mark” describes its use. It adds no bit to the contact list. Validity checks, source filters and the eight-entry limit still apply.

- One radar slot path dispatches the designation serial with lockAfterLaunch disabled. With it enabled, projectile initialization dispatches the saved serial. Dispatch visits sensors. The radar implementation compares local serials.
- Zero skips the marking loop. Otherwise mark every matching serial and count already marked records with different serials. If this count is positive and reaches weaponTargetsMax, clear the first of those records with the smallest unsigned serial. Capacity is checked even on a miss. Wraparound breaks chronological ordering.
- weaponTargetsMax defaults to 32. The APG-71 configuration sets 6. The comparison score adds `marked ? weaponTargetPriority : 0`, defaulting to zero. Removing the record discards its flag. Clearing on every selection change or projectile termination has not been established.

[Projectile datalink](../seeker/) has its own channel check. The contact list alone cannot reconstruct every mark.
