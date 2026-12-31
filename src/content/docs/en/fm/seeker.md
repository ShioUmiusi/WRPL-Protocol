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

## Occupied slots by category

These layouts follow the FM slot methods in build 2.63.0.50. Start at the presence bit. An occupied slot consumes 41 bits for presence, key and tag (1 + 32 + 8). The body column starts at bit 41. Totals include the 41 bits. An empty slot consumes one bit. All widths are in bits, with no alignment between fields.

| ID | Category | Read order after the tag | Occupied slot length |
| ---: | --- | --- | --- |
| 0 | optical | State, conditional word, fixed word, flag, optional byte, shared substate, optical object, final bit | Variable |
| 1 | opticalFlow | State, conditional word, fixed word, shared substate, vector block, 96 bits | At least 467 on the raw FM path |
| 2 | laser | State, conditional word, fixed word, shared substate, vector block | At least 371 on the raw FM path |
| 3 | radar | State, fixed word, shared substate, radar object, final bit | Variable |
| 4 | sonar | 1, 32, 32, 96, 32, 96, 128, 32, 32 | 522 |
| 5 | sns | 8, 32, 96, 96, 8 | 281 |
| 6 | saclos | One byte | 49 |
| 7 | mclos | Compression bit, then 96 bits or three i16 values | 138 or 90 |

## State and conditional word

Categories 0–3 read a signed state byte at `[41,49)`. Both words are 32 bits wide. Only categories 0–2 with state exactly `0x21` read the conditional word before the fixed word. State `0x31` and the radar branch go directly to the fixed word. Preserve the low bits when testing the state.

### Using the timestamp in 0x21

In client 2.63.0.50, optical, optical-flow and laser slots store a float32 timestamp in seconds on entry to this state. Compute elapsed time with `GuidancePosition.time` on the same clock. This example uses the setting in Datamine 2.63.0.47 `gameplay.blkx`.

```js
const elapsed = Math.fround(Math.fround(time) - Math.fround(savedTime))
const timedOut = elapsed > Math.fround(0.5) // postArretTimeOut
```

For a saved time of 12 seconds, 12.5 seconds still fails the timeout test and 12.625 seconds passes it. Other state conditions also apply. Decode the conditional word using the state byte alone. The threshold occupies no replay bits.

### Separate optical acquisition check

An optical branch also tests `t > float32(base + extra)`. The internal acquisition baseline has no established mapping to the conditional word above. In `gameparams.blkx`, the `difficulty_settings.opticalAgmArcadeControl.on` preset sets `agmOpticalGuidanceExtraAcquisitionTime` to 10 seconds and disables `agmOpticalSeekerTrackSurfaceAsTarget`. Missing keys on this load path fall back to zero seconds and enabled, respectively. Apply preset values only when the active preset is known.

## Shared substate

Read one bit. Zero ends the substate after one bit. Otherwise read a second bit. Zero here ends it after two bits. For one, read three 96-bit blocks, then a bit gating an optional u8. The total including flags is 291 or 299 bits. The three blocks account for 288 bits. Their physical meaning needs separate evidence.

## OpticalGuidanceLock

After the fixed word read one bit, then a presence bit gating a u8 (default `0xFF`). Next come the shared substate, a nested optical object and a final bit. Radar has a separate nested object. If an object layout is unknown, use the enclosing bit length to skip to the end of the entire seeker block. Individual slots have no length field.

## Vector block and compression bit

For optical flow and laser, read a bit. Zero introduces 64, 96, 96 and 32 bits in order. One introduces eight 16-bit values followed by another 16-bit value. Optical flow adds a final 96 bits. MCLOS has its own bit selecting 96 bits for zero or three i16 values for one. The FM slot writer in this build passes zero to select raw widths.

For example, a laser slot with state `0x21`, the first substate bit clear and raw vector widths consumes `41 + 8 + 32 + 32 + 1 + 1 + 64 + 96 + 96 + 32 = 403` bits. Check the remaining payload length before each read.

## Nested radar object

Read a mode bit. Zero selects 64, 96 and 96 bits in order, with subsequent scalars 32 bits wide. One selects eight i16 values, with subsequent scalars 16 bits wide. Read one scalar, two booleans, two scalars, one boolean and two scalars. Next read one ZigZag variable integer and two unsigned variable integers. When the last integer is `0xFFFFFFFF`, the object ends. Otherwise read one more scalar. Read the final outer bit after the object.

## MCLOS component quantization

The compressed path encodes each axis as `trunc(float32(clamp(x, −1, 1) × 32767))`. For example, 0.5 encodes as 16383.
