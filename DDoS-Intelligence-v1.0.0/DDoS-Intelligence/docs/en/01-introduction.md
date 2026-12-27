# Introduction to denial of service

[Contents](README.md) · [Next](02-network-fundamentals.md)

[English](../en/01-introduction.md) · [Deutsch](../de/01-introduction.md) · [Tetun](../tet/01-introduction.md)

A service is available when legitimate users can complete their work within acceptable time and error limits. A denial-of-service (DoS) incident destroys or reduces this availability. Distributed denial of service (DDoS) describes coordinated overload from many sources. It need not involve stolen files, remote code execution or access to an administrator account.

## Why it works
Every component has finite capacity: internet links, packet processing, connection tables, worker pools, databases and dependencies. A bottleneck can cause queues, timeout cascades and retries. The visible symptom may be a slow website, disconnected players, unusable voice calls or an unreachable network. A distributed attack may use compromised devices or reflected traffic; the apparent source does not establish who operates it.

## Attack or outage?
A flash crowd, software bug, broken routing, DNS outage or scheduled backup can produce similar symptoms. Investigate before attributing intent. DDoS may also distract responders from other incidents, so continue monitoring authentication and data integrity.

## What this handbook covers
- The architecture and effects of common attack categories.
- How to recognize congestion and distinguish plausible causes.
- Controls for home networks, web applications, dedicated and game servers.
- Provider coordination, evidence preservation, recovery and authorized exercises.

It deliberately does not contain attack launchers, victim targeting instructions, lists of exposed reflectors, or instructions for bypassing mitigation. All examples use fictional data and the included analyzer reads local CSV only.

## Sources and further reading

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [Cloudflare — What is a DDoS attack?](https://developers.cloudflare.com/learning-paths/prevent-ddos-attacks/concepts/ddos-attacks/)

---

[Contents](README.md) · [Next](02-network-fundamentals.md)
