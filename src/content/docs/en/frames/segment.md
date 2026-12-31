---
title: 5 · Next segment
---

Read one little-endian u16 after the [frame header](../../frames/). It identifies the next segment in the replay metadata.

The type 5 writer derives the next segment ID from the current part number `n` as `n + (n & 1) + 1`. An even `n` advances by one and an odd `n` advances by two. The result is odd, matching the segment ID namespace in replay metadata.

For example, part 2 points to 3 (bytes `03 00`) and part 3 points to 5 (`05 00`).
