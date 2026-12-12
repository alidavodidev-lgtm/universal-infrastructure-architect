# Compression

Compare representative compression ratio, encoding cost, decoding latency, and client support.

## Candidate starting points

- [Zstandard](https://github.com/facebook/zstd) covers general-purpose compression with configurable speed and ratio.
- [LZ4](https://lz4.org/) covers fast lossless compression.
- [Snappy](https://google.github.io/snappy/) covers fast compression with low overhead.
- [Brotli](https://github.com/google/brotli) covers lossless compression widely used for web content.
- [gzip](https://www.rfc-editor.org/rfc/rfc1952) covers portable compressed stream format.
- [XZ](https://tukaani.org/xz/) covers high-ratio compression container.
- [Gorilla compression](https://www.vldb.org/pvldb/vol8/p1816-teller.pdf) covers encoding approach for time series.
- [ZFP](https://computing.llnl.gov/projects/zfp) covers compression of floating-point arrays.

## Acceptance evidence

Benchmark with the project's chunks and a plain or existing baseline. Confirm version, license, deployments, and measured capacity from current sources when applicable.
