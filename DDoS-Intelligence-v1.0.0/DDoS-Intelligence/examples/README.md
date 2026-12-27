# Synthetic telemetry

`telemetry.csv` contains fictional aggregate observations sampled once per minute for a hypothetical 1 Gbit/s link. No real IP addresses, requests, network traces or identities are present.

| Column | Unit |
|---|---|
| timestamp_utc | ISO 8601 UTC |
| inbound_mbps | megabits/s |
| packet_loss_pct | percentage |
| p95_latency_ms | milliseconds |
| http_5xx_pct | percentage of HTTP responses |
| cpu_pct | percentage |

Run from the root as described in the [English](../docs/en/13-offline-lab.md), [German](../docs/de/13-offline-lab.md) or [Tetun](../docs/tet/13-offline-lab.md) lab. Numbers are artificial, not measured attack signatures. Never publish raw production telemetry that may contain sensitive material.
