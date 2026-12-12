# Data platforms

| Decision | Candidate families | What changes the choice |
|---|---|---|
| Transactional or embedded | PostgreSQL, MySQL, SQL Server, SQLite, RocksDB, LMDB | Integrity model, concurrency, latency, cross-process access, backups, and migration support. |
| Distributed or specialized | CockroachDB, YugabyteDB, Cassandra, ScyllaDB, DynamoDB, MongoDB, Neo4j | Partition keys, access patterns, consistency, failure domains, rebalancing, and ownership cost. |
| Analytical and time-series | DuckDB, ClickHouse, BigQuery, Snowflake, TimescaleDB, QuestDB, InfluxDB, VictoriaMetrics | Ingest, compression and retention, query scans, freshness, cardinality, and concurrency. |
| Search and retrieval | Native full-text, Lucene, Elasticsearch, OpenSearch, Meilisearch, Typesense, pgvector, Qdrant, FAISS | Recall, precision, latency, ranking, hybrid search, freshness, duplication, and memory. |
| Caching | Process memory, HTTP cache, CDN, Redis, Valkey, Memcached | Correctness of keys, tenant boundaries, freshness, herd control, invalidation, and failure behavior. |
| File, object, or block | Local filesystem, S3-compatible storage, NFS, SMB, Ceph, NVMe-oF, managed disks | Atomicity, listing and read/write semantics, durability, throughput, recovery, and multi-host access. |
| Lake and pipelines | Iceberg, Delta Lake, Hudi, Paimon, Debezium, Airbyte, dbt, Airflow, Dagster, Trino, Spark | Changes and deletes, schema drift, lineage, catalog, late data, idempotent replay, and compaction. |
| Sync and backup | Native backup or snapshots, point-in-time recovery, Restic, Borg, Rclone, CRDTs, SQLite sync | RPO and RTO, conflicts, version skew, encryption, restore verification, and offline support. |

Model access patterns first. Check query plans and distribution before adding indexes, shards, or separate stores. Compare B-tree, LSM, inverted, spatial, and vector index strategies by workload. Consider MVCC and isolation semantics, locking, WAL, connections, replication, failure domains, and consistency only where they affect observable behavior. Name the system of record and derive cache, search, analytics, and replica states from explicit contracts.

Primary sources include [PostgreSQL documentation](https://www.postgresql.org/docs/), [SQLite documentation](https://sqlite.org/docs.html), [Apache Arrow](https://arrow.apache.org/), and [Apache Iceberg](https://iceberg.apache.org/).
