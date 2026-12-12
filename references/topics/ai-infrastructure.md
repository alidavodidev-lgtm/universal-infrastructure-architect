# AI Infrastructure

Separate the model artifact, serving runtime, retrieval, tool interfaces, observability and evaluations.

## Candidate starting points

- [ONNX](https://onnx.ai/) covers interchange format for machine learning graphs.
- [Safetensors](https://github.com/huggingface/safetensors) covers tensor serialization format.
- [ONNX Runtime](https://onnxruntime.ai/) covers inference runtime.
- [llama.cpp](https://github.com/ggml-org/llama.cpp) covers local language-model inference tooling.
- [vLLM](https://docs.vllm.ai/) covers language-model serving and inference runtime.
- [TensorRT](https://developer.nvidia.com/tensorrt) covers GPU inference optimization and runtime.
- [MLflow](https://mlflow.org/) covers experiment and model lifecycle tooling.
- [Langfuse](https://langfuse.com/) covers LLM tracing and evaluation tooling.

## Acceptance evidence

Measure workload quality, throughput, memory, time to first token, and operational costs. Confirm version, license, deployments, and measured capacity from current sources when applicable.
