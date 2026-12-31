---
title: Seeker state
---

[Type 2 · FM](../) / First group, steps 15–16

After the target block comes the separate optional item in step 15: one guard bit, followed by two `u16()` values when the guard is one. Step 16 then reads the seeker block. The 32-bit content in step 15 is outside the seeker length word.

For build `2.63.0.50`, the paired writer and readback path establish an optional seeker block. Its first bit is a guard derived from the slot array: one when at least one slot entry is non-empty, zero when all slots are empty. A zero guard ends the block. A one guard is followed by a 32-bit unsigned bit length for the complete slot payload. The length excludes the guard bit and the length word itself.

Each slot begins with one presence bit. An empty slot consumes only that bit. A present slot then contains a 32-bit word followed by a variable-length state body written through the carried object's virtual method. The body width and interpretation depend on that object. No slot count is written inside the payload, and there is no fixed per-slot wire size or alignment between slots. Readers that skip the block use the enclosing bit length to find the payload end.

## Candidate key and category

Count from the presence bit of an occupied slot. In this build `[1,33)` holds a little-endian key matched against the slot’s candidate table. Its identifier namespace is open. `[33,41)` holds the guidance category registration index. In checked 101404 and 101421 records, three zero bytes in the middle make the 1+4 and 4+1 splits numerically indistinguishable.

`0 optical`, `1 opticalFlow`, `2 laser`, `3 radar`, `4 sonar`, `5 sns`, `6 saclos`, `7 mclos`

## OpticalGuidanceLock

One category can have multiple object layouts. For `OpticalGuidanceLock`, `[41,49)` is a signed state byte. Read an extra u32 only for `0x21`, followed by one unconditional u32. State `0x31` takes just the unconditional word. Next come one bit, a presence bit gating a u8 (default `0xFF`), a presence bit gating a substate, a nested object and a final bit. When the object layout is unknown, skip to the enclosing block end using its bit length.

Once the block ends, resume at the next [UID entry](../#first-group-record-order).
