---
title: Engine slots
---

[Type 2 · FM](../) / First group, step 11

```text
n = byte()
require n <= 0x0F
repeat n
  has = bit()
  byte()
  if has
    u16()
  flag = bit()
  if flag
    byte()
  byte()
  byte()
```

The checked reader's code accepts counts from zero through fifteen and rejects larger values. Counts zero and five through fifteen, and rejection above fifteen, have no observed valid case in the checked corpus and rest only on that reader code path. The count is described as allocated propulsion slots under [engine slots](../../systems/engines/), a mapping not established by this bit-order walk. The per-slot fields are consumed in the order shown, and their individual meanings are not settled by this walk.

For each slot, the two flags and three unconditional bytes cost 26 bits. Add 16 bits when `has` is set and 8 bits when `flag` is set. Read the [sensor count](../sensors/) at the resulting cursor.
