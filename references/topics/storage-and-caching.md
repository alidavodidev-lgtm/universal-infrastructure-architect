# Storage and Caching

Establish the system of record and distinguish RAM cache, HTTP cache, object, file, and block storage.

## Candidate starting points

- [Amazon S3](https://aws.amazon.com/s3/) covers managed object storage.
- [Ceph](https://ceph.io/) covers distributed object, file, and block storage.
- [Longhorn](https://longhorn.io/) covers distributed block storage for Kubernetes.
- [NFS](https://www.rfc-editor.org/rfc/rfc8881) covers network file access.
- [Redis](https://redis.io/) covers memory-backed data structures and caching.
- [Valkey](https://valkey.io/) covers in-memory data store.
- [Memcached](https://memcached.org/) covers distributed memory cache.
- [Varnish Cache](https://varnish-cache.org/) covers HTTP caching reverse proxy.
- [Restic](https://restic.net/) covers backup and restore tooling.

## Acceptance evidence

Test stale reads, eviction, storage failure, and restores at the expected footprint. Confirm version, license, deployments, and measured capacity from current sources when applicable.
