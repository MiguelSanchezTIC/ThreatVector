# Attack categories and mechanisms

[Contents](README.md) · [Previous](03-ip-exposure.md) · [Next](05-botnets-reflection.md)

[English](../en/04-attack-taxonomy.md) · [Deutsch](../de/04-attack-taxonomy.md) · [Tetun](../tet/04-attack-taxonomy.md)

DDoS categories describe the resource being exhausted, not a precise classification of every packet. An incident may combine multiple categories.

| Category | Mechanism | Defender observation |
|---|---|---|
| Volumetric | Excess traffic saturates a path | Link near capacity, packet loss |
| Protocol | Connection/packet processing is exhausted | Drops, incomplete sessions, queue pressure |
| Application | Requests consume application resources | High latency, worker saturation, 5xx errors |
| Multi-vector | Multiple bottlenecks occur together | Network and service indicators deteriorate |

## Common examples
- **UDP or ICMP flood:** abnormally heavy datagram or control-message traffic can stress bandwidth and processing. Legitimate UDP and ICMP remain important, including network diagnostics and IPv6 operation.
- **TCP SYN flood:** connection setup can consume state; fewer sessions complete than expected. SYN protections and upstream filtering can help.
- **HTTP flood:** application-level requests overwhelm workers, caches or databases, sometimes without saturating the link.
- **Slow HTTP:** long-lived incomplete or unusually slow requests occupy resources. Configure reasonable timeouts with regard to slow legitimate clients.
- **Reflection/amplification:** traffic returned by intermediary services accumulates at another endpoint. Source validation and upstream capacity are relevant.

Start with the observed impact: where is queueing, loss or state buildup? Avoid classifying solely by destination port. Use the smallest well-tested mitigation that protects legitimate service.

## Sources and further reading

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [Cloudflare — What is a DDoS attack?](https://developers.cloudflare.com/learning-paths/prevent-ddos-attacks/concepts/ddos-attacks/)

---

[Contents](README.md) · [Previous](03-ip-exposure.md) · [Next](05-botnets-reflection.md)
