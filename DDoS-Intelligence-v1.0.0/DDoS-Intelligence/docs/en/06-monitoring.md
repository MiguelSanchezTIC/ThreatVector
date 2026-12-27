# Monitoring and baselines

[Contents](README.md) · [Previous](05-botnets-reflection.md) · [Next](07-diagnosis.md)

[English](../en/06-monitoring.md) · [Deutsch](../de/06-monitoring.md) · [Tetun](../tet/06-monitoring.md)

## Establish normal behavior
Measure representative weekdays, weekends and peak periods separately. Record sampling interval, link capacity, server size and deployment changes. Use UTC for correlation. Never compare a five-minute average with a one-second peak without noting the difference.

| Metric | Unit | Interpretation |
|---|---|---|
| Inbound/outbound throughput | bit/s | Approaching link capacity may indicate congestion |
| Packet rate | packets/s | Processing pressure may be high even at modest throughput |
| Drops and loss | count or % | Locate the device or path dropping traffic |
| Active sessions | count | Connection tables, worker pressure |
| Requests | requests/s | Application demand |
| p95 latency | ms | Most requests finish within this time |
| HTTP 5xx | % | Server-side failures, not necessarily DDoS |
| CPU/memory, queue depth | %, count | Local resource or dependency stress |

For a cumulative byte counter, calculate throughput as the counter difference times 8 divided by the elapsed seconds. If a counter resets, mark the interval invalid; do not interpret a negative rate. Percent loss and error rate should use an explicitly defined denominator.

## Alert design
Set site-specific thresholds from historical data and capacity. Correlate at least two independent signals where possible. Distinguish an edge alert from observed origin impact. External availability checks should run from approved monitoring locations; server health alone is not enough. Review false positives after legitimate events and tune thresholds with documented rollback.

See [the offline CSV lab](13-offline-lab.md) for a reproducible example.

## Sources and further reading

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [Linux kernel — Interface statistics](https://docs.kernel.org/networking/statistics.html)

---

[Contents](README.md) · [Previous](05-botnets-reflection.md) · [Next](07-diagnosis.md)
