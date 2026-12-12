# Reliability, security, and quality

| Decision | Candidate families | What changes the choice |
|---|---|---|
| Identity and access | OIDC, OAuth, SAML, WebAuthn, workload identities, RBAC, ABAC, ReBAC, policy engines | Client type, federation, tenancy, lifecycle, least privilege, and recovery. |
| Data protection | TLS, managed KMS/HSM, secrets management, encryption at rest, signatures, trusted runtime stores | Trust boundaries, key management, rotation, recovery, and operating constraints. |
| Application controls | Validation, output encoding, session policy, request limits, isolation, audit events | Assets, exposure, abuse paths, and severity of control failure. |
| Supply chain | Signed releases, dependency pinning and scanning, SBOM, provenance, trusted CI | Artifact origin, blast radius, update workflow, and verification at consumption. |
| Telemetry | Structured logs, metrics, tracing, OpenTelemetry, Prometheus, Grafana, existing APM | SLOs, sampling, cardinality, retention, PII, and diagnostic value. |
| Continuity | Multi-zone, snapshots, tested restore, failover, read-only or degraded mode | Actual failure domains, downtime, data loss, backup isolation, and recovery practice. |
| Quality evidence | Contract, integration, property-based, load, fault-injection, concurrency, and restore tests | Highest-impact failure, realistic fixtures, acceptance threshold, and bounded test cost. |
| Governance | ADRs, C4, SPDX, versioning, compatibility, lifecycle management, budget ownership | Decision ownership, license obligations, deprecation plans, and scope of local requirements. |

Build a defensive trust-boundary model when the decision warrants it. Prefer established primitives and existing infrastructure for credentials and cryptography. Ensure logs avoid secret material and do not break tenant boundaries. Assign an owner and an action to important alerts. Start with request rate, errors, and duration or utilization, saturation, and errors as appropriate. Define recovery targets and validate a recovery path in a suitable environment.

Primary sources include [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/), [NIST CSF](https://www.nist.gov/cyberframework), [OpenTelemetry](https://opentelemetry.io/docs/), and [SLSA](https://slsa.dev/).
