---
title: 3 · Chat and system messages
---

Start at the first bit after the [frame header](../../frames/). Read the following fields without adding padding.

| Order | Encoding | Chat path |
| ---: | --- | --- |
| 1 | Length + bytes | Sender name |
| 2 | Length + bytes | Message text |
| 3 | u8 | Control byte |
| 4–5 | 1 bit each | Two independent flags |
| 6 | Length + bytes | Third string |

Type 3 string lengths count bytes. Read seven-bit groups least significant first, with the high bit marking continuation. Length 128 encodes as `80 01`. Start the third string immediately after the two flags without realigning.

Each length uses one to three bytes. Count the string bytes without a trailing NUL.
