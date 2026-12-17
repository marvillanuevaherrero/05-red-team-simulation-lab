# Exercise evidence

Synthetic telemetry. No adversary actions were executed.

| Step | ATT&CK label | Fictional asset | Observation |
|---|---|---|---|
| S01 | T1078 — Valid Accounts | WS01.lab.test | auth_success |
| S02 | T1087 — Account Discovery | WS01.lab.test | directory_query_marker |
| S03 | T1059 — Command and Scripting Interpreter | WS01.lab.test | process_marker |
| S04 | T1110 — Brute Force | DC01.lab.test | auth_failure_marker |

## Evidence integrity
Timeline SHA-256: `e5e578af9993d63d5198bee995baf325df061c8553d4cf38c67bba9b1adb2261`

## Detection objectives
Correlate the markers with equivalent telemetry in an authorized defensive lab. Verify coverage, alert routing and false-positive controls before claiming detection.
