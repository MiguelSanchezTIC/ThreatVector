# Network fundamentals

[Contents](README.md) · [Previous](01-introduction.md) · [Next](03-ip-exposure.md)

[English](../en/02-network-fundamentals.md) · [Deutsch](../de/02-network-fundamentals.md) · [Tetun](../tet/02-network-fundamentals.md)

## The path to a service
An IP address identifies a reachable network endpoint; DNS associates names with records; routing determines where packets travel. IPv4 and IPv6 may have different routing and protection policies. A port identifies a transport-level service, not a physical network port.

| Layer | What it handles | Operational signals |
|---|---|---|
| L3 | IP and routing | Link utilization, packet loss |
| L4 | TCP and UDP | Packet rate, connection state, retransmissions |
| L7 | HTTP, application protocols | Request rate, latency, errors |

TCP normally establishes and maintains a connection with acknowledged data. UDP sends independent datagrams without TCP's connection machinery. An application can add its own reliability above UDP. TLS protects communication contents, but does not make capacity infinite.

## A protected request path
```mermaid
flowchart LR
 U[Clients] --> E[Upstream protection / edge]
 E --> F[Origin firewall]
 F --> A[Application]
 A --> D[Database / dependency]
 M[Monitoring] -. observes .-> E
 M -. observes .-> A
```

Identify the capacity and owner of each link. A firewall after a saturated access link cannot restore reachability, even if it drops every unwanted packet. Monitoring at the provider edge sees a different portion of traffic than monitoring at the origin.

## Sources and further reading

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [Cloudflare — What is a DDoS attack?](https://developers.cloudflare.com/learning-paths/prevent-ddos-attacks/concepts/ddos-attacks/)

---

[Contents](README.md) · [Previous](01-introduction.md) · [Next](03-ip-exposure.md)
