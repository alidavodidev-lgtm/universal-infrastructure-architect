# Performance and Memory

Locate the actual bottleneck before replacing data structures, allocators, or runtime layers.

## Candidate starting points

- [SIMD](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html) covers parallel operations across values in a CPU register.
- [CUDA](https://developer.nvidia.com/cuda-zone) covers NVIDIA GPU compute platform.
- [OpenCL](https://www.khronos.org/opencl/) covers cross-platform parallel programming standard.
- [ROCm](https://rocm.docs.amd.com/) covers AMD GPU compute stack.
- [jemalloc](https://jemalloc.net/) covers general-purpose memory allocator.
- [mimalloc](https://github.com/microsoft/mimalloc) covers general-purpose memory allocator.
- [DPDK](https://www.dpdk.org/) covers userspace packet processing.
- [io_uring](https://docs.kernel.org/io_uring/) covers linux asynchronous I/O interface.

## Acceptance evidence

Compare tail latency, allocation, memory bandwidth, cache behavior, and CPU saturation. Confirm version, license, deployments, and measured capacity from current sources when applicable.
