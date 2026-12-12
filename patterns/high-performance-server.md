# High Performance Server

## Target

Define throughput and p95/p99 targets under representative payloads.

## Design

Measure the existing request path. Bound concurrency and queue sizes, then isolate allocations, copies, blocking operations, and serialization before replacing protocols or runtimes.

## Verify

Exercise overload, tail latency, and memory at steady state and peak. Roll back a change that improves peak throughput while degrading the agreed latency or error budget.
