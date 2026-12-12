# Real Time System

## Target

Deliver fresh enough updates under a defined ordering and loss policy.

## Design

Pick polling, SSE, bidirectional transport or a broker according to direction, update rate, fan-out and replay. Use sequence IDs and a snapshot recovery path where required. Bound consumer backpressure.

## Verify

Simulate disconnect, slow consumer, duplicate messages, gaps and recovery. Measure end-to-end freshness and tail jitter.
