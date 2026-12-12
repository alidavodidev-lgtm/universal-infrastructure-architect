# Data Formats

Separate in-memory interchange, persisted files, multidimensional arrays, and table metadata.

## Candidate starting points

- [Apache Parquet](https://parquet.apache.org/) covers columnar file storage.
- [Apache Arrow](https://arrow.apache.org/) covers columnar memory layout and interchange.
- [Apache ORC](https://orc.apache.org/) covers columnar analytical storage.
- [HDF5](https://www.hdfgroup.org/solutions/hdf5/) covers hierarchical multidimensional data.
- [Zarr](https://zarr.dev/) covers chunked multidimensional arrays.
- [Apache Iceberg](https://iceberg.apache.org/) covers table metadata and snapshots for analytical datasets.
- [Delta Lake](https://delta.io/) covers transactional table format over data files.
- [Apache Hudi](https://hudi.apache.org/) covers data lake tables with updates and incremental processing.
- [Apache Paimon](https://paimon.apache.org/) covers data lake table format for batch and streaming use.

## Acceptance evidence

Check projection, update semantics, and compatibility with actual readers. Confirm version, license, deployments, and measured capacity from current sources when applicable.
