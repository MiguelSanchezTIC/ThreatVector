# DDoS Intelligence — English

[Repository](../README.md) · [English](en.md) · [Deutsch](de.md) · [Tetun](tet.md)

## Contents

1. [Introduction to denial of service](#chapter-01)
2. [Network fundamentals](#chapter-02)
3. [IP exposure and privacy](#chapter-03)
4. [Attack categories and mechanisms](#chapter-04)
5. [Botnets, spoofing and reflection](#chapter-05)
6. [Monitoring and baselines](#chapter-06)
7. [Diagnosing an availability incident](#chapter-07)
8. [Mitigation and resilient architecture](#chapter-08)
9. [Dedicated servers, VPS and FiveM](#chapter-09)
10. [Web protection and Cloudflare](#chapter-10)
11. [Linux, Windows Server and home networks](#chapter-11)
12. [Incident response and evidence](#chapter-12)
13. [Offline telemetry analysis lab](#chapter-13)
14. [Incident templates and checklists](#chapter-14)
15. [Ethics, authorization and legal context](#chapter-15)
16. [Fictional case studies](#chapter-16)
17. [FAQ and glossary](#chapter-17)
18. [Readiness and continuous improvement](#chapter-18)
19. [Deep dive: network-layer congestion](#chapter-19)
20. [Deep dive: transport and session pressure](#chapter-20)
21. [Deep dive: application and DNS availability](#chapter-21)

<a name="chapter-01"></a>

## 01. Introduction to denial of service

A service is available when legitimate users can complete their work within acceptable time and error limits. A denial-of-service (DoS) incident destroys or reduces this availability. Distributed denial of service (DDoS) describes coordinated overload from many sources. It need not involve stolen files, remote code execution or access to an administrator account.

### Why it works
Every component has finite capacity: internet links, packet processing, connection tables, worker pools, databases and dependencies. A bottleneck can cause queues, timeout cascades and retries. The visible symptom may be a slow website, disconnected players, unusable voice calls or an unreachable network. A distributed attack may use compromised devices or reflected traffic; the apparent source does not establish who operates it.

### Attack or outage?
A flash crowd, software bug, broken routing, DNS outage or scheduled backup can produce similar symptoms. Investigate before attributing intent. DDoS may also distract responders from other incidents, so continue monitoring authentication and data integrity.

### What this handbook covers
- The architecture and effects of common attack categories.
- How to recognize congestion and distinguish plausible causes.
- Controls for home networks, web applications, dedicated and game servers.
- Provider coordination, evidence preservation, recovery and authorized exercises.

It deliberately does not contain attack launchers, victim targeting instructions, lists of exposed reflectors, or instructions for bypassing mitigation. All examples use fictional data and the included analyzer reads local CSV only.

### Sources and further reading

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [Cloudflare — What is a DDoS attack?](https://developers.cloudflare.com/learning-paths/prevent-ddos-attacks/concepts/ddos-attacks/)

---

<a name="chapter-02"></a>

## 02. Network fundamentals

### The path to a service
An IP address identifies a reachable network endpoint; DNS associates names with records; routing determines where packets travel. IPv4 and IPv6 may have different routing and protection policies. A port identifies a transport-level service, not a physical network port.

| Layer | What it handles | Operational signals |
|---|---|---|
| L3 | IP and routing | Link utilization, packet loss |
| L4 | TCP and UDP | Packet rate, connection state, retransmissions |
| L7 | HTTP, application protocols | Request rate, latency, errors |

TCP normally establishes and maintains a connection with acknowledged data. UDP sends independent datagrams without TCP's connection machinery. An application can add its own reliability above UDP. TLS protects communication contents, but does not make capacity infinite.

### A protected request path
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

### Sources and further reading

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [Cloudflare — What is a DDoS attack?](https://developers.cloudflare.com/learning-paths/prevent-ddos-attacks/concepts/ddos-attacks/)

---

<a name="chapter-03"></a>

## 03. IP exposure and privacy

Public services need reachable addresses. A public IP is not a password and does not by itself reveal a person's exact identity or location. However, direct exposure can allow unwanted traffic to reach a network without the intended proxy. Residential addresses may change; shared carrier NAT can make IP-based attribution unreliable.

### Inventory your own exposure
- Review DNS records in zones you administer, hosting panels, IPv4 and IPv6 assignments, and ingress policies.
- Document which services are public on purpose, which are proxy-only, and which belong on a private management network.
- Review peer-to-peer settings, screenshots, logs and public repository files for your own unnecessarily published information.
- Check whether a proxy-covered application has a separate direct public route. Confirm restrictions using your authorized deployment or provider validation tools.

Keep web origins behind authenticated or restricted connections where possible. If an origin address was exposed, coordinate any address change with the provider and update monitoring and allowlists. Moving IPs without fixing the exposure is not a durable solution.

### Limits
A VPN may change the apparent address for some connections but cannot protect an already overloaded local access link. Do not promise anonymity. Never identify or accuse a person solely from a network address.

### Sources and further reading

- [Cloudflare — What is a DDoS attack?](https://developers.cloudflare.com/learning-paths/prevent-ddos-attacks/concepts/ddos-attacks/)
- [Cloudflare — DDoS Protection for Spectrum](https://developers.cloudflare.com/spectrum/about/ddos-for-spectrum/)

---

<a name="chapter-04"></a>

## 04. Attack categories and mechanisms

DDoS categories describe the resource being exhausted, not a precise classification of every packet. An incident may combine multiple categories.

| Category | Mechanism | Defender observation |
|---|---|---|
| Volumetric | Excess traffic saturates a path | Link near capacity, packet loss |
| Protocol | Connection/packet processing is exhausted | Drops, incomplete sessions, queue pressure |
| Application | Requests consume application resources | High latency, worker saturation, 5xx errors |
| Multi-vector | Multiple bottlenecks occur together | Network and service indicators deteriorate |

### Common examples
- **UDP or ICMP flood:** abnormally heavy datagram or control-message traffic can stress bandwidth and processing. Legitimate UDP and ICMP remain important, including network diagnostics and IPv6 operation.
- **TCP SYN flood:** connection setup can consume state; fewer sessions complete than expected. SYN protections and upstream filtering can help.
- **HTTP flood:** application-level requests overwhelm workers, caches or databases, sometimes without saturating the link.
- **Slow HTTP:** long-lived incomplete or unusually slow requests occupy resources. Configure reasonable timeouts with regard to slow legitimate clients.
- **Reflection/amplification:** traffic returned by intermediary services accumulates at another endpoint. Source validation and upstream capacity are relevant.

Start with the observed impact: where is queueing, loss or state buildup? Avoid classifying solely by destination port. Use the smallest well-tested mitigation that protects legitimate service.

### Sources and further reading

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [Cloudflare — What is a DDoS attack?](https://developers.cloudflare.com/learning-paths/prevent-ddos-attacks/concepts/ddos-attacks/)

---

<a name="chapter-05"></a>

## 05. Botnets, spoofing and reflection

A botnet is a group of devices controlled without their owners' consent. Infected computers, routers, servers or poorly maintained IoT devices may participate. Operators can coordinate traffic across many networks. Not all distributed incidents originate from compromised devices, and not every busy IP represents an attack participant.

### Reflection and source validation
IP source addresses can be unreliable on networks that fail to validate outgoing traffic. In reflection, intermediary services send responses toward the apparent origin; amplification describes cases where the returned traffic is larger than the initiating traffic. These mechanisms explain why the visible traffic can come from innocent third parties. Service operators should avoid unnecessary public exposure, restrict access to recursive or administrative services, patch software and monitor abnormal outgoing traffic. Network operators can apply source address validation as described in BCP 38 and related guidance.

### Prevent your devices from joining a botnet
1. Replace factory credentials and enable MFA on administrative accounts.
2. Apply security updates, retire unsupported systems and disable unnecessary remote administration.
3. Segment IoT and management devices; restrict access to what is needed.
4. Review unexpected outbound traffic and authentication changes. Isolate suspected compromised devices and recover from trusted firmware or images.

Do not retaliate against observed sources. Coordinate with your provider or the appropriate abuse contact and retain evidence securely.

### Sources and further reading

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [RFC Editor — RFC 2827 (BCP 38)](https://www.rfc-editor.org/info/rfc2827/)

---

<a name="chapter-06"></a>

## 06. Monitoring and baselines

### Establish normal behavior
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

### Alert design
Set site-specific thresholds from historical data and capacity. Correlate at least two independent signals where possible. Distinguish an edge alert from observed origin impact. External availability checks should run from approved monitoring locations; server health alone is not enough. Review false positives after legitimate events and tune thresholds with documented rollback.

See [the offline CSV lab](#chapter-13) for a reproducible example.

### Sources and further reading

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [Linux kernel — Interface statistics](https://docs.kernel.org/networking/statistics.html)

---

<a name="chapter-07"></a>

## 07. Diagnosing an availability incident

### Triage matrix
| Observation | Possible causes | Next check |
|---|---|---|
| All services unreachable | ISP failure, saturated link, routing | Provider status and edge graph |
| Game only disconnects | Game process, protocol congestion, maintenance | Game health and provider traffic |
| Website returns 502/503 | Origin/database failure, overload | Proxy and origin logs |
| DNS fails | Resolver or authoritative service issue | DNS provider status |
| CPU high, link normal | Expensive requests, software bug, job | Process and application queues |
| One user affected | Client ISP, device or local Wi-Fi | Compare independent reports |

### Decision flow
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

### Sources and further reading

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)

---

<a name="chapter-08"></a>

## 08. Mitigation and resilient architecture

### Defense by placement
| Control | Where | Benefit | Limitation |
|---|---|---|---|
| Upstream scrubbing | Provider network | Filters before your access link | Coverage depends on provider and product |
| CDN/anycast edge | Distributed network | Serves cacheable requests closer to users | Uncached or direct traffic may still reach origin |
| WAF and rate limits | Application edge | Reduces abusive request patterns | False positives; not a universal L3/L4 shield |
| Firewall | Host/network boundary | Limits exposed services | Cannot recover a saturated upstream link |
| Circuit breaker, queue limits | Application | Contains dependency overload | May reject some valid requests |
| Redundant DNS and deployment | Infrastructure | Reduces single points of failure | Requires independent dependencies and tested failover |

### Implementation principles
Start with a service inventory, business impact, measured baseline and provider capacity. Define who may change filters and how to roll them back. Use least privilege for management, isolate dependencies and keep backups. Apply rate limits in observation mode where available, review impacts by user groups and progressively enforce. Keep safe access for health checks and administration.

Traffic shedding and provider blackholing are last-resort availability trade-offs: discarding traffic may prevent collateral disruption but can make a protected service unavailable. Never apply routing changes casually. Coordinate them with the operator and document expected impact.

Review protection after architecture, provider, DNS or address changes, and exercise the failover plan with authorized simulations.

### Sources and further reading

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [Cloudflare — What is a DDoS attack?](https://developers.cloudflare.com/learning-paths/prevent-ddos-attacks/concepts/ddos-attacks/)

---

<a name="chapter-09"></a>

## 09. Dedicated servers, VPS and FiveM

### Choose the right protection
A server's CPU, RAM and disk performance do not determine DDoS resilience by themselves. A dedicated 1 Gbit/s link is not equivalent to upstream attack mitigation. Ask the host whether protection covers game TCP/UDP traffic, IPv4 and IPv6, whether filtering is always on or triggered, what telemetry is accessible, and how emergency support works. Ask about false-positive handling, null routes, usage limits and service-level commitments.

### FiveM and other real-time games
Separate the public game endpoint, web portal, administration (txAdmin or equivalent), SSH/RDP and database. Keep admin and database private or tightly restricted. Use MFA where supported. Reserve bandwidth for management via an approved out-of-band path. Keep game software and resources updated; test updates before production.

Monitor player disconnects, server tick/resource performance, host CPU, provider packet-rate and bandwidth graphs. Player lag could come from a resource script or database, not an attack. Ordinary HTTP proxy protection for a web panel is not protection for arbitrary game protocol traffic.

| Surface | Protection objective |
|---|---|
| Public game | Protocol-compatible upstream filtering |
| Web portal | HTTPS, CDN/WAF and origin restriction |
| Admin panel | Private access, MFA, audit logs |
| Database | Private network, least privilege, backups |
| Management | Independent access and tested recovery |

Document endpoints and dependencies in a private inventory, not in this public repository. Coordinate any legitimate stress testing with the hosting provider in writing.

### Sources and further reading

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [Cloudflare — DDoS Protection for Spectrum](https://developers.cloudflare.com/spectrum/about/ddos-for-spectrum/)

---

<a name="chapter-10"></a>

## 10. Web protection and Cloudflare

### Design
A reverse proxy receives requests before forwarding selected traffic to an origin. A CDN can serve eligible cached content; a WAF can evaluate requests. These controls are valuable for websites, but only traffic passing through them is covered. Cloudflare's standard HTTP reverse proxy and its TCP/UDP proxy offerings have different protocol and product boundaries. Check the current plan documentation before deployment.

### Deployment checklist
- [ ] Inventory intended DNS records and ensure covered web records use the proxy when appropriate.
- [ ] Configure origin TLS and authentication using supported methods.
- [ ] Restrict origin inbound paths to the expected trusted proxy or private transport; verify both IPv4 and IPv6.
- [ ] Set cache policies for safe public content; never unintentionally cache private pages or credentials.
- [ ] Review managed rules and tune rate limits based on legitimate traffic and user impact.
- [ ] Verify login, checkout, APIs and monitoring from authorized clients.
- [ ] Document emergency rollback and support contacts.

Use the edge security dashboard to see mitigated traffic and origin logs to measure remaining impact. Preserve the client-IP field only when it is inserted by a trusted proxy; never treat an arbitrary forwarded header as reliable. Avoid broad country/ASN blocks as a default solution: legitimate users may share provider networks, VPNs or mobile gateways. For games, confirm actual supported services and upstream host protection separately.

### Sources and further reading

- [Cloudflare — What is a DDoS attack?](https://developers.cloudflare.com/learning-paths/prevent-ddos-attacks/concepts/ddos-attacks/)
- [Cloudflare — DDoS Protection for Spectrum](https://developers.cloudflare.com/spectrum/about/ddos-for-spectrum/)
- [Cloudflare — Spectrum protocols per plan](https://developers.cloudflare.com/spectrum/protocols-per-plan/)

---

<a name="chapter-11"></a>

## 11. Linux, Windows Server and home networks

### Linux observations (read-only)
Run on your own authorized host. These commands do not generate test traffic or change configuration.

```bash
ip -s link
ss -s
uptime
free -h
```

Compare interface drops, connection summaries, load and memory to baseline. Counters may reset after reboot. Use application and firewall logging with suitable retention; logging every event during overload can fill storage.

### Windows Server observations (read-only)
In an authorized PowerShell session:

```powershell
Get-NetAdapterStatistics
Get-NetTCPConnection | Group-Object State | Select-Object Name,Count
Get-CimInstance Win32_OperatingSystem | Select-Object FreePhysicalMemory
```

The memory value is in KiB. Performance Monitor can record CPU, network and application counters over time. Maintain firewall profiles and ensure emergency access before changing them. Do not copy generic blocking rules into a production server.

### Home networking
If the entire home connection becomes unusable, capture the time, router WAN status and affected devices; contact the ISP. Do not reboot repeatedly before saving observations. Review your own port forwards, UPnP and remote-management settings; disable what is not needed. Keep firmware updated, passwords unique, and separate IoT from trusted devices where supported. An address change may help only in some cases; it is not guaranteed. A local firewall cannot repair congestion upstream. If threats accompany the outage, preserve messages and report through the platform or appropriate authorities.

### Sources and further reading

- [Linux kernel — Interface statistics](https://docs.kernel.org/networking/statistics.html)
- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)

---

<a name="chapter-12"></a>

## 12. Incident response and evidence

### During an incident
1. Open a private incident ticket, assign a coordinator, and record first observed UTC time.
2. Confirm impact across users, locations and services. Collect provider status, link graphs, application errors and deployment changes.
3. Contact the ISP/host's emergency channel. Describe affected assets you administer and symptoms, not unsupported accusations.
4. Choose approved mitigations with the provider and relevant owners. Record each change, timestamp, outcome and rollback owner.
5. Update users via an independent status channel. Do not publish internal IPs, raw logs or alleged attacker identities.
6. Verify recovery with external checks, application metrics and user reports. Gradually remove temporary controls if safe.
7. Conduct a blameless review and track corrective actions.

### Evidence integrity
Retain original exports securely with UTC timezone, collection time, source, operator and incident ID. Preserve only relevant information under applicable policy. Compute hashes of original files and store them separately; maintain a chronological access and transfer record. Redact personal data, tokens, cookies and internal addresses from copies shared publicly. A hash can verify file integrity, not the truth of conclusions.

### Severity example
SEV-1: critical service unavailable to many users or safety/business-critical impact; activate incident leadership. SEV-2: major degradation with partial service; assign a coordinator and escalate. SEV-3: limited scope or suspicious anomaly without significant impact; monitor and investigate. Adapt definitions to your organization. See [templates](#chapter-14).

### Sources and further reading

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)

---

<a name="chapter-13"></a>

## 13. Offline telemetry analysis lab

This exercise creates **no network traffic**. It analyzes the synthetic series in [examples/telemetry.csv](../examples/telemetry.csv). The example represents a fictional service with a 1 Gbit/s link. Values are intentionally invented, not signatures or measured attack data.

### Run
From the repository root with Python 3.10+:

```bash
python tools/analyze_telemetry.py examples/telemetry.csv --capacity-mbps 1000
python -m unittest discover -s tests -v
```

The analyzer checks timestamps, units, non-negative values and percentage ranges. It computes link utilization and labels multiple independent symptoms. It reports periods of network pressure or application pressure; neither label is a verdict that an attack happened.

### Investigate
1. Compare early rows with the baseline: which signals changed first?
2. Find intervals where throughput approaches the declared link capacity while loss increases. Why would a host firewall be too late?
3. Find application pressure with a comparatively normal link. Which origin metrics would you request?
4. Find the recovery interval. What other evidence is needed before declaring the incident closed?

### Expected interpretation
The fictional sample contains normal service, network-pressure and application-pressure intervals, then recovery. Similar symptoms could occur during a legitimate event or failure. Use the script as a starting point for human triage, never as an automated blocking decision. Replace demonstration thresholds with approved site-specific thresholds before using real telemetry; remove personal data before sharing outputs.

---

<a name="chapter-14"></a>

## 14. Incident templates and checklists

### Incident record
Copy to a private incident system.
| Field | Value |
|---|---|
| Incident ID / severity | [ID / SEV] |
| First observation (UTC) | [time] |
| Affected owned service | [service / asset ID] |
| Customer impact | [symptoms / scope] |
| Evidence | [private links / hashes] |
| Suspected cause and confidence | [hypothesis / unknown] |
| Coordinator / provider ticket | [contact / ID] |
| Changes / rollback | [time / decision / owner] |
| Recovery confirmation | [checks / time] |
| Follow-up | [action / owner / due date] |

### Provider support message
**Subject:** Suspected availability incident — request upstream investigation

Hello, we administer [service / account ID]. Since [UTC time] legitimate users have experienced [symptoms]. Our observations: [throughput, loss, errors, scope]. Please confirm whether your network observes congestion or mitigation events, advise on available protection and provide a ticket reference. We can share redacted evidence through your secure support channel. Thank you.

### Public status update
We are investigating degraded availability affecting [public service]. We are working with our infrastructure provider. We have not yet confirmed the cause. Next update: [time / timezone].

### Recovery checklist
- [ ] Independent availability checks pass.
- [ ] Throughput, losses, latency and errors return to expected ranges.
- [ ] Users confirm service functionality; monitor recurrence.
- [ ] Temporary changes reviewed; rollback completed or accepted.
- [ ] Evidence retained privately and corrective actions assigned.
- [ ] Publish a factual, non-attributive incident summary if appropriate.

---

<a name="chapter-15"></a>

## 15. Ethics, authorization and legal context

Disrupting third-party services without authorization can cause real harm and may violate criminal law, contracts and acceptable-use policies. In Germany, intentional substantial disruption can fall within § 303b StGB (computer sabotage), depending on the facts. Other jurisdictions, including Timor-Leste, have their own applicable laws. This project does not claim to interpret Timor-Leste's criminal law; consult competent local legal counsel for specific questions.

### Authorization checklist
- [ ] Written permission from the asset owner and any affected provider.
- [ ] Defined asset scope, approved test objectives, method and maximum impact limits.
- [ ] Approved maintenance window, responsible contacts and immediate stop mechanism.
- [ ] Protection for third parties, shared infrastructure and production users.
- [ ] Documented outcome and cleanup. No testing beyond agreed scope.

For public research use offline data, fictional case studies and isolated simulations. Avoid collecting credentials, personal information or third-party traffic. Respect contractual terms and disclosure policies. If you receive threats, preserve evidence and report through the platform, provider and appropriate authorities; do not retaliate.

The repository's educational and defensive purpose does not grant authorization. No affiliation with an authority, government or vendor is claimed. This is general information, not legal advice.

### Sources and further reading

- [Germany — § 303b StGB (Computersabotage)](https://www.gesetze-im-internet.de/stgb/__303b.html)
- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)

---

<a name="chapter-16"></a>

## 16. Fictional case studies

These are invented practice scenarios, not descriptions of real victims.

### A — Gaming host loses connectivity
Players across several networks disconnect. Host CPU is normal, provider edge shows a congested path and packet loss. The coordinator opens a provider ticket, confirms protection coverage for the game protocol, and shares timestamps and graphs privately. Availability returns after provider intervention. Lesson: a local CPU reading cannot rule out upstream congestion.

### B — Web application becomes slow
Requests are slow and errors rise, while inbound link usage remains normal. The database pool is exhausted. A recent release changed a query. The application owner rolls back the release and reviews caching and dependency limits. Lesson: a server-side problem can resemble application-layer DDoS; confirm the alternative explanation.

### C — Residential connection suffers latency
A household reports high latency during live gaming. The router WAN link is saturated by a scheduled cloud backup from a family device. Pausing the approved backup restores service. Lesson: compare client, router and provider observations before labeling an incident malicious.

### D — Multiple symptoms
A business notices an upstream mitigation event and elevated login errors. The incident lead coordinates network recovery and separately assigns an authentication review. Logs are retained; users receive factual updates without naming suspects. Lesson: availability and account security need parallel attention.

For each case, write a hypothesis, two corroborating observations, one alternative cause, the responsible owner, and a recovery criterion. Do not invent attacker identities.

---

<a name="chapter-17"></a>

## 17. FAQ and glossary

### Questions
**Does a public IP mean I was hacked?** No. It may be a reachable address and requires appropriate exposure controls, but it does not prove a system was compromised.

**Can I block all malicious IPs?** Source lists are incomplete and may contain shared or spoofed addresses. Use provider mitigation and evidence-based, scoped controls.

**Does a faster server prevent DDoS?** It may increase local headroom, not the capacity of an upstream bottleneck.

**Does a VPN or CDN make every service safe?** No. Coverage depends on traffic path, protocol, configuration and capacity.

**Is high traffic always hostile?** No. Promotions, updates, backups and software defects can also cause spikes.

**Should I respond by disrupting the source?** No. Report and coordinate through authorized channels.

### Glossary
| Term | Definition |
|---|---|
| ASN | Number identifying an autonomous routing system |
| Anycast | Same service address announced from multiple network locations |
| Baseline | Expected behavior under representative normal conditions |
| bps / pps / rps | Bits, packets or requests per second |
| CDN | Distributed content delivery network |
| DDoS | Distributed denial of service |
| Edge / origin | Front-facing infrastructure / backend serving content |
| ICMP | IP control and diagnostic protocol |
| MFA | Multi-factor authentication |
| p95 | 95th percentile |
| Scrubbing | Filtering unwanted traffic at capable network infrastructure |
| SLO | Service-level objective |
| Upstream | Network or provider before the local link |
| WAF | Web application firewall |
| UTC | Coordinated Universal Time |

---

<a name="chapter-18"></a>

## 18. Readiness and continuous improvement

### Before a problem
- [ ] Identify critical services, owners, dependencies and acceptable downtime.
- [ ] Verify which protocols, address families and IPs are covered by provider protection.
- [ ] Define business-facing SLOs and measured technical thresholds.
- [ ] Establish private emergency contacts, ticket access, status page and out-of-band administration.
- [ ] Ensure backup and restore, monitoring retention, MFA, patching and least privilege.
- [ ] Test rollback and recovery in approved environments; keep written records.

### Tabletop exercise
A facilitator provides a fictional incident timeline. The team practices classifying impact, requesting provider data, approving a mitigation, updating users and deciding recovery criteria. Do not generate traffic. At each decision ask what is known, what is uncertain, which owner has authority and which side effects are acceptable.

### Review cycle
Regularly verify provider coverage and service inventory; refresh contacts after staffing changes. After an incident measure time to detection, time to escalation, time to recovery, availability and false-positive impact. Treat metrics as improvement signals, not individual blame. Record actions with owners and due dates; validate completion through evidence.

Example action: “Hosting owner will confirm coverage for IPv6 game traffic and document its escalation process in the private runbook.” A measurable completion criterion is a dated provider response and a reviewed inventory entry.

The handbook is a baseline, not a certification or guarantee of availability. Real architecture must be evaluated against actual contracts, threats and operational constraints.

### Sources and further reading

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [Cloudflare — DDoS Protection for Spectrum](https://developers.cloudflare.com/spectrum/about/ddos-for-spectrum/)

---

<a name="chapter-19"></a>

## 19. Deep dive: network-layer congestion

### Follow the bottleneck
A provider edge, access circuit, virtual switch, NIC or forwarding path can reach a capacity limit independently. Packet processing can be a constraint even when bit rate is not close to line rate. Interface statistics may reflect packets that survived filtering, rather than all ingress traffic. Compare provider and customer measurements over the same UTC window and sampling interval.

| Signal | Possible interpretation |
|---|---|
| Provider ingress large, origin ingress modest | Upstream filtering, dropping or path congestion |
| High loss across several protocols | Shared network bottleneck |
| Host receives traffic, application stable | Filtering may be effective; continue observing |
| One network cannot reach service | Peering, route or client-side problem |

### Protect legitimate traffic
ICMP supports diagnostics and essential network behavior; indiscriminate blocking can cause failures, particularly in IPv6. Design filtering around protocol function and verified operational needs. Keep monitoring access and request a provider's mitigation summary rather than relying on one host counter.

If the affected infrastructure shares a circuit with other tenants, coordinate with the provider before changing routing. Document whether any remediation preserves or sacrifices availability for the affected endpoint.

### Sources and further reading

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [Linux kernel — Interface statistics](https://docs.kernel.org/networking/statistics.html)

---

<a name="chapter-20"></a>

## 20. Deep dive: transport and session pressure

TCP connection management requires resources at clients, servers and middleboxes. During overload, incomplete sessions, retransmissions and backlog indicators may rise. UDP does not have TCP's handshake but applications and security appliances can maintain their own state.

| Observation | Check before deciding |
|---|---|
| Many incomplete TCP sessions | Edge counters, completion rate, legitimate connectivity |
| Established connections rise | User growth, keep-alive policy, app worker occupancy |
| UDP drops increase | Link and provider filtering, game/voice health |
| Connection table close to capacity | Firewall/load balancer state and normal peak demand |

### Defensive design
Use supported connection protections and appropriately sized queues, not undocumented tuning values. Review idle and request timeouts against application requirements. Configure separate limits for unrelated workloads so one service cannot consume the entire state table. Review firewall resource usage and maintain out-of-band management if available. Provider-side transport filtering matters when packet-processing or access-link limits are reached.

When comparing connection states across systems, account for NAT, load balancers, protocol differences and sampling. Never interpret a state count alone as evidence of attack intent.

### Sources and further reading

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [Cloudflare — What is a DDoS attack?](https://developers.cloudflare.com/learning-paths/prevent-ddos-attacks/concepts/ddos-attacks/)

---

<a name="chapter-21"></a>

## 21. Deep dive: application and DNS availability

Application pressure often appears as longer request latency, full worker pools, database timeouts or error bursts. A large traffic spike is not required for an application to run out of resources. For DNS, separate recursive resolution, authoritative DNS and downstream clients; a resolution outage may make a healthy web application appear offline.

### Defensive controls by component
| Component | Control | Verify |
|---|---|---|
| Edge | Managed WAF, scoped limits | Legitimate user journeys still work |
| Cache | Appropriate public cache policy | No private data is served across users |
| App workers | Bounded queues, fair workload budgets | Response and rejection behavior |
| Database | Pool limits, indexes, query monitoring | Reduced waits without correctness issues |
| DNS | Resilient authoritative service, monitored resolution | Multiple vantage points resolve correctly |

Use maximum request sizes, timeouts and validation appropriate to application needs; apply per-account controls where authenticated identity is available. An application can be overloaded by retries from genuine clients, so use exponential backoff and jitter according to supported client behavior. Observe production rollout and rollback when regressions are detected.

Avoid identifying abusive users based only on user agent or source country. Review request outcomes, legitimate patterns and the consequences of false positives. Do not publish raw URL parameters, session tokens or personal identifiers from logs.

### Sources and further reading

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [Cloudflare — What is a DDoS attack?](https://developers.cloudflare.com/learning-paths/prevent-ddos-attacks/concepts/ddos-attacks/)

---
