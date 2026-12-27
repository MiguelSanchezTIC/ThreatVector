# Diagnosing an availability incident

[Contents](README.md) · [Previous](06-monitoring.md) · [Next](08-mitigation.md)

[English](../en/07-diagnosis.md) · [Deutsch](../de/07-diagnosis.md) · [Tetun](../tet/07-diagnosis.md)

## Triage matrix
| Observation | Possible causes | Next check |
|---|---|---|
| All services unreachable | ISP failure, saturated link, routing | Provider status and edge graph |
| Game only disconnects | Game process, protocol congestion, maintenance | Game health and provider traffic |
| Website returns 502/503 | Origin/database failure, overload | Proxy and origin logs |
| DNS fails | Resolver or authoritative service issue | DNS provider status |
| CPU high, link normal | Expensive requests, software bug, job | Process and application queues |
| One user affected | Client ISP, device or local Wi-Fi | Compare independent reports |

## Decision flow
```mermaid
flowchart TD
 A[Availability alert] --> B{Multiple users affected?}
 B -->|No| C[Investigate client path]
 B -->|Yes| D{Upstream congestion?}
 D -->|Yes| E[Escalate to provider]
 D -->|No or unclear| F[Check DNS, application and host]
 E --> G[Correlate evidence]
 F --> G
 G --> H[Apply approved mitigation and verify]
```

Record what you know, what you suspect and what is unknown. Use synchronized clocks. Ask the provider for observed traffic before concluding that a local low traffic reading proves there is no attack. Treat IPs and labels as technical observations, not proof of attribution. If security indicators suggest compromise, start a separate incident investigation.

## Sources and further reading

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)

---

[Contents](README.md) · [Previous](06-monitoring.md) · [Next](08-mitigation.md)
