# Serialization

Choose for schema evolution, decode cost, cross-language clients, and random access.

## Candidate starting points

- [Protocol Buffers](https://protobuf.dev/) covers schema-based binary serialization.
- [FlatBuffers](https://flatbuffers.dev/) covers direct access to serialized values.
- [Cap'n Proto](https://capnproto.org/) covers binary encoding and RPC.
- [Apache Avro](https://avro.apache.org/) covers schema-based encoding and evolution.
- [MessagePack](https://msgpack.org/) covers compact binary serialization.
- [CBOR](https://cbor.io/) covers compact binary data interchange.
- [JSON](https://www.rfc-editor.org/rfc/rfc8259) covers text data interchange.
- [Apache Thrift](https://thrift.apache.org/) covers serialization and RPC.
- [BSON](https://bsonspec.org/) covers binary document representation.
- [SBE](https://www.fixtrading.org/standards/sbe/) covers fixed-layout binary messages for latency-sensitive paths.

## Acceptance evidence

Check old readers and writers with realistic fixtures. Confirm version, license, deployments, and measured capacity from current sources when applicable.
