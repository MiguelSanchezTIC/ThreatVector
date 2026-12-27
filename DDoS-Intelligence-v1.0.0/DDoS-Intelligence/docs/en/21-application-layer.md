# Deep dive: application and DNS availability

[Contents](README.md) · [Previous](20-transport-layer.md)

[English](../en/21-application-layer.md) · [Deutsch](../de/21-application-layer.md) · [Tetun](../tet/21-application-layer.md)

Application pressure often appears as longer request latency, full worker pools, database timeouts or error bursts. A large traffic spike is not required for an application to run out of resources. For DNS, separate recursive resolution, authoritative DNS and downstream clients; a resolution outage may make a healthy web application appear offline.

## Defensive controls by component
| Component | Control | Verify |
|---|---|---|
| Edge | Managed WAF, scoped limits | Legitimate user journeys still work |
| Cache | Appropriate public cache policy | No private data is served across users |
| App workers | Bounded queues, fair workload budgets | Response and rejection behavior |
| Database | Pool limits, indexes, query monitoring | Reduced waits without correctness issues |
| DNS | Resilient authoritative service, monitored resolution | Multiple vantage points resolve correctly |

Use maximum request sizes, timeouts and validation appropriate to application needs; apply per-account controls where authenticated identity is available. An application can be overloaded by retries from genuine clients, so use exponential backoff and jitter according to supported client behavior. Observe production rollout and rollback when regressions are detected.

Avoid identifying abusive users based only on user agent or source country. Review request outcomes, legitimate patterns and the consequences of false positives. Do not publish raw URL parameters, session tokens or personal identifiers from logs.

## Sources and further reading

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [Cloudflare — What is a DDoS attack?](https://developers.cloudflare.com/learning-paths/prevent-ddos-attacks/concepts/ddos-attacks/)

---

[Contents](README.md) · [Previous](20-transport-layer.md)
