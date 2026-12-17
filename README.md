# Red Team Simulation Lab

[![Lab validation](https://github.com/marvillanuevaherrero/05-red-team-simulation-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/marvillanuevaherrero/05-red-team-simulation-lab/actions/workflows/ci.yml)

An authorized, offline adversary-emulation planning and telemetry simulation lab. Models a scenario using MITRE ATT&CK technique labels and produces a reproducible synthetic event sequence, evidence hashes and detection objectives.

**Author:** Mar Villanueva Herrero · Cybersecurity engineering portfolio

## Scope and evidence

This is an independent, reproducible training project. All supplied organizations, accounts, hostnames, application records and telemetry are fictional. Use the tools only on your own systems or with written authorization. Sample outputs are generated from the included fixtures; they are not claims of a client engagement, production penetration test, or certification.

## Architecture — Synthetic exercise lifecycle

```mermaid
flowchart LR
  A[Authorized exercise plan] --> B[Validate structured markers]
  B --> C[Deterministic synthetic timeline]
  C --> D[Evidence manifest and report]
```

## Quick start

Requirements: Python 3.10+ (standard library only).

From the repository root:

```bash
python -m src.simulate fixtures/scenario.json --out reports/example
```

Run the automated checks:

```bash
python -m unittest discover -s tests -v
```

## Repository structure

- `fixtures/scenario.json` — ordered emulation plan with synthetic event fields.
- `src/simulate.py` — deterministic scenario validation and event generation.
- `docs/` — rules of engagement, technique catalog and evidence plan.
- `reports/example/` — timeline JSONL, execution manifest and exercise summary.

## Technical notes

The engine accepts structured scenario definitions rather than executable commands, validates a strict event schema, enforces an allowlist of technique labels, and records the SHA-256 hash of the generated timeline.

## Example outcome

4 generated fictional events and 4 ATT&CK technique labels; verifiable timeline digest.

See [generated evidence](reports/example/) for the full results.

## Boundaries and limitations

This is a non-operational tabletop/purple-team telemetry simulator. No command execution, exploitation, credential access, persistence, real discovery or network communication takes place. Technique labels describe the exercise model rather than executed techniques. Real-world red-team capability requires independently supervised practical validation.

## Reproducibility

The tracked sample artifacts can be regenerated using the commands above. Keep any real evidence out of public Git history. Do not publish identifying logs, credentials or customer information. The tests verify the implemented behavior, not an external environment.


## License

MIT. See [LICENSE](LICENSE).
