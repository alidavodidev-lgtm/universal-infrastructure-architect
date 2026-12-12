# Offline First

## Target

Keep key user workflows usable with intermittent network access.

## Design

Define local authoritative actions, durable journal, sync checkpoints, identity and conflict policy. Separate the offline guarantees for reads and writes. Choose a local store the platform supports.

## Verify

Verify restart survival, out-of-order and duplicate sync, stale permissions, schema changes, and eventual reconnection.
