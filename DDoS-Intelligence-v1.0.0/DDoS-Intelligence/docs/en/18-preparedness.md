# Readiness and continuous improvement

[Contents](README.md) · [Previous](17-faq-glossary.md) · [Next](19-network-layer.md)

[English](../en/18-preparedness.md) · [Deutsch](../de/18-preparedness.md) · [Tetun](../tet/18-preparedness.md)

## Before a problem
- [ ] Identify critical services, owners, dependencies and acceptable downtime.
- [ ] Verify which protocols, address families and IPs are covered by provider protection.
- [ ] Define business-facing SLOs and measured technical thresholds.
- [ ] Establish private emergency contacts, ticket access, status page and out-of-band administration.
- [ ] Ensure backup and restore, monitoring retention, MFA, patching and least privilege.
- [ ] Test rollback and recovery in approved environments; keep written records.

## Tabletop exercise
A facilitator provides a fictional incident timeline. The team practices classifying impact, requesting provider data, approving a mitigation, updating users and deciding recovery criteria. Do not generate traffic. At each decision ask what is known, what is uncertain, which owner has authority and which side effects are acceptable.

## Review cycle
Regularly verify provider coverage and service inventory; refresh contacts after staffing changes. After an incident measure time to detection, time to escalation, time to recovery, availability and false-positive impact. Treat metrics as improvement signals, not individual blame. Record actions with owners and due dates; validate completion through evidence.

Example action: “Hosting owner will confirm coverage for IPv6 game traffic and document its escalation process in the private runbook.” A measurable completion criterion is a dated provider response and a reviewed inventory entry.

The handbook is a baseline, not a certification or guarantee of availability. Real architecture must be evaluated against actual contracts, threats and operational constraints.

## Sources and further reading

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [Cloudflare — DDoS Protection for Spectrum](https://developers.cloudflare.com/spectrum/about/ddos-for-spectrum/)

---

[Contents](README.md) · [Previous](17-faq-glossary.md) · [Next](19-network-layer.md)
