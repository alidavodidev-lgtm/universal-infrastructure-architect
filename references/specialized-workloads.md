# Specialized workloads

| Workload | Candidate families | Decision checks |
|---|---|---|
| Performance and memory | Buffer pools, arena allocation, zero-copy, mmap, SIMD, GPU compute, async I/O, ring buffers, bounded workers, io_uring, IOCP, RDMA | Profile first. Identify copies, allocations, queueing, NUMA effects, device transfer, concurrency, and fallback support. |
| Approximate and indexed data | Bloom and Cuckoo filters, HyperLogLog, t-digest, spatial trees, consistent hashing, Merkle trees | Quantify error tolerance, worst-case memory, update cost, and recovery. |
| Client infrastructure | Browser or native desktop, WebAssembly, Electron, Tauri, native UI, IndexedDB, OPFS, SQLite, service workers, WebGPU | Runtime footprint, distribution, offline behavior, update integrity, rendering budget, and interoperability. |
| Execution and market data | FIX, FIXP, SBE, ITCH/OUCH, Aeron, Chronicle Queue, PTP, Arrow, columnar or time-series storage | Feed contracts, sequencing, gaps, snapshot and delta recovery, clock accuracy, deterministic replay, and tail jitter. |
| AI and inference | ONNX, Safetensors, GGUF, ONNX Runtime, TensorRT, llama.cpp, vLLM, managed endpoints, vector retrieval, MCP | Throughput versus time to first token, memory residency, model governance, privacy, quality evaluation, and per-request cost. |
| Media and documents | FFmpeg, GStreamer, WebRTC, HLS, MPEG-DASH, SRT, AV1, H.264, Opus, PDFium, Tesseract | Capture and playback capabilities, latency, license constraints, fallback, storage, and encoding cost. |
| Embedded and industrial | Zephyr, FreeRTOS, embedded Linux, MQTT, CoAP, DDS, OPC UA, CAN, signed OTA | Memory/power budget, bounded timing, field recovery, intermittent networking, and device lifetime. |
| Shared services | Email and push, feature flags, localization, identity, configuration, geospatial, notifications | Existing platform support, data residency, deliverability, reliable fallback, and operational ownership. |

Treat product or hardware compatibility as a feasibility constraint. Use a small representative trace to compare application-level behavior. A throughput win can be irrelevant when startup cost, end-to-end tail latency, job fairness, or user-facing latency is worse.
