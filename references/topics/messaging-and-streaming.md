# Messaging and Streaming

Separate work queues, event logs, fan-out, and stream computation.

## Candidate starting points

- [Apache Kafka](https://kafka.apache.org/) covers partitioned event log and event streaming.
- [Redpanda](https://www.redpanda.com/) covers event streaming with Kafka API compatibility.
- [Apache Pulsar](https://pulsar.apache.org/) covers distributed messaging and streaming.
- [RabbitMQ](https://www.rabbitmq.com/) covers broker for delivery and routing.
- [NATS JetStream](https://docs.nats.io/nats-concepts/jetstream) covers persistent messaging and consumers.
- [Redis Streams](https://redis.io/docs/latest/develop/data-types/streams/) covers message log abstraction in Redis.
- [Apache Flink](https://flink.apache.org/) covers stateful stream processing.
- [Apache Beam](https://beam.apache.org/) covers portable batch and streaming model.
- [Spark Structured Streaming](https://spark.apache.org/streaming/) covers stream processing in the Spark ecosystem.
- [Eclipse Mosquitto](https://mosquitto.org/) covers MQTT message broker.

## Acceptance evidence

Check delivery scope, ordering, recovery, deduplication, and backpressure. Confirm version, license, deployments, and measured capacity from current sources when applicable.
