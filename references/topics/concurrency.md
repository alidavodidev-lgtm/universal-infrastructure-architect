# Concurrency

Separate concurrency from parallel execution. Prefer bounded queues and clear ownership.

## Candidate starting points

- [LMAX Disruptor](https://github.com/LMAX-Exchange/disruptor) covers ring-buffer-based concurrent event handoff.
- [Aeron](https://aeron.io/) covers transport for low-latency messages.
- [Akka](https://akka.io/) covers actor and distributed runtime toolkit.
- [Orleans](https://github.com/dotnet/orleans) covers virtual actor framework.
- [Erlang/OTP](https://www.erlang.org/) covers runtime and libraries for concurrent services.
- [Ray](https://www.ray.io/) covers distributed compute framework.

## Acceptance evidence

Check cancellation, interleavings, contention, queue bounds, and worst-case latency. Confirm version, license, deployments, and measured capacity from current sources when applicable.
