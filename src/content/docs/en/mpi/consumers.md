---
title: MPI consumers and formulas
---

These associations use receiver branches in client 2.63.0.50 and scripts from Datamine 2.63.0.47. Field numbers refer to mask bits in the [type catalog](../catalog/). Descriptive labels do not guarantee original member names. Only the listed paths are covered. Verify historical layouts separately.

### Script consumers

- F159 and F15E reach interop.updateShellHitDamageEventCounts in shipstate.nut. Its arguments are hits, critical hits, armor blocks, penetrations and crew killed, in that order. The first four count event sets. The last is a separate accumulator. Updates must pass the tracked-unit filter. With 7 crew killed and F15E #2=3, the new displayed count is 10.
- misloadingstate.nut subscribes to the event from B0B7. Refreshing the slot bars is one downstream effect and does not identify individual fields as slots.

## B03D · Score and reward notification

The first five score consumer arguments are #1 et, #2 messageType, #3 XP, #4 WP and #5 delay. Widths are 8, 8, 32, 32 and 32 bits. The delay unit and et enum remain open.

## B067 · Reflection variable selection

#1 (16 bits) looks up a reflection object. #2 (8 bits) selects a variable. Ordinary values advance #2 links from the head and OR the selected node flags with 1. Values 0xFE and 0xFF take separate paths.

## B083 · Flight-model desynchronization statistics

#1 processed=N, #2 unmatched=U, #3 untestable=T, #4 small=S, #5 large=L, #6 duplicates=D are 32-bit counts. This branch requires N=50 and each of U,T,S,L ≤ N. Ratios are U×0.02, T×0.02, S/(N−U−T), L/(N−U−T), D/(N−U). N−U−T uses unsigned 32-bit subtraction. A zero denominator gives zero. One producer writes 0x46 to #7. Its meaning is unresolved.

## B0B7 · Host player ES update

The local player update path publishes on_update_es_from_host. The script invalidates the crews list, reinitializes slot bars and broadcasts UpdateEsFromHost. Inner field meanings remain open.

## B10B · Session kick reason and message

#1 message supplies text, with an empty fallback for a null pointer. #2 kickReason is an 8-bit reason code. Its enum is unresolved.

## D005 · Infantry target assignment

#1 i is a 32-bit member index checked as unsigned i < count. The target reference encoded by #2 (16 bits) is resolved and copied to two target slots. #3 is a companion 32-bit value of unknown unit.

## D178 · Flight-model fuel stream

The fuel reader checks the inner stream for unread bits. Fuel units remain open.

## F030 · Unit respawn

The respawn diagnostic consumes #8 spawnBase, #9 spawnArea and #2 position in that order. The first two use 32 bits each and the position has three 32-bit components. Width alone cannot identify the remaining fields.

## F05E · Server quit notice

The receiver uses the SERVER_QUIT notification.

## F09D · Local player modification update

The local branch invokes a modification update.

## F09F · Gun belt reload completed

Sign-extend #1 triggerNo and #2 gunNo from 16 bits. Require 0 ≤ triggerNo < group count and 0 ≤ gunNo < guns in that group. A matching gun takes #3 beltRounds (32 bits) by assignment. This is the post-reload belt count. Do not add it or treat it as total vehicle ammunition.

## F0C1 · Local player ammunition initialization

The local branch enters economy ammunition initialization.

## F0E8 · Ground-model transform update

The ground model receives #4 as a 384-bit transform. Matrix ordering and axes remain open.

## F13A · Ground-model damage notification index and ratio

Mask 0x0C. Sign-extend #2 index from 16 bits and require 0 ≤ index < count before looking up the part code for the notification. This producer takes a u16 x and computes t = float32(x × float32(1/65535)), with full scale set to 1. #3 q = trunc(float32(clamp(t,0,1) × 255)). The receiver uses ratio = float32(q / 255) and a zero flag. For x=32768, q=127. F104 and F118 reach the same damage notification function without this ratio. Remaining health is unproven.

## F158 · Mission support unit respawn

#2 is a 32-bit match value. The local value must be nonzero and equal #2, with a separate time gate. #1 is a boolean passed to the respawn call. Logged cost and score do not establish payload fields.

## F159 · Ship hit and armor-block event

After unit and receiver checks, #2 eventKey (32 bits) participates in deduplication of hits and armor blocks. blocked is the cardinality of the block set. This HUD path leaves #1 and #3 unresolved.

## F15E · Ship critical event and crew loss delta

#1 eventKey (32 bits) enters hit and critical classification with deduplication and handling of existing penetration events. After the unit filter, #2 crewKilledDelta (32 bits) independently applies crewKilled ← crewKilled + #2. Event deduplication does not guard this addition. #1 is not a hit count.
