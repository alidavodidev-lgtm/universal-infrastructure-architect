# Catalog and decision tools

The catalog is a discovery index across 28 domains. Its records identify candidates, scope, and upstream sources. Selected records have richer checks and alternatives. Treat this as a starter inventory, and verify material licensing, versions, security, pricing, and capacity against current primary sources. A listed combination is a pattern to validate under your actual versions and configuration.

Use the bounded, standard-library CLI. It performs local reads and prints JSON.

```sh
python scripts/catalog.py validate
python scripts/catalog.py domains
python scripts/catalog.py search --domain compression --limit 4
python scripts/catalog.py show zstandard
python scripts/catalog.py compatibility protocol-buffers zstandard
python scripts/catalog.py score candidate.json
```

For optional scoring, provide observed hard checks and evidence-supported ratings. Mark missing checks or scores explicitly. A failed or unknown hard gate suppresses the total. Ignore a gate only when it is genuinely inapplicable. Customize weights only for a decision that warrants it. Report evidence coverage and retain the reasons and sources separately from numeric scores.

```json
{
  "hard_constraints": {
    "security": "pass",
    "licensing": "pass",
    "compatibility": "pass",
    "deployment": "pass"
  },
  "scores": {
    "cost": 4,
    "reliability": 3
  }
}
```

## Refresh catalog evidence on request

1. Target the relevant domain, ID, or combinations. Confirm the source and deployed or proposed version.
2. Compare official documentation, release notes, notices, standards, and license text. Record what changed, what was checked, and when. Where necessary, use independent evidence for important benchmarks.
3. Update changed records and index entries in scope. Keep unknown values distinct from verified facts. Run `python scripts/catalog.py validate` before publishing authorized changes.
4. Stop once the decision's material unknowns are addressed or the requested catalog slice has been reviewed. The catalog has no scheduled task or network calls.
