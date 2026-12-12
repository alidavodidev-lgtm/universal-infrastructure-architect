# Large Data Transfer

## Target

Deliver large objects with bounded memory and recovery after interruption.

## Design

Use immutable object IDs and a byte-range or multipart baseline. Treat encoding, compression, transport, authorization, and integrity as separate choices. Consider chunked or columnar data only when clients benefit.

## Verify

Resume a transfer in flight and across a version change. Check checksums, concurrency, client decode support and egress.
