---
title: Weapon fire and explosion events
---

## Reading the associations

Message names and co-occurrence describe protocol structure. A short time difference or equal timestamp does not establish a physical cause, damage attribution, or the visual effect shown by a client. Equal-timestamp packets retain packet order. Correlate events on the same replay, entity lifetime, and recipient reference before comparing their times.

## Single-shot chain precursors

`F0A0` is commonly followed by `F0B1` for the same entity within a short interval, with `F0A0` usually earlier. This supports treating `F0A0` as a candidate precursor in a single-shot chain. The pair is neither one-to-one nor strictly ordered: repeated and closely packed records occur, and `F0B1` can precede `F0A0`. Some `F0A0` records have no nearby `F0B1`. Do not count either message directly as shots fired. The 32-bit value in `F0A0` is not a demonstrated key into the same-entity `F01B` or `F01C` weapon-group states.

`F01A` carries a 32-bit value and a signed 32-bit value, with `-1` observed as a sentinel in the small subset available. Some instances precede a same-entity `F0B1` shortly afterward, but other instances have no such follower. Its layout and sentinel are better supported than any complete firing or reliability semantics.

## F126 on two ground air-defense vehicles

This section is limited to the checked `101421` layout: a nine-byte parameter area with size-table offset `8`, mask `0x06`, and field widths `1,32` for fields 1 and 2. The one-bit flag is followed immediately by the 32-bit value in the bit stream, without alignment between them. Recipient references use dynamic entity identifiers. The nonconstant timing below is limited to M192 and 9A310. The other recipients observed here remained at flag `0`, so they cannot extend this result.

Two observations must be kept separate. A **zero state** begins at a `flag=0` event and lasts until the same entity's next `flag=1` event takes effect, or through the end of the replay when no return is observed. No state is extrapolated before the first F126 event. A **falling edge** is the adjacent-event transition from `1` to `0`; it is a point in packet order, while the zero state is an interval. Preserve packet order when events share a timestamp.

For M192 and 9A310, missile construction events from the vehicle occur while that same entity is in the zero state. Many launches shortly follow a fresh falling edge, but other launches occur inside a zero state that was already active and have no new edge. The zero state can persist for a long time after a launch and need not return to `1` before the replay ends.

The zero state is therefore an observed accompaniment of launches in these two types, not evidence of causation. It is insufficient to identify a launch: zero intervals occur without launches, and vehicles whose flag is never observed as `1` also launch. A falling edge is neither necessary for every launch nor sufficient to indicate one: launches can occur inside an existing zero interval, while edges commonly occur without a following launch. Random circular shifts of launch times within each entity's lifetime still land in the zero state at a nonzero rate because zero occupies a substantial part of the lifetime. The actual launch times concentrate more strongly than those shifted controls, but neither the elevated coincidence nor the baseline distinguishes each launch or establishes the cause. For vehicles whose flag is never observed as `1`, a random time already falls in the zero state at a high rate, so a launch during that state carries no discriminating information.

Do not treat F126 as a universal launch marker, weapon-selection state, or lock state. No independent weapon-selection message in this corpus identifies the chosen weapon or target.

## Explosion records

`F0E6` and `F133` have a strict same-timestamp association. The match requires the same replay, the same live recipient entity reference at the event, and the same millisecond. Every observed `F0E6` has at least one `F133` on that entity at exactly the same timestamp. This is not a one-to-one correspondence: some `F0E6` records have multiple strict same-timestamp `F133` neighbours, while many `F133` records have no `F0E6` at exactly that timestamp. Nearby `F133` records at a different millisecond are excluded from the strict association even when the interval is short. `F0E6` is therefore a type-restricted associated subset, not a synonym for `F133`.

`F0E6` has verified width `96,96`: two vectors, each readable as three finite, nonzero little-endian binary32 values. The first has large world-coordinate-like magnitudes and the second has smaller signed components, so they remain candidates for an event position and an impulse or velocity change. They are not confirmed as those physical quantities. The comparison with an entity's construction-time transform is not an event-time position measurement and neither establishes nor rules out a blast-point coordinate. `F133` has verified widths `48,1,1,32`; its last 32-bit field is zero throughout the checked material. It is neither a lone 48-bit field nor a three-float coordinate field, and none of these records proves a velocity change or that the `F0E6` vectors are applied as an impulse.

`D01F` and `D08E` are spatial effect records. `D01F` carries three float32 components, a float32-like scale, and a 32-bit effect code. `D08E` carries an effect code, three float32 position candidates, a float32-like scale, and a second three-float32 direction candidate. Its direction is either exactly zero or unit length, with distinct behavior by effect-code family. Both messages can describe the same timestamp and position, but they are not interchangeable: same-timestamp records also occur at different positions or with different codes. Their bytes support a spatial effect layout; they do not establish which visual effect a client draws or that the record caused damage.

`F016` and `F017` each expose only a 32-bit value observed as the integer `2`. This constant does not provide coordinates, identify an effect code, or justify naming either message smoke or fire. `F0FF` is likewise only a constant in the available ship records. `F0F6` has two one-bit fields observed only as `(1,1)`. These observations do not establish any of those messages as an explosion event.

## References and lifecycle boundaries

`F015` has verified widths `32,48`. Its 48-bit value is either the all-ones sentinel or a non-sentinel candidate reference. The leading 48 bits of `F133` are a composite key, not a single opaque identifier: little-endian `u16 shortId` followed by `u32 weaponKey`, with the composite value equal to `shortId | (weaponKey << 16)`. Compare the full 48-bit value; equality of the low 16 bits alone is insufficient.

A strict `F015`/`F133` candidate match requires the same replay, equal raw recipient-reference bytes, and bitwise equality of the full composite value. Under that criterion some non-sentinel `F015` records resolve to `F133`, including same-millisecond cases, but others have no matching `F133`. Some matches are delayed beyond a one-second window. A short-window match alone therefore misses valid key matches, while an untimed key match does not establish simultaneity. The short identifier is reused for multiple weapon keys within a replay, including under the same raw recipient reference, so matching only `shortId` over-associates records.

Even the full composite value is not a globally unique identifier. It can repeat within a replay and across recipient references, and one `F015` can meet repeated `F133` records carrying the same key at the same timestamp. Such repetition is compatible with duplicate notifications, multiple recipients, or key reuse; the fields do not distinguish these cases. Raw recipient-reference equality is also not proof of one entity lifetime. Full-key equality supports co-reference to the same protocol composite label, not identity of one physical projectile or a common physical explosion. `F015` is not a general explosion identifier, `F018` is not independently an explosion, shot, or weapon event, and none of these matches establishes damage causality. `F015` non-sentinel records can also be adjacent to same-entity `F018` and `F04B` notifications, without making those messages synonyms.

`F04B` and `F050` have empty bodies and can resolve to live entities. `F04B` often shares a timestamp with a same-entity `F058` kill notification, but many instances do not. Neither message is equivalent to `F058`, ECS destruction, clearing `ownedByPlr`, a bailout, or an exit. `F050` frequently accompanies `F04B` on the same entity without establishing a separate outcome. Reused entity identifiers must be separated by lifetime and resolved at the event timestamp.

Other coincident messages, including `F0E9`, `F0AB`, or generic ECS updates, do not by themselves supply a confirmed weapon, projectile, damage, or impulse meaning. Preserve unknown fields and terms as unknown.
