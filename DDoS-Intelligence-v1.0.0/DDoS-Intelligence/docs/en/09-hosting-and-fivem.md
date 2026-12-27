# Dedicated servers, VPS and FiveM

[Contents](README.md) · [Previous](08-mitigation.md) · [Next](10-web-cloudflare.md)

[English](../en/09-hosting-and-fivem.md) · [Deutsch](../de/09-hosting-and-fivem.md) · [Tetun](../tet/09-hosting-and-fivem.md)

## Choose the right protection
A server's CPU, RAM and disk performance do not determine DDoS resilience by themselves. A dedicated 1 Gbit/s link is not equivalent to upstream attack mitigation. Ask the host whether protection covers game TCP/UDP traffic, IPv4 and IPv6, whether filtering is always on or triggered, what telemetry is accessible, and how emergency support works. Ask about false-positive handling, null routes, usage limits and service-level commitments.

## FiveM and other real-time games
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

## Sources and further reading

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [Cloudflare — DDoS Protection for Spectrum](https://developers.cloudflare.com/spectrum/about/ddos-for-spectrum/)

---

[Contents](README.md) · [Previous](08-mitigation.md) · [Next](10-web-cloudflare.md)
