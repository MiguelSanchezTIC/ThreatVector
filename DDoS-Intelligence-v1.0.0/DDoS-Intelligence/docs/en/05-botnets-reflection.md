# Botnets, spoofing and reflection

[Contents](README.md) · [Previous](04-attack-taxonomy.md) · [Next](06-monitoring.md)

[English](../en/05-botnets-reflection.md) · [Deutsch](../de/05-botnets-reflection.md) · [Tetun](../tet/05-botnets-reflection.md)

A botnet is a group of devices controlled without their owners' consent. Infected computers, routers, servers or poorly maintained IoT devices may participate. Operators can coordinate traffic across many networks. Not all distributed incidents originate from compromised devices, and not every busy IP represents an attack participant.

## Reflection and source validation
IP source addresses can be unreliable on networks that fail to validate outgoing traffic. In reflection, intermediary services send responses toward the apparent origin; amplification describes cases where the returned traffic is larger than the initiating traffic. These mechanisms explain why the visible traffic can come from innocent third parties. Service operators should avoid unnecessary public exposure, restrict access to recursive or administrative services, patch software and monitor abnormal outgoing traffic. Network operators can apply source address validation as described in BCP 38 and related guidance.

## Prevent your devices from joining a botnet
1. Replace factory credentials and enable MFA on administrative accounts.
2. Apply security updates, retire unsupported systems and disable unnecessary remote administration.
3. Segment IoT and management devices; restrict access to what is needed.
4. Review unexpected outbound traffic and authentication changes. Isolate suspected compromised devices and recover from trusted firmware or images.

Do not retaliate against observed sources. Coordinate with your provider or the appropriate abuse contact and retain evidence securely.

## Sources and further reading

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [RFC Editor — RFC 2827 (BCP 38)](https://www.rfc-editor.org/info/rfc2827/)

---

[Contents](README.md) · [Previous](04-attack-taxonomy.md) · [Next](06-monitoring.md)
