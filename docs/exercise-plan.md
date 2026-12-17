# Exercise plan

## Authorization and safety
Only the supplied offline marker generator is included. Do not execute real adversary techniques. A live emulation would need named system owners, scoped assets, monitoring coordination, a stop condition and approval. Exercise owner: lab operator. Stop on any unexpected external traffic, impact, or privacy concern.

## ATT&CK mapping (model only)
| Label | Simulated observation | Detection objective |
|---|---|---|
| [T1078](https://attack.mitre.org/techniques/T1078/) | success marker | correlate identity, source and normal behavior |
| [T1087](https://attack.mitre.org/techniques/T1087/) | directory query marker | distinguish approved inventory from anomalies |
| [T1059](https://attack.mitre.org/techniques/T1059/) | interpreter marker | associate approved scripts and telemetry context |
| [T1110](https://attack.mitre.org/techniques/T1110/) | failed-authentication count marker | detect repeated failures within a chosen time window |

## Evaluation criteria
- All scenario steps produce exactly one structured event.
- Event sequence is ordered by timestamp.
- Fictional lab asset identifiers only; no actual account credentials or process commands.
- Compare generated event count and hash with manifest.
- Detection performance belongs in the separate Purple Team Validation Lab; generation is not evidence of SIEM coverage.

## Debrief
Use a table of expected observations, actual observations, gaps, owners, proposed mitigations and retest dates. Never mark execution as real unless authorized evidence exists.
