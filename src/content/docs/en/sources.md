---
title: Sources and contributions
---

| Source | Evidence |
| --- | --- |
| [DagorEngine](https://github.com/GaijinEntertainment/DagorEngine) | In daECS/net, readReplicationPacket, deserializeComps and read_component_index describe entity blocks, the component loop and index encoding. |
| [War Thunder Datamine](https://github.com/gszabi99/War-Thunder-Datamine) | Event declarations and handlers in gamecommon. Event pages link to the revision reviewed. |
| [wrpl-acmi](https://github.com/3794432/wrpl-acmi) | projectiles/positions.go provides a reference implementation for weapon position batches. |
| [wrpl-inspector](https://github.com/maxsupermanhd/wrpl-inspector) | Upstream identified by wrpl-acmi. Trace shared code here. |
| [WTACRP](https://github.com/ShioUmiusi/WTACRP) | Replay decoding, field boundaries and entity lifetime checks. |

## Contribute a finding

Include the protocol layer, identifier, relevant version, source file, symbol, revision, verification method and counterexamples. Preserve community aliases. Count shared implementations as one line of evidence. When Datamine changes, compare declarations and consumers before checking the corresponding replay version.

[Contribution guide](https://github.com/ShioUmiusi/WRPL-Protocol/blob/main/CONTRIBUTING.md) · [Report an issue](https://github.com/ShioUmiusi/WRPL-Protocol/issues)
