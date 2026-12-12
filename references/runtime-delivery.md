# Runtime and delivery

| Decision | Candidate families | What changes the choice |
|---|---|---|
| Application boundaries | Modular monolith, service boundaries, plugins, event-driven pipelines, functions, local-first | Independent deployment, ownership, transaction boundaries, latency, and on-call burden. |
| Distributed coordination | Native database transactions, queues, durable workflows, leases, Raft-backed stores, CRDTs | Authority, partitions, clock assumptions, fencing, recovery, and conflicting updates. |
| Durable work | Cron, systemd timers, job queues, Temporal, Restate, Argo Workflows | Time versus event trigger, long-lived state, cancellation, retries, compensations, and visibility. |
| Execution | Native process or OS service, VM, container, managed container, Kubernetes, serverless, WebAssembly, edge | Isolation, portability, startup time, operational staffing, runtime limits, and cost floor. |
| Packaging and delivery | Existing build tool, reproducible builds, artifacts and registries, CI/CD, GitOps | Supply chain, target support, reproducibility, promotion, and rollback. |
| Provisioning | Native cloud templates, Terraform or OpenTofu, Pulumi, Ansible, Helm or Kustomize | State, drift, reproducible environments, repository conventions, and permissions. |
| Traffic | Nginx, Caddy, HAProxy, Envoy, managed load balancers, API gateways, CDN, service mesh | TLS, timeouts, routing, buffering, backpressure, visibility, and operational complexity. |
| Connectivity | DNS, VPN, private endpoints, network policies, service discovery, time synchronization | Trust boundaries, network topology, resolution, failover, and platform ownership. |

Separate retries from correctness. Establish deadlines, retry ownership, idempotency and deduplication before composing multiple clients and queues. Prefer a single durable boundary until independent scaling or ownership justifies more. Consider outbox, inbox, sagas, dead-letter queues, circuit breakers, and load shedding when each addresses a concrete failure mode. Specify failover behavior and how failback works.

Primary sources include [CNCF Landscape](https://landscape.cncf.io/), [Kubernetes documentation](https://kubernetes.io/docs/), and [OpenTofu documentation](https://opentofu.org/docs/).
