# API and RPC

Select the API style and contract separately. Preserve compatibility and define error and retry semantics.

## Candidate starting points

- [REST](https://www.ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style.htm) covers resource-oriented architectural style.
- [gRPC](https://grpc.io/) covers typed RPC and streaming.
- [GraphQL](https://graphql.org/) covers schema and client-selected data.
- [Connect RPC](https://connectrpc.com/) covers typed RPC for browsers and servers.
- [JSON-RPC](https://www.jsonrpc.org/specification) covers JSON-based remote procedure calls.
- [Server-Sent Events](https://html.spec.whatwg.org/multipage/server-sent-events.html) covers one-way HTTP event delivery.
- [OpenAPI](https://spec.openapis.org/oas/latest.html) covers HTTP API contract specification.
- [AsyncAPI](https://www.asyncapi.com/) covers contract documentation for asynchronous interfaces.
- [CloudEvents](https://cloudevents.io/) covers common event envelope specification.
- [Model Context Protocol](https://modelcontextprotocol.io/) covers protocol for connecting models to tools and context.

## Acceptance evidence

Exercise the real client and verify schema evolution and timeouts. Confirm version, license, deployments, and measured capacity from current sources when applicable.
