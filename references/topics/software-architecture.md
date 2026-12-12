# Software Architecture

Pick service and data boundaries before technologies. Start with the fewest independently operated components that fit.

## Candidate starting points

- [Modular monolith](https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/) covers one deployment with explicit internal boundaries.
- [Microservices](https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/microservices) covers independent service boundaries and deployment.
- [Event-driven architecture](https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/event-driven) covers asynchronous coordination through events.
- [Saga](https://learn.microsoft.com/en-us/azure/architecture/patterns/saga) covers coordination by local transactions and compensation.
- [CQRS](https://learn.microsoft.com/en-us/azure/architecture/patterns/cqrs) covers separate command and query responsibilities.
- [Transactional outbox](https://microservices.io/patterns/data/transactional-outbox.html) covers durably relay events from authoritative writes.

## Acceptance evidence

Test independent deployment, data ownership, rollback and fault boundaries. Confirm version, license, deployments, and measured capacity from current sources when applicable.
