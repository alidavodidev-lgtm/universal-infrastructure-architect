# Data exchange

Use each row as a comparison starting point. Match the choice to the producer, consumer, and operating constraints.

| Decision | Candidate families | What changes the choice |
|---|---|---|
| Application serialization | JSON, JSON Lines, CBOR, MessagePack, BSON, Protobuf, Avro, Thrift, FlatBuffers, Cap'n Proto, SBE, ASN.1 | Compatibility, schema ownership, size, decode cost, evolution, and random access. |
| Analytical interchange | CSV, Arrow IPC or Flight, Parquet, ORC, Avro container | Column projection, predicate pushdown, interchange versus persisted storage, and tooling. |
| Compression | Zstandard, LZ4, Snappy, gzip, Brotli, XZ, Gorilla-style time-series coding | Representative payload ratio, per-chunk and tail latency, client decoding, dictionary rollout, and parallelism. |
| Transport | HTTP/1.1, HTTP/2, HTTP/3, TCP, UDP, QUIC, WebSocket, WebTransport, SSE, Unix sockets, named pipes | Middleboxes, platform support, reconnect behavior, one-way versus two-way, and multiplexing. |
| API style | REST, gRPC, Connect, GraphQL, JSON-RPC, SOAP, webhooks | Public versus internal consumers, error semantics, evolution, discovery, observability, and client burden. |
| Contracts | OpenAPI, AsyncAPI, JSON Schema, Protobuf IDL, CloudEvents, WSDL | Authoritative contract, schema compatibility, conformance tests, and version negotiation. |
| Broker and routing | Kafka, Redpanda, Pulsar, RabbitMQ, NATS JetStream, Redis Streams, SQS/SNS, Pub/Sub, Service Bus, MQTT brokers | Durable replay versus work queues, fan-out, ordering scope, consumer ownership, and operator cost. |
| Stream processing | SQL materialized views, Kafka Streams, Flink, Beam, Spark Structured Streaming, RisingWave, Materialize | State size, watermarks and late data, replay and checkpoints, pipeline latency, and operational complexity. |
| Large transfer | Range requests, multipart or resumable uploads, chunked streams, object storage, CDN, scoped direct downloads | Integrity per chunk, stable snapshot identity, concurrent transfer pressure, egress, and retry cost. |

Test compatibility with old clients and messages. Plan schema evolution and data framing explicitly. Use stable IDs across retries and document the true end-to-end delivery guarantee. Check queue growth and bounded backpressure under slow consumers. Select ordering scope and deduplication windows deliberately. Use simple transport features before custom protocols when they satisfy the requirements.

Primary sources include [IETF RFCs](https://www.rfc-editor.org/), [Protocol Buffers](https://protobuf.dev/), [Apache Projects](https://projects.apache.org/), and [OpenAPI](https://www.openapis.org/).
