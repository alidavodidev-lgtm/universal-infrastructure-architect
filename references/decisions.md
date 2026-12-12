# Infrastructure decision workflow

## Frame the decision

Use the brief and relevant system evidence to record the existing path, the constraint driving change, and the decision boundary. Distinguish hard constraints from preferences. Express important targets in measurable terms when known. Consider workload shape, read/write mix, typical and peak concurrency, request or record size, ingestion and egress, tail latency, ordering, durability, retention, recovery, and the operational envelope. Preserve unknown values as unknown.

Identify the lowest-cost baseline that can satisfy the requirements. Keep an existing component in the comparison when viable. Distinguish a protocol, specification, data format, library, service, deployment model, and architectural pattern. A candidate architecture can combine independent choices across those layers.

## Screen and compare

1. Eliminate candidates that fail hard constraints. Check relevant version interoperability, platform or client support, license and deployment obligations, residency, isolation, recovery, and team ownership.
2. Compare remaining candidates along decision-changing criteria. Record the evidence and uncertainty for each. Keep measured, published, and estimated numbers distinguishable. Use weighted scoring only if the criteria are genuinely comparable and the user benefits from it. Never use a weighted result to override a failed hard requirement.
3. Estimate resource, operating, and migration costs. Include only relevant items, such as steady-state and peak CPU/RAM, bytes stored and transferred, external requests, per-seat or per-unit pricing, replicas, backups, incident response, and retirement effort.
4. Pick the option with the best fit. Specify an acceptance threshold, a fallback, and a trigger for reconsidering the decision when useful.

For preliminary sizing, use rates with units and stated assumptions. Daily ingress is average records per second multiplied by average encoded bytes and 86,400 seconds. Treat retention, replicas, index or write amplification, compression, headers, and egress as separate factors. Compare sensitivity at peak, and verify disk and network sizing with representative data.

## Verify and roll out

Use the least expensive evidence sufficient for the choice. Prefer existing telemetry or a representative bounded experiment. Record payload shape, versions, environment, sample size, warmup, latency percentiles, throughput, errors, CPU, and memory when material. Compare failure and recovery behavior as well as steady state. Do not benchmark production or deploy temporary resources without authorization.

For migration work, plan compatible readers and writers, observable cutover, retry and rollback behavior, and a cleanup condition. Check old records, partial failure, and concurrent updates. Treat rollback feasibility after schema or irreversible data writes as its own decision. Record the ADR or decision note only when the deliverable calls for it.

## Example decision paths

- **Historical export:** Compare an HTTP range/resume baseline against a columnar export when clients need selective queries. Evaluate format, codec, chunk size, and transport independently. Check checksums and interruption/resume with the actual payload.
- **Small async job:** Start with the team's existing durable store or queue. Consider an event log when independent consumers need durable replay and partitioned throughput. Check retry ownership and idempotency before adding a broker.
- **Production review:** Trace one representative path and its failure boundaries. Rank findings by consequence and observed evidence. Recommend the smallest change that addresses each confirmed problem.
