# Deep dive: network-layer congestion

[Contents](README.md) · [Previous](18-preparedness.md) · [Next](20-transport-layer.md)

[English](../en/19-network-layer.md) · [Deutsch](../de/19-network-layer.md) · [Tetun](../tet/19-network-layer.md)

## Follow the bottleneck
A provider edge, access circuit, virtual switch, NIC or forwarding path can reach a capacity limit independently. Packet processing can be a constraint even when bit rate is not close to line rate. Interface statistics may reflect packets that survived filtering, rather than all ingress traffic. Compare provider and customer measurements over the same UTC window and sampling interval.

| Signal | Possible interpretation |
|---|---|
| Provider ingress large, origin ingress modest | Upstream filtering, dropping or path congestion |
| High loss across several protocols | Shared network bottleneck |
| Host receives traffic, application stable | Filtering may be effective; continue observing |
| One network cannot reach service | Peering, route or client-side problem |

## Protect legitimate traffic
ICMP supports diagnostics and essential network behavior; indiscriminate blocking can cause failures, particularly in IPv6. Design filtering around protocol function and verified operational needs. Keep monitoring access and request a provider's mitigation summary rather than relying on one host counter.

If the affected infrastructure shares a circuit with other tenants, coordinate with the provider before changing routing. Document whether any remediation preserves or sacrifices availability for the affected endpoint.

## Sources and further reading

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [Linux kernel — Interface statistics](https://docs.kernel.org/networking/statistics.html)

---

[Contents](README.md) · [Previous](18-preparedness.md) · [Next](20-transport-layer.md)
