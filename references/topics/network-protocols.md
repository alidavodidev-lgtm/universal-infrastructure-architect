# Network Protocols

Separate transport, application protocol, and public network compatibility.

## Candidate starting points

- [TCP](https://www.rfc-editor.org/rfc/rfc9293) covers reliable byte stream.
- [UDP](https://www.rfc-editor.org/rfc/rfc768) covers datagram transport.
- [QUIC](https://www.rfc-editor.org/rfc/rfc9000) covers multiplexed secure transport over UDP.
- [HTTP/1.1](https://www.rfc-editor.org/rfc/rfc9112) covers HTTP messaging for widely compatible clients.
- [HTTP/2](https://www.rfc-editor.org/rfc/rfc9113) covers multiplexed HTTP streams.
- [HTTP/3](https://www.rfc-editor.org/rfc/rfc9114) covers HTTP over QUIC.
- [HTTP Range Requests](https://www.rfc-editor.org/rfc/rfc9110.html#section-14) covers partial HTTP content and resumable downloads.
- [WebSocket](https://www.rfc-editor.org/rfc/rfc6455) covers bidirectional application messages.
- [WebTransport](https://www.w3.org/TR/webtransport/) covers browser streams and datagrams.
- [WebRTC](https://www.w3.org/TR/webrtc/) covers real-time browser media and data.
- [MQTT](https://mqtt.org/) covers lightweight publish and subscribe.
- [CoAP](https://www.rfc-editor.org/rfc/rfc7252) covers application protocol for constrained devices.

## Acceptance evidence

Check intermediaries, reconnection, head-of-line behavior, and platform support. Confirm version, license, deployments, and measured capacity from current sources when applicable.
