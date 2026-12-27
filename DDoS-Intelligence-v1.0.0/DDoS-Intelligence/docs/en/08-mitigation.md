# Mitigation and resilient architecture

[Contents](README.md) · [Previous](07-diagnosis.md) · [Next](09-hosting-and-fivem.md)

[English](../en/08-mitigation.md) · [Deutsch](../de/08-mitigation.md) · [Tetun](../tet/08-mitigation.md)

## Defense by placement
| Control | Where | Benefit | Limitation |
|---|---|---|---|
| Upstream scrubbing | Provider network | Filters before your access link | Coverage depends on provider and product |
| CDN/anycast edge | Distributed network | Serves cacheable requests closer to users | Uncached or direct traffic may still reach origin |
| WAF and rate limits | Application edge | Reduces abusive request patterns | False positives; not a universal L3/L4 shield |
| Firewall | Host/network boundary | Limits exposed services | Cannot recover a saturated upstream link |
| Circuit breaker, queue limits | Application | Contains dependency overload | May reject some valid requests |
| Redundant DNS and deployment | Infrastructure | Reduces single points of failure | Requires independent dependencies and tested failover |

## Implementation principles
Start with a service inventory, business impact, measured baseline and provider capacity. Define who may change filters and how to roll them back. Use least privilege for management, isolate dependencies and keep backups. Apply rate limits in observation mode where available, review impacts by user groups and progressively enforce. Keep safe access for health checks and administration.

Traffic shedding and provider blackholing are last-resort availability trade-offs: discarding traffic may prevent collateral disruption but can make a protected service unavailable. Never apply routing changes casually. Coordinate them with the operator and document expected impact.

Review protection after architecture, provider, DNS or address changes, and exercise the failover plan with authorized simulations.

## Sources and further reading

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [Cloudflare — What is a DDoS attack?](https://developers.cloudflare.com/learning-paths/prevent-ddos-attacks/concepts/ddos-attacks/)

---

[Contents](README.md) · [Previous](07-diagnosis.md) · [Next](09-hosting-and-fivem.md)
