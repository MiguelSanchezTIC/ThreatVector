# Deep dive: transport and session pressure

[Contents](README.md) · [Previous](19-network-layer.md) · [Next](21-application-layer.md)

[English](../en/20-transport-layer.md) · [Deutsch](../de/20-transport-layer.md) · [Tetun](../tet/20-transport-layer.md)

TCP connection management requires resources at clients, servers and middleboxes. During overload, incomplete sessions, retransmissions and backlog indicators may rise. UDP does not have TCP's handshake but applications and security appliances can maintain their own state.

| Observation | Check before deciding |
|---|---|
| Many incomplete TCP sessions | Edge counters, completion rate, legitimate connectivity |
| Established connections rise | User growth, keep-alive policy, app worker occupancy |
| UDP drops increase | Link and provider filtering, game/voice health |
| Connection table close to capacity | Firewall/load balancer state and normal peak demand |

## Defensive design
Use supported connection protections and appropriately sized queues, not undocumented tuning values. Review idle and request timeouts against application requirements. Configure separate limits for unrelated workloads so one service cannot consume the entire state table. Review firewall resource usage and maintain out-of-band management if available. Provider-side transport filtering matters when packet-processing or access-link limits are reached.

When comparing connection states across systems, account for NAT, load balancers, protocol differences and sampling. Never interpret a state count alone as evidence of attack intent.

## Sources and further reading

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [Cloudflare — What is a DDoS attack?](https://developers.cloudflare.com/learning-paths/prevent-ddos-attacks/concepts/ddos-attacks/)

---

[Contents](README.md) · [Previous](19-network-layer.md) · [Next](21-application-layer.md)
