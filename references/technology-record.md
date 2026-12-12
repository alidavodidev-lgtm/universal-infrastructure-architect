# Technology evidence record

Use this profile when the user requests a catalog, reusable architecture evidence, or a version-sensitive review. For an ordinary answer, retain only the evidence that changes the decision. Keep records with the project that owns them.

| Field | What to record |
|---|---|
| Identity | Stable ID, name, kind, category, upstream project or specification, version or version range. |
| Fit | Problems it solves, cases where it adds avoidable complexity, alternatives, and integration requirements. |
| Compatibility | Client and platform support, dependencies, deployment model, interoperability, migration and upgrade constraints. |
| Cost and operations | Relevant latency, throughput, CPU, memory, storage, network, staffing, reliability, and recovery implications. |
| Maintenance and policy | Upstream status, license and commercial implications, security lifecycle, and ownership. |
| Evidence | Primary links and date checked. Identify observed measurements, published results, estimates, and unknowns separately. |

For quantitative claims, include the workload and environment. When there is no suitable measurement, store an unknown and a proposed check. Verify version-specific claims before adoption, and refresh records on request or when the decision is revisited. No background catalog updater is required.

```json
{
  "id": "zstd",
  "name": "Zstandard",
  "kind": "codec",
  "category": "lossless-compression",
  "version": null,
  "use_cases": ["Large immutable binary exports"],
  "avoid_when": ["The required client cannot decode the selected format"],
  "alternatives": ["lz4", "gzip", "uncompressed"],
  "compatibility_checks": ["Decoder availability", "Dictionary versioning", "Resume boundaries"],
  "operational_checks": ["Peak memory", "Decode latency", "Asset versioning"],
  "license": null,
  "maintenance_status": null,
  "measurements": [],
  "primary_sources": ["https://github.com/facebook/zstd"],
  "last_verified": null
}
```

This example is a proposed record. Null values are unverified and measurements are intentionally absent.
